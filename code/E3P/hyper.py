"""E3-P / E9-P: between-brain coupling and synergy with public EEG hyperscanning data.

Implements preregistro/E3P-E9P-hiperescaneo-publico.md (fixed before data).
D1 = OpenNeuro ds008322 (Duorhythm, dyads, one amplifier); D2 = ds007822 (triads).

Usage: python hyper.py --d1 PATH_ds008322 --d2 PATH_ds007822 --out results/E3P [--skip-task]
"""
from __future__ import annotations

import argparse
import glob
import itertools
import json
import os
import warnings
from pathlib import Path

import mne
import numpy as np
import pandas as pd
from scipy.signal import hilbert
from scipy.stats import wilcoxon

warnings.filterwarnings("ignore")
mne.set_log_level("ERROR")

CH19 = ["Fp1", "Fp2", "F7", "F3", "Fz", "F4", "F8", "T7", "C3", "Cz", "C4", "T8",
        "P7", "P3", "Pz", "P4", "P8", "O1", "O2"]
ALIAS = {"T3": "T7", "T4": "T8", "T5": "P7", "T6": "P8"}
REGIONS = {"frontal": ["Fp1", "Fp2", "F7", "F3", "Fz", "F4", "F8"], "central": ["C3", "Cz", "C4"],
           "temporal": ["T7", "T8", "P7", "P8"], "parietal": ["P3", "Pz", "P4"], "occipital": ["O1", "O2"]}
BANDS = {"alpha": (8, 13), "theta": (4, 8), "beta": (13, 30), "gamma": (30, 45)}
LINE = (58, 62)
EP_S = 4.0
NPERM = 10000
SEED = 20261211


# ---------------------------------------------------------------- preprocessing
def neighbours():
    mont = mne.channels.make_standard_montage("standard_1020")
    pos = mont.get_positions()["ch_pos"]
    P = np.array([pos[c] for c in CH19])
    D = np.linalg.norm(P[:, None] - P[None], axis=-1)
    return {i: list(np.argsort(D[i])[1:4]) for i in range(len(CH19))}


NB = neighbours()


def fix_bad(x):
    """x: (19, n) µV. Bad channel if |robust z of log-var| > 5; interpolated by the mean of 3 neighbours."""
    lv = np.log(np.var(x, axis=1) + 1e-12)
    med = np.median(lv)
    mad = 1.4826 * np.median(np.abs(lv - med)) + 1e-9
    bad = [i for i in range(len(lv)) if abs(lv[i] - med) / mad > 5]
    if len(bad) > 4:
        return None, bad
    x = x.copy()
    for i in bad:
        good = [j for j in NB[i] if j not in bad] or [j for j in range(19) if j not in bad][:3]
        x[i] = x[good].mean(0)
    return x, bad


def bandpass(x, sr, lo, hi):
    return mne.filter.filter_data(x, sr, lo, hi, method="fir", phase="zero", verbose=False)


