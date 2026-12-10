"""E3.0 criterio C enmendado (enmienda 1 del preregistro): control del artefacto compartido.

- Sin re-referencia; rechazo robusto por registro (mediana + 3·MAD pico a pico 1-40 Hz).
- Control 1: AEC parcial. Por época, la envolvente alfa de C3/C4 de cada miembro se
  regresa sobre las envolventes alfa de la media de orejas (A1/A2) de AMBOS miembros;
  AEC con residuos.
- Control 2: exclusión de díadas×tarea reales con |r| banda ancha entre orejas > 0,3.
- Control 3: especificidad, (real - pseudo) en interacción > reposo (signo pareado).
- Covariable 50 Hz como en aec.py.
Uso: python3 aec_control.py EEG.mat --out results/E3.0/enmienda1
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
from pathlib import Path

import numpy as np
from scipy.signal import hilbert

import aec
import enophones as eno

EAR_R_MAX = 0.3
EP = aec.EPOCH_S


def prep(rec):
    x = rec.data[[rec.ch_names.index(c) for c in aec.CH]]
    ear = rec.data[[rec.ch_names.index("A1"), rec.ch_names.index("A2")]].mean(axis=0, keepdims=True)
    x = x - x.mean(axis=1, keepdims=True)
    ear = ear - ear.mean()
    sr = rec.srate
    out = {"broad": aec.bandpass(x, sr, 1, 40), "ear_broad": aec.bandpass(ear, sr, 1, 40)[0]}
    for b in ("alpha", "line50"):
        lo, hi = aec.BANDS[b]
        out[b] = np.abs(hilbert(aec.bandpass(x, sr, lo, hi), axis=-1))
        out["ear_" + b] = np.abs(hilbert(aec.bandpass(ear, sr, lo, hi), axis=-1))[0]
    ep = int(EP * sr)
    pt = np.array([np.ptp(out["broad"][:, e * ep:(e + 1) * ep], axis=1).max()
                   for e in range(out["broad"].shape[1] // ep)])
    med = np.median(pt)
    out["thr"] = float(med + 3 * 1.4826 * np.median(np.abs(pt - med)))
    return out


def resid(y, Z):
    Z = np.c_[np.ones(len(y)), Z]
    return y - Z @ np.linalg.lstsq(Z, y, rcond=None)[0]


def pair(p1, p2, s1, s2, n, sr, shift=0):
    ep = int(EP * sr)
    nep = n // ep
    v = {"alpha": [], "alpha_partial": [], "line50": []}
    e1s, e2s = [], []
    for e in range(nep):
        a = slice(s1 + e * ep, s1 + (e + 1) * ep)
        j0 = s2 + ((e * ep + shift) % (nep * ep))
        if j0 + ep > s2 + nep * ep:
            continue
        b = slice(j0, j0 + ep)
        if np.ptp(p1["broad"][:, a], axis=1).max() > p1["thr"] or np.ptp(p2["broad"][:, b], axis=1).max() > p2["thr"]:
            continue
        Z = np.c_[p1["ear_alpha"][a], p2["ear_alpha"][b]]
        r, rp, rl = [], [], []
        for c in range(len(aec.CH)):
            x, y = p1["alpha"][c, a], p2["alpha"][c, b]
            r.append(np.corrcoef(x, y)[0, 1])
            rp.append(np.corrcoef(resid(x, Z), resid(y, Z))[0, 1])
            rl.append(np.corrcoef(p1["line50"][c, a], p2["line50"][c, b])[0, 1])
        for k, rr in (("alpha", r), ("alpha_partial", rp), ("line50", rl)):
            v[k].append(np.arctanh(np.clip(np.nanmean(rr), -0.999, 0.999)))
        e1s.append(p1["ear_broad"][a])
        e2s.append(p2["ear_broad"][b])
    out = {k: (float(np.mean(x)) if x else np.nan) for k, x in v.items()}
    out["ear_r"] = float(np.corrcoef(np.concatenate(e1s), np.concatenate(e2s))[0, 1]) if e1s else np.nan
    out["n_ok"] = len(v["alpha"])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mat")
    ap.add_argument("--out", default="results/E3.0/enmienda1")
    ap.add_argument("--nperm", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=20261210)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    recs = eno.load(a.mat)
    by = {r.key: r for r in recs}
    cache = {}

    def P(r):
        if r.key not in cache:
            cache[r.key] = prep(r)
        return cache[r.key]

    rows = []
    for recname, task in sorted({(r.recording, r.task) for r in recs}):
        dyads = sorted({r.dyad for r in recs if (r.recording, r.task) == (recname, task)})
        for di, dj in itertools.product(dyads, dyads):
            r1, r2 = by.get((recname, di, task, "P01")), by.get((recname, dj, task, "P02"))
            if r1 is None or r2 is None:
                continue
            real = di == dj
            s1, s2, n, how = aec.align(r1, r2, relative=not real)
            base = dict(recording=recname, modality=eno.MODALITY.get(recname, recname), task=task,
                        d1=di, d2=dj, align=how)
            rows.append({**base, "kind": "real" if real else "pseudo", **pair(P(r1), P(r2), s1, s2, n, r1.srate)})
            if real:
                sh = int(rng.uniform(30, 60) * r1.srate)
                rows.append({**base, "kind": "shift", **pair(P(r1), P(r2), s1, s2, n, r1.srate, shift=sh)})

    with open(out / "aec_control_pares.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    def fin(r, k):
        return np.isfinite(r[k])

    def test(tasks, key, exclude=False, covar=False):
        R = [r for r in rows if r["task"] in tasks and fin(r, key)]
        real = [r for r in R if r["kind"] == "real" and (not exclude or abs(r["ear_r"]) <= EAR_R_MAX)]
        pseudo = [r for r in R if r["kind"] == "pseudo"]
        shift = {(r["recording"], r["task"], r["d1"]): r[key] for r in R if r["kind"] == "shift"}
        if len(real) < 3:
            return {"evaluable": False, "n_real": len(real)}

        def val(rr):
            y = np.array([r[key] for r in rr])
            if covar:
                RR = [r for r in R if r["kind"] != "shift" and fin(r, "line50")]
                beta = np.polyfit([r["line50"] for r in RR], [r[key] for r in RR], 1)
                y = y - np.polyval(beta, np.array([r["line50"] for r in rr]))
            return y

        yr, yp = val(real), val(pseudo)
        obs = yr.mean() - yp.mean()
        null = np.array([rng.choice(yp, size=len(yr), replace=False).mean() - yp.mean() for _ in range(a.nperm)])
        res = {"evaluable": True, "n_real": len(yr), "n_pseudo": len(yp), "real_mean_z": float(yr.mean()),
               "pseudo_mean_z": float(yp.mean()), "diff_z": float(obs),
               "p_pseudo": float((np.sum(null >= obs) + 1) / (a.nperm + 1))}
        dd = np.array([r[key] - shift[(r["recording"], r["task"], r["d1"])] for r in real
                       if np.isfinite(shift.get((r["recording"], r["task"], r["d1"]), np.nan))])
        if len(dd) >= 3:
            ns = (rng.choice([-1, 1], size=(a.nperm, len(dd))) * dd).mean(axis=1)
            res.update(diff_vs_shift=float(dd.mean()), p_shift=float((np.sum(ns >= dd.mean()) + 1) / (a.nperm + 1)))
        return res

    def specificity(key):
        pm = {}
        for t in (aec.INTERACT, aec.REST):
            ps = np.mean([r[key] for r in rows if r["kind"] == "pseudo" and r["task"] in t and fin(r, key)])
            for r in rows:
                if r["kind"] == "real" and r["task"] in t and fin(r, key):
                    pm.setdefault((r["recording"], r["d1"]), {}).setdefault(t is aec.INTERACT, []).append(r[key] - ps)
        dd = np.array([np.mean(v[True]) - np.mean(v[False]) for v in pm.values() if True in v and False in v])
        ns = (rng.choice([-1, 1], size=(a.nperm, len(dd))) * dd).mean(axis=1)
        return {"n": len(dd), "interaccion_menos_reposo_z": float(dd.mean()),
                "p": float((np.sum(ns >= dd.mean()) + 1) / (a.nperm + 1))}

    ear = np.array([abs(r["ear_r"]) for r in rows if r["kind"] == "real" and np.isfinite(r["ear_r"])])
    earp = np.array([abs(r["ear_r"]) for r in rows if r["kind"] == "pseudo" and np.isfinite(r["ear_r"])])
    S = {
        "ear_abs_r_real_mediana": float(np.median(ear)), "ear_abs_r_pseudo_mediana": float(np.median(earp)),
        "ear_real_excluidas_interaccion": int(sum(1 for r in rows if r["kind"] == "real" and r["task"] in aec.INTERACT
                                                  and abs(r["ear_r"]) > EAR_R_MAX)),
        "bruto_interaccion_alpha": test(aec.INTERACT, "alpha"),
        "a_parcial_interaccion": test(aec.INTERACT, "alpha_partial"),
        "b_parcial_interaccion_excl": test(aec.INTERACT, "alpha_partial", exclude=True),
        "c_parcial_interaccion_cov50": test(aec.INTERACT, "alpha_partial", covar=True),
        "parcial_reposo": test(aec.REST, "alpha_partial"),
        "especificidad_parcial": specificity("alpha_partial"),
        "especificidad_bruto": specificity("alpha"),
    }
    for mod in ("presencial", "online"):
        keep = rows[:]
        rows[:] = [r for r in keep if r["modality"] == mod]
        S[f"parcial_interaccion_{mod}"] = test(aec.INTERACT, "alpha_partial")
        rows[:] = keep
    A, B, C = S["a_parcial_interaccion"], S["b_parcial_interaccion_excl"], S["c_parcial_interaccion_cov50"]
    ok = (A.get("evaluable") and A["diff_z"] > 0 and A["p_pseudo"] < 0.05 and A.get("p_shift", 1) < 0.05
          and B.get("evaluable") and B["diff_z"] > 0 and B["p_pseudo"] < 0.05
          and C.get("evaluable") and C["diff_z"] > 0)
    S["criterio_C_enmendado"] = "CUMPLE" if ok else "NO CUMPLE"
    S["especifico_de_interaccion"] = bool(S["especificidad_parcial"]["interaccion_menos_reposo_z"] > 0
                                          and S["especificidad_parcial"]["p"] < 0.05)
    (out / "aec_control_resumen.json").write_text(json.dumps(S, indent=2, ensure_ascii=False))
    print(json.dumps(S, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
