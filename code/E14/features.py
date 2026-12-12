"""E14 feature extraction: per participant and recording, broadband power (A), LZ complexity (C)
and spectrum-controlled complexity (C_spec), following preregistro/E14-analytic-idealism-filter-dmt.md.
Usage: python features.py <data_dir> <out_csv>"""
import glob, os, re, sys
from multiprocessing import Pool
import numpy as np
import mne
from scipy.signal import welch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lz import lz_norm, phase_randomise

mne.set_log_level("ERROR")
SF = 500.0
EPOCH = int(2 * SF)
DROP = {"M1", "M2", "Status"}
BDF_ORDER = None
N_SURR = 5


def find(data, sid, cond):
    pats = [f"[sS]{sid:02d}[-_]{cond}.bdf", f"[sS]{sid:02d}[-_]{cond}.xdf"]
    for p in pats:
        hit = [f for f in glob.glob(os.path.join(data, "*")) if re.fullmatch(p.replace(".", r"\.").replace("[-_]", "[-_]").replace("[sS]", "[sS]"), os.path.basename(f), flags=re.I)]
        if hit:
            return hit[0]
    return None


def load(path, bdf_names):
    if path.lower().endswith(".bdf"):
        raw = mne.io.read_raw_bdf(path, preload=True)
        raw.pick([c for c in raw.ch_names if c not in DROP])
        return raw
    import pyxdf
    streams, _ = pyxdf.load_xdf(path)
    st = [s for s in streams if s["info"]["type"][0].upper() == "EEG" or s["info"]["name"][0].upper() == "EEG"][0]
    x = np.asarray(st["time_series"], float).T
    labels = None
    try:
        labels = [c["label"][0] for c in st["info"]["desc"][0]["channels"][0]["channel"]]
    except Exception:
        pass
    eeg_names = [c for c in bdf_names if c != "Status"]
    names = labels if labels and len(labels) == x.shape[0] else eeg_names[: x.shape[0]]
    # units: BDF is read in volts; XDF from the same device is in microvolts if values are large
    if np.median(np.abs(x)) > 1e-2:
        x = x * 1e-6
    info = mne.create_info(names, float(st["info"]["nominal_srate"][0]), "eeg")
    raw = mne.io.RawArray(x, info)
    raw.pick([c for c in raw.ch_names if c not in DROP])
    return raw


def epochs_of(raw):
    raw = raw.copy().set_eeg_reference("average", projection=False)
    raw.filter(1.0, 45.0, fir_design="firwin")
    x = raw.get_data()
    n = x.shape[1] // EPOCH
    return x[:, : n * EPOCH].reshape(x.shape[0], n, EPOCH).transpose(1, 0, 2)  # epochs, ch, t


def clean_mask(ep):
    p2p = (ep.max(axis=2) - ep.min(axis=2)).max(axis=1)
    med = np.median(p2p)
    mad = np.median(np.abs(p2p - med))
    return p2p <= med + 5 * mad


def measures(ep, rng, spec=True):
    f, p = welch(ep, fs=SF, nperseg=EPOCH, window="hann", axis=2)
    bb = (f >= 1) & (f <= 45)
    na = bb & ~((f > 7) & (f < 13))
    A = np.log10(p[:, :, bb].sum(axis=2).mean())
    A_noalpha = np.log10(p[:, :, na].sum(axis=2).mean())
    C = np.empty(ep.shape[:2])
    Cs = np.empty(ep.shape[:2]) if spec else None
    for i in range(ep.shape[0]):
        for j in range(ep.shape[1]):
            c = lz_norm(ep[i, j], rng)
            C[i, j] = c
            if spec:
                s = np.mean([lz_norm(phase_randomise(ep[i, j], rng), rng) for _ in range(N_SURR)])
                Cs[i, j] = c / s
    return dict(A=A, A_noalpha=A_noalpha, C=C.mean(), C_spec=Cs.mean() if spec else np.nan)


def subject(args):
    data, sid, bdf_names = args
    rng = np.random.default_rng(14 + sid)
    rows = []
    files = {c: find(data, sid, c) for c in ("DMT", "EC", "EO")}
    if files["DMT"] is None or files["EC"] is None:
        return [dict(sid=sid, excluded="missing file")]
    raws = {c: load(p, bdf_names) for c, p in files.items() if p}
    common = sorted(set.intersection(*[set(r.ch_names) for r in raws.values()]))
    for r in raws.values():
        r.pick(common)
    # bad channels: flat or SD > 5x median channel SD in either DMT or EC
    bad = set()
    for c in ("DMT", "EC"):
        sd = raws[c].copy().filter(1.0, 45.0, fir_design="firwin").get_data().std(axis=1)
        med = np.median(sd)
        bad |= {common[k] for k in np.where((sd < 1e-7) | (sd > 5 * med))[0]}
    keep = [ch for ch in common if ch not in bad]
    out = dict(sid=sid, n_ch=len(keep), bad_ch=";".join(sorted(bad)), excluded="")
    if len(keep) < 16:
        out["excluded"] = "fewer than 16 channels"
        return [out]
    for c, r in raws.items():
        r.pick(keep)
        ep = epochs_of(r)
        m = clean_mask(ep)
        out[f"n_ep_{c}"] = int(m.sum())
        if c in ("DMT", "EC") and m.sum() < 60:
            out["excluded"] = f"fewer than 60 clean epochs in {c}"
            return [out]
        for k, v in measures(ep[m], rng, spec=(c != "EO")).items():
            out[f"{k}_{c}"] = v
        for k, v in measures(ep, rng, spec=False).items():  # R2: no epoch rejection
            if k != "C_spec":
                out[f"{k}_{c}_norej"] = v
        if c == "DMT":  # S4: first half of the DMT recording
            idx = np.arange(ep.shape[0])
            h = idx < ep.shape[0] // 2
            for k, v in measures(ep[m & h], rng, spec=False).items():
                if k != "C_spec":
                    out[f"{k}_DMT_half1"] = v
    return [out]


if __name__ == "__main__":
    data, out_csv = sys.argv[1], sys.argv[2]
    first = sorted(glob.glob(os.path.join(data, "*.bdf")))[0]
    bdf_names = mne.io.read_raw_bdf(first).ch_names
    sids = sorted({int(re.match(r"[sS](\d+)", os.path.basename(f)).group(1)) for f in glob.glob(os.path.join(data, "*.[bx]df"))})
    with Pool(4) as pool:
        res = pool.map(subject, [(data, s, bdf_names) for s in sids])
    import pandas as pd
    pd.DataFrame([r for rr in res for r in rr]).to_csv(out_csv, index=False)
    print("wrote", out_csv)
