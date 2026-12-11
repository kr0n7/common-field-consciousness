"""E6 · H2: inflexión y ralentización crítica antes del inicio del sueño (Sleep-EDF cassette).

Implementa el análisis fijado en preregistro/E6-sueno-discontinuidad.md (2026-12-11).
Uso: python h2_sleepedf.py DIR_SC SC-subjects.xls --out results/E6
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
from pathlib import Path

import mne
import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter1d, uniform_filter1d
from scipy.signal import butter, sosfiltfilt
from scipy.stats import kendalltau, wilcoxon

FS_IDX = 5.0          # s por punto del índice
SLEEP = {"Sleep stage 1", "Sleep stage 2", "Sleep stage 3", "Sleep stage 4", "Sleep stage R"}
PRE, POST = 30 * 60, 10 * 60


def stages(annot_path, n_ep):
    a = mne.read_annotations(annot_path)
    lab = np.array(["?"] * n_ep, dtype=object)
    for on, du, de in zip(a.onset, a.duration, a.description):
        i0, n = int(round(on / 30)), int(round(du / 30))
        lab[i0:i0 + n] = de
    return lab


def sleep_onset(lab, t_lights):
    """Primera época de sueño tras apagar luces que abre ≥10 épocas seguidas de sueño."""
    is_s = np.array([x in SLEEP for x in lab])
    for i in range(int(np.ceil(t_lights / 30)), len(lab) - 10):
        if is_s[i:i + 10].all():
            return i
    return None


def depth_index(x, fs):
    """log(P 1-8 / P 8-30) en ventanas de 5 s (Hann)."""
    n = int(FS_IDX * fs)
    m = len(x) // n
    seg = x[: m * n].reshape(m, n) * np.hanning(n)
    p = np.abs(np.fft.rfft(seg, axis=1)) ** 2
    f = np.fft.rfftfreq(n, 1 / fs)
    lo = p[:, (f >= 1) & (f < 8)].sum(1)
    hi = p[:, (f >= 8) & (f < 30)].sum(1)
    return np.log(lo / hi)


def hinge(t, y, lo=-25 * 60, hi=5 * 60):
    best = (np.inf, None)
    for t0 in np.arange(lo, hi + 1e-9, FS_IDX):
        X = np.c_[np.ones_like(t), np.minimum(t - t0, 0), np.maximum(t - t0, 0)]
        r = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
        sse = r @ r
        if sse < best[0]:
            best = (sse, t0)
    return best[1]


def ews(y, w=36):
    """Varianza y autocorrelación lag-1 en ventanas móviles de 3 min (36 puntos)."""
    v, ac = np.full(len(y), np.nan), np.full(len(y), np.nan)
    for i in range(w - 1, len(y)):
        s = y[i - w + 1: i + 1]
        v[i] = s.var()
        a, b = s[:-1] - s[:-1].mean(), s[1:] - s[1:].mean()
        ac[i] = (a @ b) / np.sqrt((a @ a) * (b @ b))
    return v, ac


def tau(series, t, t0, t1):
    m = (t >= t0) & (t <= t1) & np.isfinite(series)
    if m.sum() < 24:
        return np.nan
    return kendalltau(t[m], series[m])[0]


def night(psg, hyp, lights, chans):
    raw = mne.io.read_raw_edf(psg, include=chans, preload=True, verbose=False)
    fs = raw.info["sfreq"]
    start = raw.info["meas_date"].replace(tzinfo=None)
    lo = dt.datetime.combine(start.date(), lights)
    if lo < start:
        lo += dt.timedelta(days=1)
    t_l = (lo - start).total_seconds()
    lab = stages(hyp, int(raw.times[-1] // 30))
    so = sleep_onset(lab, t_l)
    if so is None:
        return None, "sin SO"
    t_so = so * 30
    if t_so - PRE < 0 or t_so + POST > raw.times[-1]:
        return None, "fuera de margen"
    sos = butter(4, [0.5, 30], "bandpass", fs=fs, output="sos")
    out = {"t_so_min_desde_luces": (t_so - t_l) / 60, "so_epoch": so}
    a = max(0, t_so - 120 * 60)
    for ch in chans:
        x = sosfiltfilt(sos, raw.get_data(picks=[ch])[0])
        idx = depth_index(x[int(a * fs): int((t_so + POST) * fs)], fs)
        t = a - t_so + FS_IDX * (np.arange(len(idx)) + 1)       # fin de cada ventana, s rel. SO
        sm = uniform_filter1d(idx, 12, mode="nearest")
        w = (t >= -PRE) & (t <= POST)
        t_star = hinge(t[w], sm[w])
        det = idx - gaussian_filter1d(idx, 24, mode="nearest")
        v, ac = ews(det)
        L = t_star + 20 * 60
        r = {"t_star_min": t_star / 60}
        r["tau_var_pre"] = tau(v, t, -20 * 60, t_star)
        r["tau_ac_pre"] = tau(ac, t, -20 * 60, t_star)
        c1 = -40 * 60
        c0 = c1 - L
        ep = lab[int((t_so + c0) // 30): int((t_so + c1) // 30)]
        ok = L >= 120 and c0 - 180 >= t[0] and len(ep) and np.mean(ep == "Sleep stage W") >= 0.9
        r["ctrl_ok"] = bool(ok)
        r["tau_var_ctrl"] = tau(v, t, c0, c1) if ok else np.nan
        r["tau_ac_ctrl"] = tau(ac, t, c0, c1) if ok else np.nan
        out[ch] = r
        out[ch + "_traj"] = (t[w], sm[w])
    return out, "ok"


def boot_median(x, n=10000, seed=0):
    rng = np.random.default_rng(seed)
    b = np.median(rng.choice(x, (n, len(x))), axis=1)
    return [float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sc_dir")
    ap.add_argument("subjects_xls")
    ap.add_argument("--out", default="results/E6")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    subj = pd.read_excel(a.subjects_xls)
    chans = ["EEG Fpz-Cz", "EEG Pz-Oz"]
    sc = Path(a.sc_dir)
    rows, log, trajs = [], [], {}
    for _, s in subj.sort_values(["subject", "night"]).iterrows():
        sid, nn = int(s["subject"]), int(s["night"])
        psg = sorted(sc.glob(f"SC4{sid:02d}{nn}*-PSG.edf"))
        hyp = sorted(sc.glob(f"SC4{sid:02d}{nn}*-Hypnogram.edf"))
        if not psg or not hyp:
            log.append(f"{sid}-{nn}: sin fichero")
            continue
        lights = s["LightsOff"]
        if isinstance(lights, str):
            lights = dt.time(*map(int, re.findall(r"\d+", lights)[:3]))
        r, msg = night(psg[0], hyp[0], lights, chans)
        log.append(f"{sid}-{nn}: {msg}")
        if r is None:
            continue
        row = {"subject": sid, "night": nn, "t_so_min_desde_luces": r["t_so_min_desde_luces"]}
        for ch in chans:
            k = ch.split()[-1]
            for kk, vv in r[ch].items():
                row[f"{k}_{kk}"] = vv
            trajs[f"{sid}-{nn}-{k}"] = r[ch + "_traj"]
        rows.append(row)
        print(log[-1], {k: (round(v, 3) if isinstance(v, float) else v) for k, v in row.items()}, flush=True)
    df = pd.DataFrame(rows)
    df.to_csv(out / "h2_noches.csv", index=False)
    (out / "h2_log.txt").write_text("\n".join(log) + "\n")
    first = df.sort_values("night").groupby("subject").head(1)
    res = {"n_noches_validas": len(df), "n_sujetos": int(first.subject.nunique())}
    for k in ["Fpz-Cz", "Pz-Oz"]:
        ts = first[f"{k}_t_star_min"].to_numpy()
        ci = boot_median(ts)
        r = {"t_star_mediana_min": float(np.median(ts)), "IC95": ci, "H2a_cumple": bool(ci[1] < 0),
             "frac_noches_t_star_neg": float(np.mean(ts < 0))}
        c = first[first[f"{k}_ctrl_ok"]].dropna(subset=[f"{k}_tau_var_pre", f"{k}_tau_var_ctrl",
                                                       f"{k}_tau_ac_pre", f"{k}_tau_ac_ctrl"])
        r["n_H2b"] = len(c)
        ok = []
        for ind in ["var", "ac"]:
            pre, ctl = c[f"{k}_tau_{ind}_pre"], c[f"{k}_tau_{ind}_ctrl"]
            p = float(wilcoxon(pre, ctl, alternative="greater").pvalue) if len(c) > 5 else float("nan")
            r[f"tau_{ind}"] = {"pre_mediana": float(pre.median()), "ctrl_mediana": float(ctl.median()), "p": p}
            ok.append(p < 0.05)
        r["H2b_cumple"] = bool(all(ok))
        res[k] = r
    res["H2a_cumple_primario"] = res["Fpz-Cz"]["H2a_cumple"]
    res["H2b_cumple_primario"] = res["Fpz-Cz"]["H2b_cumple"]
    (out / "h2_resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    np.savez_compressed(out / "h2_trayectorias.npz", **{k: np.vstack(v) for k, v in trajs.items()})
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