class Rec:
    """One person's recording: continuous segments -> labelled 4 s epochs."""

    def __init__(self, x, sr, segs, labels):
        # x: (19, n) average-referenced; segs: list of (start, end) samples; labels: one label per segment
        self.sr = sr
        self.epochs, self.lab = [], []
        ep = int(EP_S * sr)
        filt = {b: bandpass(x, sr, *f) for b, f in BANDS.items()}
        filt["broad"] = bandpass(x, sr, 1, 45)
        if LINE[1] < sr / 2:
            filt["line"] = bandpass(x, sr, *LINE)
        for (s0, s1), lab in zip(segs, labels):
            for e in range((s1 - s0) // ep):
                a, b = s0 + e * ep, s0 + (e + 1) * ep
                self.epochs.append((a, b))
                self.lab.append(lab)
        n = x.shape[1]
        pad = int(0.5 * sr)  # analytic signal with padding to avoid edges
        self.an = {}
        for b, y in filt.items():
            if b == "broad":
                continue
            self.an[b] = []
            for a, bb in self.epochs:
                lo, hi = max(0, a - pad), min(n, bb + pad)
                h = hilbert(y[:, lo:hi], axis=-1)
                self.an[b].append(h[:, a - lo:a - lo + (bb - a)].astype(np.complex64))
        self.broad = [filt["broad"][:, a:b].astype(np.float32) for a, b in self.epochs]
        p2p = np.array([np.ptp(w, axis=1).max() for w in self.broad])
        med = np.median(p2p)
        thr = med + 3 * 1.4826 * np.median(np.abs(p2p - med))
        self.ok = p2p <= thr


def prep_array(x, sr):
    x, bad = fix_bad(x)
    if x is None:
        return None, bad
    x = x - x.mean(0, keepdims=True)
    return x, bad


# ---------------------------------------------------------------- loading D1 / D2
def load_d1_run(root, sub, task):
    f = f"{root}/sub-{sub}/eeg/sub-{sub}_task-{task}_eeg.vhdr"
    raw = mne.io.read_raw_brainvision(f, preload=False)
    raw.pick(CH19).load_data()
    raw.resample(250)
    x = raw.get_data() * 1e6
    return x, 250.0


def d1_rest(root, sub, acq):
    x, sr = load_d1_run(root, sub, f"rest_acq-{acq}")
    x, bad = prep_array(x, sr)
    if x is None:
        return None, bad
    return Rec(x, sr, [(0, x.shape[1])], ["rest"]), bad


def d1_task(root, sub):
    x, sr = load_d1_run(root, sub, "duorhythm")
    x, bad = prep_array(x, sr)
    if x is None:
        return None, bad
    ev = pd.read_csv(f"{root}/sub-{sub}/eeg/sub-{sub}_task-duorhythm_events.tsv", sep="\t")
    tr = ev[ev.trial_type.isin(["simultaneous", "alternating", "free"])].sort_values("onset")
    segs = [(int(r.onset * sr), int((r.onset + 12.0) * sr)) for r in tr.itertuples()]
    segs = [(a, min(b, x.shape[1])) for a, b in segs]
    return Rec(x, sr, segs, list(tr.trial_type)), bad


def d2_load(root, sub, task):
    f = f"{root}/sub-{sub}/eeg/sub-{sub}_task-{task}_eeg.set"
    if task == "pdrest":
        raw = mne.io.read_raw_eeglab(f, preload=True)
        raw.rename_channels({k: v for k, v in ALIAS.items() if k in raw.ch_names})
        x = raw.copy().pick(CH19).get_data() * 1e6
        sr = raw.info["sfreq"]
        x, bad = prep_array(x, sr)
        if x is None:
            return None, bad
        return Rec(x, sr, [(0, x.shape[1])], ["rest"]), bad
    ep = mne.read_epochs_eeglab(f)
    ep.rename_channels({k: v for k, v in ALIAS.items() if k in ep.ch_names})
    d = ep.copy().pick(CH19).get_data() * 1e6  # (40, 19, n)
    sr = ep.info["sfreq"]
    # concatenate 5 s epochs (each is its own segment; the first 4 s block is used)
    x = np.concatenate(list(d), axis=1)
    x, bad = prep_array(x, sr)
    if x is None:
        return None, bad
    L = d.shape[2]
    segs = [(i * L, i * L + int(EP_S * sr)) for i in range(d.shape[0])]
    return Rec(x, sr, segs, ["decision"] * d.shape[0]), bad


# ---------------------------------------------------------------- pair metrics
def _z(v):
    v = v - v.mean(-1, keepdims=True)
    return v / (v.std(-1, keepdims=True) + 1e-12)


def fz(r):
    return np.arctanh(np.clip(r, -0.999, 0.999))


def epoch_metrics(A, ia, B, ib):
    """Metrics between epoch ia of A and epoch ib of B."""
    out = {}
    for b in BANDS:
        ea, eb = np.abs(A.an[b][ia]), np.abs(B.an[b][ib])
        n = ea.shape[1]
        out[f"aec_{b}"] = fz(_z(ea) @ _z(eb).T / n).mean()
    # orthogonalized (Hipp 2012), symmetric, alpha
    a, bb = A.an["alpha"][ia], B.an["alpha"][ib]
    n = a.shape[1]
    za, zb = _z(np.abs(a)), _z(np.abs(bb))
    acc = np.zeros((19, 19))
    for i in range(19):
        bo = np.abs(np.imag(bb * np.conj(a[i]) / (np.abs(a[i]) + 1e-12)))  # B ⟂ A_i
        acc[i] += (_z(bo) @ za[i]) / n
        ao = np.abs(np.imag(a * np.conj(bb[i]) / (np.abs(bb[i]) + 1e-12)))  # A ⟂ B_i (column i)
        acc[:, i] += (_z(ao) @ zb[i]) / n
    out["aec_orth"] = fz(acc / 2).mean()
    wa, wb = A.broad[ia], B.broad[ib]
    out["wave"] = np.abs(_z(wa) @ _z(wb).T / wa.shape[1]).mean()
    if "line" in A.an:
        la, lb = np.abs(A.an["line"][ia]), np.abs(B.an["line"][ib])
        out["aec_line"] = fz(_z(la) @ _z(lb).T / la.shape[1]).mean()
    return out


def pair_score(A, B, lab=None, shift=0):
    """Mean over epochs valid in both. Matched by order within the label."""
    ia = [i for i, l in enumerate(A.lab) if lab is None or l == lab]
    ib = [i for i, l in enumerate(B.lab) if lab is None or l == lab]
    n = min(len(ia), len(ib))
    ia, ib = ia[:n], ib[:n]
    if shift:
        ib = ib[shift % n:] + ib[:shift % n]
    acc, k = {}, 0
    for x, y in zip(ia, ib):
        if not (A.ok[x] and B.ok[y]):
            continue
        m = epoch_metrics(A, x, B, y)
        for key, v in m.items():
            acc[key] = acc.get(key, 0) + v
        k += 1
    if k == 0:
        return None
    r = {key: v / k for key, v in acc.items()}
    r["n_ep"] = k
    return r


def shift_null(A, B, lab=None, key="aec_alpha"):
    ia = [i for i, l in enumerate(A.lab) if lab is None or l == lab]
    n = min(len(ia), len([i for i, l in enumerate(B.lab) if lab is None or l == lab]))
    vals = []
    for s in range(3, n - 2):  # shifts from 12 s to length - 12 s, in multiples of 4 s
        r = pair_score(A, B, lab, shift=s)
        if r:
            vals.append(r[key])
    return float(np.mean(vals)) if vals else np.nan


# ---------------------------------------------------------------- O-information
def regional_series(R, idx_eps):
    """(5, T) log alpha envelope per region, 250 ms bins, given epochs only."""
    ci = {c: i for i, c in enumerate(CH19)}
    out = []
    for e in idx_eps:
        env = np.log(np.abs(R.an["alpha"][e]) + 1e-9)
        bins = int(EP_S * 4)
        L = env.shape[1] // bins
        reg = np.stack([env[[ci[c] for c in chs]].mean(0) for chs in REGIONS.values()])
        out.append(reg[:, :bins * L].reshape(5, bins, L).mean(-1))
    return np.concatenate(out, axis=1) if out else None


def gauss_H(C):
    k = C.shape[0]
    return 0.5 * (k * np.log(2 * np.pi * np.e) + np.linalg.slogdet(C)[1])


def oinfo(X):
    X = _z(X)
    C = np.cov(X)
    n = C.shape[0]
    H = gauss_H(C)
    s = 0.0
    for j in range(n):
        m = [i for i in range(n) if i != j]
        s += gauss_H(C[[j]][:, [j]]) - gauss_H(C[np.ix_(m, m)])
    return (n - 2) * H + s


def delta_O(recs, lab=None):
    """ΔO = O(all) − Σ O(person) over epochs valid in all members (matched by order)."""
    lists = [[i for i, l in enumerate(R.lab) if lab is None or l == lab] for R in recs]
    n = min(len(x) for x in lists)
    keep = [k for k in range(n) if all(R.ok[lists[j][k]] for j, R in enumerate(recs))]
    if len(keep) < 5:
        return np.nan
    S = [regional_series(R, [lists[j][k] for k in keep]) for j, R in enumerate(recs)]
    return oinfo(np.concatenate(S)) - sum(oinfo(s) for s in S)


# ---------------------------------------------------------------- tests
def derangements(n, rng, nperm):
    out = []
    while len(out) < nperm:
        p = rng.permutation(n)
        if np.all(p != np.arange(n)):
            out.append(p)
    return np.array(out)


def perm_dyad(M, rng, lower_is_effect=False):
    """M[g,h]: metric of P1 of g with P2 of h. Real = diagonal. Null = matchings with no real pair."""
    n = M.shape[0]
    real = np.nanmean(np.diag(M))
    P = derangements(n, rng, NPERM)
    null = np.array([np.nanmean(M[np.arange(n), p]) for p in P])
    pseudo = np.nanmean(M[~np.eye(n, dtype=bool)])
    if lower_is_effect:
        p = (1 + np.sum(null <= real)) / (1 + NPERM)
    else:
        p = (1 + np.sum(null >= real)) / (1 + NPERM)
    return {"real": real, "pseudo": pseudo, "diff": real - pseudo, "p": float(p), "n": int(n)}


def triad_perms(n, rng, nperm):
    out = []
    while len(out) < nperm:
        p2, p3 = rng.permutation(n), rng.permutation(n)
        g = np.arange(n)
        if np.all(p2 != g) and np.all(p3 != g) and np.all(p2 != p3):
            out.append((p2, p3))
    return out


def perm_triad(M12, M13, M23, rng):
    n = M12.shape[0]
    g = np.arange(n)
    real = np.nanmean((np.diag(M12) + np.diag(M13) + np.diag(M23)) / 3)
    null = []
    for p2, p3 in triad_perms(n, rng, NPERM):
        null.append(np.nanmean((M12[g, p2] + M13[g, p3] + M23[p2, p3]) / 3))
    null = np.array(null)
    return {"real": real, "pseudo": float(null.mean()), "diff": real - float(null.mean()),
            "p": float((1 + np.sum(null >= real)) / (1 + NPERM)), "n": int(n)}


def boot_ci(x, rng, B=2000):
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    bs = [rng.choice(x, len(x)).mean() for _ in range(B)]
    return [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]


def wil(x):
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    if len(x) < 3:
        return np.nan
    return float(wilcoxon(x, alternative="greater").pvalue)


def residualize(Ms, covs):
    """Regress the metric on covariates at pair level (all real and pseudo cells)."""
    y = np.concatenate([M.ravel() for M in Ms])
    X = np.column_stack([np.ones_like(y)] + [np.concatenate([c.ravel() for c in cv]) for cv in covs])
    ok = ~np.isnan(y) & ~np.isnan(X).any(1)
    beta = np.linalg.lstsq(X[ok], y[ok], rcond=None)[0]
    res = y - X @ beta
    out, i = [], 0
    for M in Ms:
        out.append(res[i:i + M.size].reshape(M.shape))
        i += M.size
    return out, beta.tolist()


KEYS = ["aec_alpha", "aec_theta", "aec_beta", "aec_gamma", "aec_orth", "wave", "aec_line"]


def matrix(P1, P2, lab=None):
    n = len(P1)
    Ms = {k: np.full((n, n), np.nan) for k in KEYS}
    nep = np.zeros((n, n))
    for g in range(n):
        for h in range(n):
            if P1[g] is None or P2[h] is None:
                continue
            r = pair_score(P1[g], P2[h], lab)
            if r:
                for k in KEYS:
                    if k in r:
                        Ms[k][g, h] = r[k]
                nep[g, h] = r["n_ep"]
    return Ms, nep


def analyse_pairs(Ms, rng, label):
    """Primary + gates for a set of dyads (g×h matrices)."""
    res = {"label": label}
    for k in KEYS:
        if not np.all(np.isnan(Ms[k])):
            res[k] = perm_dyad(Ms[k], rng)
    (r,), beta = residualize([Ms["aec_alpha"]], [[Ms["wave"]]] + ([[Ms["aec_line"]]] if "aec_line" in Ms else []))
    res["gate_resid"] = perm_dyad(r, rng)
    res["gate_beta"] = beta
    return res


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--d1", required=True)
    ap.add_argument("--d2", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--skip-task", action="store_true")
    ap.add_argument("--only-task", action="store_true", help="run only the D1 task positive control and merge into existing results")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    R = {"prereg_sha256": os.environ.get("PREREG_SHA", "")}
    log = []
    if a.only_task and (out / "resultados.json").exists():
        R = json.load(open(out / "resultados.json"))

    part = pd.read_csv(f"{a.d1}/participants.tsv", sep="\t")
    dy = []
    for pr, g in part.groupby("pair", sort=True):
        s = sorted(g.participant_id.str.replace("sub-", ""))
        dy.append((pr, s[0], s[1]))
    if a.only_task:
        return task_control(a, dy, R, rng, out, log)
    # ----- D1
    part = pd.read_csv(f"{a.d1}/participants.tsv", sep="\t")
    dy = []
    for pr, g in part.groupby("pair", sort=True):
        s = sorted(g.participant_id.str.replace("sub-", ""))
        dy.append((pr, s[0], s[1]))
    d1 = {}
    for acq in ["pre", "post"]:
        P1, P2 = [], []
        for pr, s1, s2 in dy:
            r1, b1 = d1_rest(a.d1, s1, acq)
            r2, b2 = d1_rest(a.d1, s2, acq)
            log.append(f"D1 {acq} {pr}: bad {b1}/{b2}; valid {None if r1 is None else int(r1.ok.sum())}/{None if r2 is None else int(r2.ok.sum())} of {None if r1 is None else len(r1.ok)}")
            P1.append(r1)
            P2.append(r2)
        d1[acq] = (P1, P2)
        print("D1", acq, "loaded", flush=True)
    M = {acq: matrix(*d1[acq]) for acq in d1}
    for acq in M:
        np.savez(out / f"D1_rest_{acq}_matrices.npz", **M[acq][0], nep=M[acq][1])
    pooled = {k: np.nanmean([M["pre"][0][k], M["post"][0][k]], axis=0) for k in KEYS}
    R["HP1_D1_rest"] = analyse_pairs(pooled, rng, "D1 rest pre+post")
    R["D1_rest_pre"] = analyse_pairs(M["pre"][0], rng, "D1 rest pre")
    R["D1_rest_post"] = analyse_pairs(M["post"][0], rng, "D1 rest post")
    exc = {}
    for acq in ["pre", "post"]:
        P1, P2 = d1[acq]
        ex = []
        for g in range(len(P1)):
            if P1[g] is None or P2[g] is None:
                ex.append(np.nan)
                continue
            ex.append(M[acq][0]["aec_alpha"][g, g] - shift_null(P1[g], P2[g]))
        exc[acq] = np.array(ex)
    pool_ex = np.nanmean([exc["pre"], exc["post"]], axis=0)
    R["HP1_D1_rest"]["shift_excess_mean"] = float(np.nanmean(pool_ex))
    R["HP1_D1_rest"]["shift_excess_ci"] = boot_ci(pool_ex, rng)
    R["HP1_D1_rest"]["shift_p_wilcoxon"] = wil(pool_ex)
    R["HP1_D1_rest"]["shift_excess_per_dyad"] = pool_ex.tolist()
    d = exc["post"] - exc["pre"]
    R["HP2_D1_post_minus_pre"] = {"mean": float(np.nanmean(d)), "ci": boot_ci(d, rng), "p_wilcoxon": wil(d),
                                  "pre": exc["pre"].tolist(), "post": exc["post"].tolist()}
    # O-info D1 (rest, mean of pre and post)
    O = {}
    for acq in ["pre", "post"]:
        P1, P2 = d1[acq]
        n = len(P1)
        Om = np.full((n, n), np.nan)
        for g in range(n):
            for h in range(n):
                if P1[g] is not None and P2[h] is not None:
                    Om[g, h] = delta_O([P1[g], P2[h]])
        O[acq] = Om
    R["HP4_D1_rest_oinfo"] = perm_dyad(np.nanmean([O["pre"], O["post"]], axis=0), rng, lower_is_effect=True)
    print("D1 rest done", flush=True)
    json.dump(R, open(out / "resultados.json", "w"), indent=1, default=float)

    # ----- D2
    subs = sorted({Path(p).name.split("_")[0].replace("sub-", "") for p in glob.glob(f"{a.d2}/sub-*")})
    groups = sorted({s[:3] for s in subs})
    for task, key in [("pdrest", "HP3_D2_rest"), ("pddecision", "HP0_D2_decision")]:
        T = {}
        for gname in groups:
            T[gname] = []
            for slot in ["S01", "S02", "S03"]:
                r, b = d2_load(a.d2, gname + slot, task)
                T[gname].append(r)
                log.append(f"D2 {task} {gname}{slot}: bad {b}; valid {None if r is None else int(r.ok.sum())} of {None if r is None else len(r.ok)}")
        G = [T[g] for g in groups]
        n = len(G)
        mats = {}
        for (i, j) in [(0, 1), (0, 2), (1, 2)]:
            mats[(i, j)] = matrix([x[i] for x in G], [x[j] for x in G])[0]
        np.savez(out / f"D2_{task}_matrices.npz", **{f"{k}_{i}{j}": mats[(i, j)][k] for (i, j) in mats for k in KEYS})
        res = {}
        for k in KEYS:
            if np.all(np.isnan(mats[(0, 1)][k])):
                continue
            res[k] = perm_triad(mats[(0, 1)][k], mats[(0, 2)][k], mats[(1, 2)][k], rng)
        covs = [[mats[ij]["wave"] for ij in mats]]
        if not np.all(np.isnan(mats[(0, 1)]["aec_line"])):
            covs.append([mats[ij]["aec_line"] for ij in mats])
        rs, beta = residualize([mats[ij]["aec_alpha"] for ij in mats], covs)
        res["gate_resid"] = perm_triad(*rs, rng)
        res["gate_beta"] = beta
        if task == "pdrest":
            ex = []
            for x in G:
                if any(r is None for r in x):
                    ex.append(np.nan)
                    continue
                e = []
                for (i, j) in [(0, 1), (0, 2), (1, 2)]:
                    real = pair_score(x[i], x[j])
                    e.append(real["aec_alpha"] - shift_null(x[i], x[j]) if real else np.nan)
                ex.append(np.nanmean(e))
            ex = np.array(ex)
            res["shift_excess_mean"] = float(np.nanmean(ex))
            res["shift_excess_ci"] = boot_ci(ex, rng)
            res["shift_p_wilcoxon"] = wil(ex)
            res["shift_excess_per_triad"] = ex.tolist()
            # O-info triads
            cache = {}

            def dO(i, j, k):
                if (i, j, k) not in cache:
                    xs = [G[i][0], G[j][1], G[k][2]]
                    cache[(i, j, k)] = np.nan if any(v is None for v in xs) else delta_O(xs)
                return cache[(i, j, k)]
            real = np.nanmean([dO(g, g, g) for g in range(n)])
            null = []
            for p2, p3 in triad_perms(n, rng, 2000):
                null.append(np.nanmean([dO(g, p2[g], p3[g]) for g in range(n)]))
            null = np.array(null)
            R["HP4_D2_rest_oinfo"] = {"real": float(real), "pseudo": float(null.mean()), "diff": float(real - null.mean()),
                                      "p": float((1 + np.sum(null <= real)) / (1 + len(null))), "n": n, "nperm": len(null)}
        R[key] = res
        print("D2", task, "done", flush=True)
        json.dump(R, open(out / "resultados.json", "w"), indent=1, default=float)

    if not a.skip_task:
        return task_control(a, dy, R, rng, out, log)
    (out / "log.txt").write_text("\n".join(log))
    json.dump(R, open(out / "resultados.json", "w"), indent=1, default=float)


def task_control(a, dy, R, rng, out, log):
    if True:  # D1 task (positive control)
        P1, P2 = [], []
        for pr, s1, s2 in dy:
            r1, b1 = d1_task(a.d1, s1)
            r2, b2 = d1_task(a.d1, s2)
            log.append(f"D1 task {pr}: bad {b1}/{b2}")
            P1.append(r1)
            P2.append(r2)
        for cond in ["simultaneous", "alternating", "free"]:
            Mc, _ = matrix(P1, P2, cond)
            np.savez(out / f"D1_task_{cond}_matrices.npz", **Mc)
            key = "HP0_D1_simultaneous" if cond == "simultaneous" else f"expl_D1_{cond}"
            R[key] = analyse_pairs(Mc, rng, f"D1 task {cond}")
        print("D1 task done", flush=True)
    with open(out / "log.txt", "a") as f:
        f.write("\n" + "\n".join(log))
    json.dump(R, open(out / "resultados.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
