"""E3.0 criterion C: AEC between members of real dyads vs pseudo-dyads (Enophones).

Analysis fixed before seeing data (see README):
- Channels: C3 and C4 (A1/A2 are earlobes, almost a reference). Homologous pair
  C3-C3 and C4-C4, mean of the two.
- Primary band: alpha 8-12 Hz (a single band). Zero-phase FIR filter, Hilbert,
  envelope, non-overlapping 4 s epochs (>= 3 s), Pearson per epoch, Fisher z,
  mean per dyad x task.
- Epochs discarded if any channel exceeds 150 µV peak to peak in the 1-40 Hz broadband
  (in either of the two members).
- Alignment of real pairs: by UNIX timestamp (overlap >= 50 % of the shorter one). If there
  is no overlap, by relative start, marked `align=relative`.
- Null 1 (pseudo-dyads): P01 of dyad i with P02 of dyad j != i, same
  modality and task, aligned by relative start. Statistic: mean of real dyads
  - mean of pseudo; p by permutation (10,000 random pairings
  without a real dyad; one-sided).
- Null 2 (shift): real pair with P02 circularly shifted by 30-60 s.
- H12 controls: (a) power grid: AEC at 48-52 Hz real vs pseudo; the alpha effect is
  recomputed with the 50 Hz AEC as covariate (residual from linear regression at
  dyad-task level). (b) time of day: Spearman correlation between pseudo-dyad AEC and
  |difference in start time|; and a null restricted to pseudo-dyads starting less
  than 2 h apart. If (b) has no timestamps, it is marked not evaluable.
- Criterion C is met if, in interaction tasks (puzzle+dominoes), the difference
  real - pseudo > 0 with p < 0.05 in null 1 AND in null 2, and it stays > 0 after the
  50 Hz control.
Secondary: in person vs online; interaction vs rest; theta band 4-7 and beta 13-30.

EXPLORATORY (added after seeing data, 2026-12-10; NOT preregistered): with the fixed threshold
of 150 µV no epoch passes (raw signal from dry electrodes, median peak to peak
~900 µV). `--ref ears` re-references C3/C4 to the A1/A2 mean and `--ptp robust` rejects
epochs with peak to peak > median + 3·MAD of each recording.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import numpy as np
from scipy.signal import filtfilt, firwin, hilbert
from scipy.stats import spearmanr

import enophones as eno

EPOCH_S = 4.0
PTP_UV = 150.0
CH = ["C3", "C4"]
BANDS = {"alpha": (8, 12), "theta": (4, 7), "beta": (13, 30), "line50": (48, 52)}
INTERACT = {"Task03", "Task04"}
REST = {"Task01", "Task02"}


def bandpass(x, sr, lo, hi):
    ntap = int(sr * 2) | 1
    b = firwin(ntap, [lo, hi], pass_zero=False, fs=sr)
    return filtfilt(b, [1.0], x, axis=-1, padlen=min(3 * ntap, x.shape[-1] - 1))


REF = "none"
PTP_MODE = "fixed"


def pick(rec: eno.Rec):
    idx = [rec.ch_names.index(c) for c in CH]
    x = rec.data[idx]
    if REF == "ears":
        x = x - rec.data[[rec.ch_names.index("A1"), rec.ch_names.index("A2")]].mean(axis=0)
    return x


def prep(rec: eno.Rec):
    x = pick(rec)
    x = x - x.mean(axis=1, keepdims=True)
    out = {"broad": bandpass(x, rec.srate, 1, 40)}
    ep = int(EPOCH_S * rec.srate)
    pt = np.array([np.ptp(out["broad"][:, e * ep:(e + 1) * ep], axis=1).max()
                   for e in range(out["broad"].shape[1] // ep)])
    if PTP_MODE == "robust" and len(pt):
        med = np.median(pt)
        out["thr"] = float(med + 3 * 1.4826 * np.median(np.abs(pt - med)))
    else:
        out["thr"] = PTP_UV
    for b, (lo, hi) in BANDS.items():
        if hi < rec.srate / 2:
            out[b] = np.abs(hilbert(bandpass(x, rec.srate, lo, hi), axis=-1))
    return out


def align(r1, r2, relative=False):
    """Start indices of each recording and common length (samples)."""
    sr = r1.srate
    n1, n2 = r1.data.shape[1], r2.data.shape[1]
    if not relative and r1.t0 is not None and r2.t0 is not None and r1.t0 > 1e8:
        d = int(round((r2.t0 - r1.t0) * sr))  # r2 starts d samples later
        s1, s2 = (d, 0) if d > 0 else (0, -d)
        n = min(n1 - s1, n2 - s2)
        if n >= 0.5 * min(n1, n2):
            return s1, s2, n, "unix"
    return 0, 0, min(n1, n2), "relative"


def aec_pair(p1, p2, s1, s2, n, sr, shift=0):
    ep = int(EPOCH_S * sr)
    nep = n // ep
    res = {b: [] for b in BANDS}
    for e in range(nep):
        a = slice(s1 + e * ep, s1 + (e + 1) * ep)
        j0 = s2 + ((e * ep + shift) % (nep * ep))
        bsl = slice(j0, j0 + ep)
        if j0 + ep > s2 + nep * ep:
            continue
        if np.ptp(p1["broad"][:, a], axis=1).max() > p1["thr"] or np.ptp(p2["broad"][:, bsl], axis=1).max() > p2["thr"]:
            continue
        for b in BANDS:
            if b not in p1:
                continue
            r = [np.corrcoef(p1[b][c, a], p2[b][c, bsl])[0, 1] for c in range(len(CH))]
            res[b].append(np.arctanh(np.clip(np.nanmean(r), -0.999, 0.999)))
    return {b: (float(np.mean(v)) if v else np.nan) for b, v in res.items()}, nep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mat")
    ap.add_argument("--out", default="results/E3.0")
    ap.add_argument("--nperm", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=20261210)
    ap.add_argument("--ref", choices=["none", "ears"], default="none")
    ap.add_argument("--ptp", choices=["fixed", "robust"], default="fixed")
    a = ap.parse_args()
    global REF, PTP_MODE
    REF, PTP_MODE = a.ref, a.ptp
    rng = np.random.default_rng(a.seed)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    recs = eno.load(a.mat)
    (out / "inventario_enophones.txt").write_text(eno.inventory(recs))
    by = {r.key: r for r in recs}
    cache = {}

    def P(r):
        if r.key not in cache:
            cache[r.key] = prep(r)
        return cache[r.key]

    rows = []
    groups = sorted({(r.recording, r.task) for r in recs})
    for recname, task in groups:
        dyads = sorted({r.dyad for r in recs if (r.recording, r.task) == (recname, task)})
        for di, dj in itertools.product(dyads, dyads):
            r1, r2 = by.get((recname, di, task, "P01")), by.get((recname, dj, task, "P02"))
            if r1 is None or r2 is None:
                continue
            real = di == dj
            s1, s2, n, how = align(r1, r2, relative=not real)
            v, nep = aec_pair(P(r1), P(r2), s1, s2, n, r1.srate)
            dt = abs(r1.t0 - r2.t0) / 3600 if (r1.t0 and r2.t0 and r1.t0 > 1e8) else np.nan
            row = dict(recording=recname, modality=eno.MODALITY.get(recname, recname), task=task,
                       task_name=eno.TASKS.get(task, task), d1=di, d2=dj, kind="real" if real else "pseudo",
                       align=how, n_epochs=nep, dt_hours=dt, **{f"aec_{b}": v[b] for b in BANDS})
            rows.append(row)
            if real:
                sh = int(rng.uniform(30, 60) * r1.srate)
                v2, _ = aec_pair(P(r1), P(r2), s1, s2, n, r1.srate, shift=sh)
                rows.append({**row, "kind": "shift", **{f"aec_{b}": v2[b] for b in BANDS}})

    import csv

    with open(out / "aec_pares.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    summ = {"ref": a.ref, "ptp": a.ptp, "n_registros": len(recs), "epoch_s": EPOCH_S, "canales": CH, "seed": a.seed,
            "alineacion_real": sorted({r["align"] for r in rows if r["kind"] == "real"})}

    def test(sel_tasks, band, modality=None, covar=False, max_dt=None):
        R = [r for r in rows if r["task"] in sel_tasks and (modality is None or r["modality"] == modality)]
        real = [r for r in R if r["kind"] == "real" and np.isfinite(r[f"aec_{band}"])]
        pseudo = [r for r in R if r["kind"] == "pseudo" and np.isfinite(r[f"aec_{band}"])]
        if max_dt is not None:
            pseudo = [r for r in pseudo if np.isfinite(r["dt_hours"]) and r["dt_hours"] < max_dt]
        shift = [r for r in R if r["kind"] == "shift" and np.isfinite(r[f"aec_{band}"])]
        if len(real) < 3 or len(pseudo) < 3:
            return {"evaluable": False, "n_real": len(real), "n_pseudo": len(pseudo)}

        def val(rr):
            y = np.array([r[f"aec_{band}"] for r in rr])
            if covar:
                X = np.array([r["aec_line50"] for r in R if r["kind"] != "shift" and np.isfinite(r[f"aec_{band}"])
                              and np.isfinite(r["aec_line50"])])
                Y = np.array([r[f"aec_{band}"] for r in R if r["kind"] != "shift" and np.isfinite(r[f"aec_{band}"])
                              and np.isfinite(r["aec_line50"])])
                beta = np.polyfit(X, Y, 1)
                y = y - np.polyval(beta, np.array([r["aec_line50"] for r in rr])) + Y.mean()
            return y

        yr, yp = val(real), val(pseudo)
        obs = yr.mean() - yp.mean()
        # permutation: sets of pseudo-dyads of the same size as the real ones
        null = np.array([rng.choice(yp, size=len(yr), replace=False).mean() - yp.mean()
                         for _ in range(a.nperm)]) if len(yp) >= len(yr) else np.array([np.nan])
        p_pseudo = float((np.sum(null >= obs) + 1) / (len(null) + 1))
        res = {"evaluable": True, "n_real": len(yr), "n_pseudo": len(yp), "real_mean_z": float(yr.mean()),
               "pseudo_mean_z": float(yp.mean()), "diff_z": float(obs), "p_pseudo": p_pseudo}
        if shift:
            ys = np.array([r[f"aec_{band}"] for r in shift])
            d = yr.mean() - ys.mean()
            # paired sign permutation real vs shift
            pairs = {(r["recording"], r["task"], r["d1"]): r[f"aec_{band}"] for r in shift}
            dd = np.array([r[f"aec_{band}"] - pairs[(r["recording"], r["task"], r["d1"])] for r in real
                           if (r["recording"], r["task"], r["d1"]) in pairs])
            sg = rng.choice([-1, 1], size=(a.nperm, len(dd)))
            ns = (sg * dd).mean(axis=1)
            res.update(shift_mean_z=float(ys.mean()), diff_vs_shift=float(d),
                       p_shift=float((np.sum(ns >= dd.mean()) + 1) / (a.nperm + 1)))
        return res

    summ["primario_interaccion_alpha"] = test(INTERACT, "alpha")
    summ["control50_interaccion_alpha_resid"] = test(INTERACT, "alpha", covar=True)
    summ["line50_interaccion"] = test(INTERACT, "line50")
    summ["hora_pseudo_lt2h_alpha"] = test(INTERACT, "alpha", max_dt=2.0)
    ps = [r for r in rows if r["kind"] == "pseudo" and np.isfinite(r["dt_hours"]) and np.isfinite(r["aec_alpha"])]
    if len(ps) > 5:
        rho, p = spearmanr([r["dt_hours"] for r in ps], [r["aec_alpha"] for r in ps])
        summ["hora_spearman_pseudo"] = {"rho": float(rho), "p": float(p), "n": len(ps)}
    else:
        summ["hora_spearman_pseudo"] = {"evaluable": False}
    for mod in ("presencial", "online"):
        summ[f"sec_{mod}_alpha"] = test(INTERACT, "alpha", modality=mod)
    summ["sec_reposo_alpha"] = test(REST, "alpha")
    for b in ("theta", "beta"):
        summ[f"sec_interaccion_{b}"] = test(INTERACT, b)

    pr, c50 = summ["primario_interaccion_alpha"], summ["control50_interaccion_alpha_resid"]
    ok = (pr.get("evaluable") and pr["diff_z"] > 0 and pr["p_pseudo"] < 0.05 and pr.get("p_shift", 1) < 0.05
          and c50.get("evaluable") and c50["diff_z"] > 0)
    summ["criterio_C"] = "CUMPLE" if ok else ("NO CUMPLE" if pr.get("evaluable") else "NO EVALUABLE")
    (out / "aec_resumen.json").write_text(json.dumps(summ, indent=2, ensure_ascii=False))
    print(json.dumps(summ, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
