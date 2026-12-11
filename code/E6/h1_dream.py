"""E6 · H1: ¿el EEG de los últimos 24 s antes del despertar separa experiencia de no experiencia?

Datos: DREAM (Monash), Tononi Serial Awakenings (primario) y Zhang & Wamsley 2019 (réplica, NREM).
Análisis fijado en preregistro/E6-sueno-discontinuidad.md (2026-12-11).
Uso: python h1_dream.py features DIR_TONONI DIR_ZHANG --out results/E6
     python h1_dream.py stats --out results/E6 [--perm 1000]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import mne
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy.signal import welch
from scipy.stats import binomtest
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

UBM_REV = "ff11aae548ba58e318f041e2aed581ee69f85383"
BANDS = [(1, 4), (4, 8), (8, 12), (12, 16), (16, 25), (25, 40)]
WIN = 24.0
MUSE = ["AF7", "AF8", "TP9", "TP10"]


def load(path, kind):
    raw = mne.io.read_raw_edf(path, preload=True, verbose=False)
    if kind == "tononi":
        raw.rename_channels({c: (c if c == "Cz" else f"E{c}") for c in raw.ch_names})
        mont = mne.channels.make_standard_montage("GSN-HydroCel-257")
    else:
        keep = [c for c in raw.ch_names if c.endswith("-REF") and c not in ("A1-REF", "A2-REF")]
        raw.pick(keep)
        std = {n.upper(): n for n in mne.channels.make_standard_montage("standard_1005").ch_names}
        raw.rename_channels({c: std[c[:-4].upper()] for c in keep})
        mont = mne.channels.make_standard_montage("standard_1005")
    raw.set_channel_types({c: "eeg" for c in raw.ch_names})
    raw.set_montage(mont, on_missing="ignore", verbose=False)
    if raw.times[-1] < WIN - 0.01:
        return None
    raw.filter(0.5, 45.0, verbose=False)
    v = raw.get_data().var(axis=1)
    raw.info["bads"] = [c for c, x in zip(raw.ch_names, v) if x > 5 * np.median(v) or x < 1e-3 * np.median(v)]  # alta o plana (Cz de referencia)
    if raw.info["bads"]:
        raw.interpolate_bads(reset_bads=True, verbose=False)
    raw.set_eeg_reference("average", verbose=False)
    raw.resample(250.0 if kind == "tononi" else 200.0, verbose=False)
    return raw  # registro entero preprocesado; last24() recorta los últimos 24 s


def last24(raw):
    t1 = raw.times[-1]
    return raw.copy().crop(max(0.0, t1 - WIN), t1)


def bandpower(raw):
    fs = raw.info["sfreq"]
    f, p = welch(raw.get_data(), fs=fs, nperseg=int(4 * fs))
    return np.log(np.stack([p[:, (f >= a) & (f < b)].mean(1) for a, b in BANDS], 1) + 1e-30)  # ch × 6


def nearest(raw, names):
    """Canal con ese nombre si existe; si no, el más cercano (euclídeo, coordenadas de cabeza)."""
    pos = np.array([raw.info["chs"][i]["loc"][:3] for i in range(len(raw.ch_names))])
    ref = mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"]
    return [raw.ch_names.index(n) if n in raw.ch_names
            else int(np.argmin(np.linalg.norm(pos - ref[n], axis=1))) for n in names]


def posterior(raw):
    cz = raw.ch_names.index("Cz")
    pos = np.array([raw.info["chs"][i]["loc"][:3] for i in range(len(raw.ch_names))])
    return np.where((pos[:, 1] < pos[cz, 1] - 0.01) & (pos[:, 2] > 0))[0]


class UBM:
    def __init__(self):
        from universal_brain import load_encoder, load_processor

        self.proc = load_processor("tiny", device="eeg", revision=UBM_REV)
        self.enc = load_encoder("tiny", device="eeg", revision=UBM_REV)

    def __call__(self, raw):
        """Ventanas de 8 s en los últimos 24 s; se pasa el registro entero para que el
        filtro paso alto del procesador (0,1 Hz, FIR 33 s) tenga margen."""
        import torch

        e = raw.times[-1] - 1.0 / raw.info["sfreq"]
        inputs = self.proc(raw, starts=[e - 24.0, e - 16.0, e - 8.0], duration=8.0)
        with torch.no_grad():
            tok = self.enc(**inputs)
        return tok.mean(dim=1).mean(dim=0).cpu().numpy()


def features(a):
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    ubm = None if a.no_ubm else UBM()
    sets = {
        "tononi": (Path(a.tononi), "Experience (NE:0,CEWR:1,CE:2)  ", {2: 1, 0: 0}),
        "zhang": (Path(a.zhang), "Experience", {2: 1, 0: 0}),
    }
    for name, (d, col, lab) in sets.items():
        rec = pd.read_csv(d / "Records.csv")
        rec = rec[rec[col].isin(lab)]
        if name == "zhang":
            rec = rec[rec["Last sleep stage"].isin([1, 2, 3])]   # NREM
        X, Xm, Xp, U, y, g, st, files, sk = [], [], [], [], [], [], [], [], []
        idx_m = idx_p = None
        for _, r in rec.iterrows():
            raw = load(d / "Data" / "PSG" / r["Filename"], name)
            if raw is None:
                sk.append(r["Filename"])
                continue
            full, raw = raw, last24(raw)
            bp = bandpower(raw)
            if idx_m is None:
                idx_m, idx_p = nearest(raw, MUSE), posterior(raw)
                (out / f"h1_{name}_canales.json").write_text(json.dumps(
                    {"muse4": [raw.ch_names[i] for i in idx_m],
                     "posteriores": [raw.ch_names[i] for i in idx_p]}, indent=1))
            X.append(bp.ravel())
            Xm.append(bp[idx_m].ravel())
            Xp.append(bp[idx_p, 0].mean())
            if ubm is not None:
                U.append(ubm(full))
            y.append(lab[r[col]])
            g.append(r["Subject ID"])
            st.append(r["Last sleep stage"])
            files.append(r["Filename"])
            print(name, r["Filename"], y[-1], flush=True)
        np.savez_compressed(out / f"h1_{name}_feat.npz", X=np.array(X), Xm=np.array(Xm), Xp=np.array(Xp),
                            U=np.array(U), y=np.array(y), g=np.array(g), stage=np.array(st),
                            files=np.array(files), skipped=np.array(sk))


def loso_bacc(X, y, g):
    pred = np.zeros_like(y)
    for s in np.unique(g):
        te = g == s
        if len(np.unique(y[~te])) < 2:
            pred[te] = np.bincount(y[~te]).argmax()
            continue
        m = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, class_weight="balanced", max_iter=2000))
        m.fit(X[~te], y[~te])
        pred[te] = m.predict(X[te])
    return balanced_accuracy_score(y, pred)


def perm_within(y, g, rng):
    yp = y.copy()
    for s in np.unique(g):
        i = np.where(g == s)[0]
        yp[i] = y[rng.permutation(i)]
    return yp


def test(X, y, g, n_perm, seed=0):
    obs = loso_bacc(X, y, g)
    rngs = [np.random.default_rng([seed, k]) for k in range(n_perm)]
    null = Parallel(n_jobs=-1)(delayed(loso_bacc)(X, perm_within(y, g, r), g) for r in rngs)
    p = (1 + np.sum(np.array(null) >= obs)) / (n_perm + 1)
    return {"bacc": float(obs), "p": float(p), "null_media": float(np.mean(null)),
            "null_p95": float(np.percentile(null, 95))}


def stats(a):
    out = Path(a.out)
    res = {}
    for name in ["tononi", "zhang"]:
        f = np.load(out / f"h1_{name}_feat.npz", allow_pickle=True)
        y, g = f["y"], f["g"]
        r = {"n": int(len(y)), "n_exp": int(y.sum()), "n_noexp": int((1 - y).sum()),
             "n_sujetos": int(len(np.unique(g))), "omitidos": f["skipped"].tolist()}
        r["linea_base"] = test(f["X"], y, g, a.perm)
        if f["U"].size:
            r["ubm_tiny"] = test(f["U"], y, g, a.perm)
        r["muse4_linea_base"] = test(f["Xm"], y, g, a.perm)
        if name == "zhang":
            st = pd.get_dummies(f["stage"].astype(str)).to_numpy(float)
            r["solo_estadio"] = test(st, y, g, a.perm)
        # zona caliente posterior: delta exp < no exp, prueba de signo por sujeto
        d = []
        for s in np.unique(g):
            m = g == s
            if y[m].min() == 0 and y[m].max() == 1:
                d.append(f["Xp"][m & (y == 1)].mean() - f["Xp"][m & (y == 0)].mean())
        d = np.array(d)
        r["posterior_delta"] = {"n_sujetos": int(len(d)), "dif_mediana_log": float(np.median(d)),
                                "frac_exp_menor": float(np.mean(d < 0)),
                                "p_signo_unilateral": float(binomtest(int(np.sum(d < 0)), len(d), 0.5,
                                                                      alternative="greater").pvalue)}
        res[name] = r
    crit = {}
    for m in ["linea_base", "ubm_tiny"]:
        if m in res["tononi"] and m in res["zhang"]:
            crit[m] = {"primario": res["tononi"][m]["p"] < 0.05 and res["tononi"][m]["bacc"] > 0.5,
                       "replica": res["zhang"][m]["p"] < 0.05 and res["zhang"][m]["bacc"] > 0.5}
    res["criterio_H1"] = crit
    res["H1_apoyada"] = any(v["primario"] and v["replica"] for v in crit.values())
    res["ubm_revision"] = UBM_REV
    (out / "h1_resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["features", "stats"])
    ap.add_argument("tononi", nargs="?")
    ap.add_argument("zhang", nargs="?")
    ap.add_argument("--out", default="results/E6")
    ap.add_argument("--perm", type=int, default=1000)
    ap.add_argument("--no-ubm", action="store_true")
    a = ap.parse_args()
    features(a) if a.cmd == "features" else stats(a)
