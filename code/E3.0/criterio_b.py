"""E3.0 criterio B: ¿bastan 4 canales tipo Muse? (MNE sample, 60 EEG, 4 clases).

Fijado antes de ver datos (ver README):
- Datos: MNE sample (sample_audvis_raw.fif), solo EEG, canales malos fuera.
  Clases: auditivo izq/der, visual izq/der (azar = 0,25). Ventana 0-1 s tras el estímulo.
- Subconjuntos reales por posición (no al azar): el electrodo del gorro más cercano a
  cada posición estándar 10-05 (esfera ajustada por mínimos cuadrados, radio 1):
  muse4 = AF7, AF8, TP9, TP10; openbci8 = Fp1, Fp2, C3, C4, P7, P8, O1, O2; full = todos.
- Métodos: (1) línea base simple: paso bajo 20 Hz, remuestreo a 25 Hz, vector
  canales x tiempo, estandarizado, regresión logística (C=1). (2) UBM tiny (pesos
  fijados por revisión) congelado: media de tokens, estandarizado, regresión logística.
- Validación: StratifiedKFold 5 (semilla fija); exactitud balanceada sobre todas las
  predicciones fuera de pliegue; IC 95 % bootstrap (2.000 remuestreos de ensayos).
- Decisión por método: punto medio = (0,25 + exactitud full)/2. Muse "falla" con un
  método si el límite superior de su IC queda bajo el punto medio. Muse se DESCARTA
  solo si falla con los dos métodos (basta un pipeline razonable que funcione).
  Mismo criterio para openbci8 (informativo).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import mne
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

UBM_REV = "ff11aae548ba58e318f041e2aed581ee69f85383"
SUBSETS = {
    "muse4": ["AF7", "AF8", "TP9", "TP10"],
    "openbci8": ["Fp1", "Fp2", "C3", "C4", "P7", "P8", "O1", "O2"],
}
EVENT_ID = {"aud/left": 1, "aud/right": 2, "vis/left": 3, "vis/right": 4}
SEED = 20261210


def sphere(p):
    """Proyecta a la esfera unidad tras ajustar el centro por mínimos cuadrados."""
    A = np.c_[2 * p, np.ones(len(p))]
    c = np.linalg.lstsq(A, (p ** 2).sum(axis=1), rcond=None)[0][:3]
    p = p - c
    return p / np.linalg.norm(p, axis=1, keepdims=True)


def nearest_subsets(raw):
    pos = np.array([raw.info["chs"][raw.ch_names.index(c)]["loc"][:3] for c in raw.ch_names])
    mont = mne.channels.make_standard_montage("standard_1005")
    tmp = mne.create_info(mont.ch_names, 1000.0, "eeg")
    tmp.set_montage(mont)
    std = {c: tmp["chs"][i]["loc"][:3] for i, c in enumerate(tmp.ch_names)}
    names = list(std)
    S = sphere(np.array([std[c] for c in names]))
    P = sphere(pos)
    out = {"full": {"channels": list(raw.ch_names)}}
    for k, targets in SUBSETS.items():
        chosen, dist = [], []
        for t in targets:
            v = S[names.index(t)]
            d = np.linalg.norm(P - v, axis=1)
            for i in np.argsort(d):
                if raw.ch_names[i] not in chosen:
                    chosen.append(raw.ch_names[i])
                    dist.append(float(d[i]))
                    break
        out[k] = {"targets": targets, "channels": chosen, "dist_unit_sphere": dist}
    return out


def boot_ci(y, yhat, n=2000, seed=SEED):
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(y), size=(n, len(y)))
    vals = [balanced_accuracy_score(y[i], yhat[i]) for i in idx]
    return [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]


def evaluate(X, y):
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=5000))
    cv = StratifiedKFold(5, shuffle=True, random_state=SEED)
    yhat = cross_val_predict(clf, X, y, cv=cv)
    return {"bacc": float(balanced_accuracy_score(y, yhat)), "ci95": boot_ci(y, yhat)}


def baseline_features(raw, events, chans):
    r = raw.copy().pick(chans).filter(None, 20.0, verbose=False)
    ep = mne.Epochs(r, events, EVENT_ID, tmin=0.0, tmax=1.0, baseline=None, preload=True, verbose=False)
    ep.resample(25.0, verbose=False)
    return ep.get_data().reshape(len(ep), -1), ep.events[:, 2]


def ubm_features(raw, events, chans, size, cache):
    import torch
    from universal_brain import load_encoder, load_processor

    if "enc" not in cache:
        cache["proc"] = load_processor(size, device="eeg", revision=UBM_REV)
        cache["enc"] = load_encoder(size, device="eeg", revision=UBM_REV)
    r = raw.copy().pick(chans)
    starts = ((events[:, 0] - raw.first_samp) / raw.info["sfreq"]).tolist()
    inputs = cache["proc"](r, starts=starts, duration=1.0)
    with torch.no_grad():
        tok = cache["enc"](**inputs)
    return tok.mean(dim=1).cpu().numpy(), events[:, 2]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/E3.0")
    ap.add_argument("--size", default="tiny")
    ap.add_argument("--no-ubm", action="store_true")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    path = mne.datasets.sample.data_path() / "MEG" / "sample" / "sample_audvis_raw.fif"
    raw = mne.io.read_raw_fif(path, preload=True, verbose=False)
    events = mne.find_events(raw, stim_channel="STI 014", verbose=False)
    events = events[np.isin(events[:, 2], list(EVENT_ID.values()))]
    raw.pick("eeg", exclude="bads")
    subsets = nearest_subsets(raw)

    res = {"n_trials": int(len(events)), "chance": 0.25, "subsets": subsets, "methods": {}}
    cache = {}
    methods = ["baseline"] + ([] if a.no_ubm else [f"ubm_{a.size}"])
    for m in methods:
        res["methods"][m] = {}
        for k, s in subsets.items():
            if m == "baseline":
                X, y = baseline_features(raw, events, s["channels"])
            else:
                X, y = ubm_features(raw, events, s["channels"], a.size, cache)
            res["methods"][m][k] = evaluate(X, y)
            print(m, k, res["methods"][m][k], flush=True)

    fails = {}
    for m, r in res["methods"].items():
        mid = (0.25 + r["full"]["bacc"]) / 2
        r["midpoint"] = mid
        for k in SUBSETS:
            r[k]["falla"] = bool(r[k]["ci95"][1] < mid)
            fails.setdefault(k, []).append(r[k]["falla"])
    res["decision"] = {
        k: ("DESCARTAR" if all(v) else "VALE") for k, v in fails.items()
    }
    res["ubm_revision"] = UBM_REV
    (out / "criterio_b.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res["decision"], indent=2))


if __name__ == "__main__":
    main()
