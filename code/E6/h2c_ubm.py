"""E6 · H2c (secundario): sonda UBM vigilia/sueño en Sleep-EDF y su punto de inflexión.

Primera noche válida por sujeto (las de h2_noches.csv). Ventanas de 8 s cada 10 s en [-30, +10] min
respecto a SO, con Fpz-Cz → "Fpz" y Pz-Oz → "Pz" (posición del electrodo activo). Embeddings UBM tiny
(media de tokens), sonda logística vigilia (W) vs sueño (S1-S4, R) con 5 pliegues por sujeto,
P(sueño) fuera de pliegue como trayectoria; bisagra igual que H2a.
Uso: python h2c_ubm.py DIR_SC SC-subjects.xls --out results/E6
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

import mne
import numpy as np
import pandas as pd
from scipy.ndimage import uniform_filter1d
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score
from sklearn.model_selection import GroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).parent))
import h2_sleepedf as h  # noqa: E402
from h1_dream import UBM  # noqa: E402

STEP, W = 10.0, 8.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sc_dir")
    ap.add_argument("subjects_xls")
    ap.add_argument("--out", default="results/E6")
    a = ap.parse_args()
    out, sc = Path(a.out), Path(a.sc_dir)
    cache = out / "h2c_emb.npz"
    df = pd.read_csv(out / "h2_noches.csv")
    first = df.sort_values("night").groupby("subject").head(1)
    subj = pd.read_excel(a.subjects_xls).set_index(["subject", "night"])
    if cache.exists():
        z = np.load(cache)
        E, Y, G, T = z["E"], z["Y"], z["G"], z["T"]
    else:
        ubm = UBM()
        E, Y, G, T = [], [], [], []
        for _, r in first.iterrows():
            sid, nn = int(r.subject), int(r.night)
            psg = sorted(sc.glob(f"SC4{sid:02d}{nn}*-PSG.edf"))[0]
            hyp = sorted(sc.glob(f"SC4{sid:02d}{nn}*-Hypnogram.edf"))[0]
            raw = mne.io.read_raw_edf(psg, include=["EEG Fpz-Cz", "EEG Pz-Oz"], preload=True, verbose=False)
            start = raw.info["meas_date"].replace(tzinfo=None)
            lights = subj.loc[(sid, nn), "LightsOff"]
            if isinstance(lights, str):
                lights = dt.time(*map(int, re.findall(r"\d+", lights)[:3]))
            lo = dt.datetime.combine(start.date(), lights)
            if lo < start:
                lo += dt.timedelta(days=1)
            t_l = (lo - start).total_seconds()
            lab = h.stages(hyp, int(raw.times[-1] // 30))
            so = h.sleep_onset(lab, t_l)
            t_so = so * 30
            c0 = max(0.0, t_so - 40 * 60)
            raw.crop(c0, min(raw.times[-1], t_so + 12 * 60))
            raw.rename_channels({"EEG Fpz-Cz": "Fpz", "EEG Pz-Oz": "Pz"})
            raw.set_channel_types({"Fpz": "eeg", "Pz": "eeg"})
            raw.set_montage("standard_1005", verbose=False)
            rel = np.arange(-30 * 60, 10 * 60 - W + 1e-9, STEP)          # inicio de ventana rel. SO
            starts = (t_so + rel - c0).tolist()
            inp = ubm.proc(raw, starts=starts, duration=W)
            import torch

            with torch.no_grad():
                emb = ubm.enc(**inp).mean(dim=1).cpu().numpy()
            mid = t_so + rel + W / 2
            st = lab[(mid // 30).astype(int)]
            y = np.where(np.isin(st, list(h.SLEEP)), 1, np.where(st == "Sleep stage W", 0, -1))
            E.append(emb), Y.append(y), G.append(np.full(len(y), sid)), T.append(rel + W / 2)
            print(sid, nn, emb.shape, flush=True)
        E, Y, G, T = map(np.concatenate, (E, Y, G, T))
        np.savez_compressed(cache, E=E, Y=Y, G=G, T=T)
    P = np.full(len(Y), np.nan)
    lab_ok = Y >= 0
    for tr, te in GroupKFold(5).split(E, Y, G):
        trl = tr[lab_ok[tr]]
        m = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, class_weight="balanced", max_iter=3000))
        m.fit(E[trl], Y[trl])
        P[te] = m.predict_proba(E[te])[:, 1]
    bacc = balanced_accuracy_score(Y[lab_ok], (P[lab_ok] > 0.5).astype(int))
    ts, rows = [], []
    spec = first.set_index("subject")["Fpz-Cz_t_star_min"]
    for s in np.unique(G):
        m = G == s
        t, p = T[m], uniform_filter1d(P[m], 6, mode="nearest")      # 1 min
        t_star = h.hinge(t, p) / 60
        ts.append(t_star)
        rows.append({"subject": int(s), "t_star_ubm_min": t_star, "t_star_espectral_min": float(spec[s])})
    ts = np.array(ts)
    e = pd.DataFrame(rows)
    e.to_csv(out / "h2c_noches.csv", index=False)
    res = {"n_sujetos": len(ts), "n_ventanas": int(len(Y)), "bacc_vigilia_sueno": float(bacc),
           "t_star_ubm_mediana_min": float(np.median(ts)), "IC95": h.boot_median(ts),
           "cumple_como_H2a": bool(h.boot_median(ts)[1] < 0),
           "t_star_espectral_mediana_min": float(e.t_star_espectral_min.median()),
           "dif_ubm_menos_espectral_mediana_min": float((e.t_star_ubm_min - e.t_star_espectral_min).median()),
           "spearman_ubm_espectral": float(e[["t_star_ubm_min", "t_star_espectral_min"]].corr("spearman").iloc[0, 1]),
           "ubm_revision": "ff11aae548ba58e318f041e2aed581ee69f85383"}
    (out / "h2c_resumen.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
