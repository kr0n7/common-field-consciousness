"""E14 amendment 1: meditation depth probes (OpenNeuro ds001787) vs pre-probe EEG activity and complexity.
Usage: python meditation.py features <bids_dir> <out_csv> <behavioural_text_dir>
       python meditation.py analyze <features_csv> <out_dir>
See preregistro/E14-amendment1-meditation.md."""
import glob, json, os, sys, warnings
from multiprocessing import Pool
import numpy as np
import pandas as pd
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SF = 256
EP = 2 * SF
RESP = {1: 0, 2: 1, 4: 2, 8: 3}


def parse_probes(ev):
    ev = ev.sort_values("sample").reset_index(drop=True)
    vals, samp = ev["value"].astype(int).tolist(), ev["sample"].astype(int).tolist()
    probes, dropped = [], 0
    starts = [i for i, v in enumerate(vals) if v == 128]
    for k, i in enumerate(starts):
        end = starts[k + 1] if k + 1 < len(starts) else len(vals)
        seg = vals[i + 1:end]
        ans, bad = [], False
        for v in seg:
            if v == 16 and len(ans) < 3:
                bad = True
            if v in RESP and len(ans) < 3:
                ans.append(RESP[v])
        if bad or len(ans) < 3:
            dropped += 1
            continue
        probes.append(dict(onset=samp[i], D=ans[0], MW=ans[1], T=ans[2]))
    return probes, dropped


def parse_text(path):
    """Probes from the presentation text file: question time t and answers by status 1/2/3."""
    import re
    probes, cur, dropped = [], None, 0
    for line in open(path, errors="ignore"):
        m = re.match(r"MW question asked at time\s+([\d.]+)", line)
        if m:
            if cur is not None:
                if all(k in cur for k in ("D", "MW", "T")):
                    probes.append(cur)
                else:
                    dropped += 1
            cur = dict(t=float(m.group(1)))
            continue
        m = re.match(r"Key (\d) \(code \d+\) pressed at time\s+([\d.]+) seconds, status (\d)", line)
        if m and cur is not None:
            key, st = int(m.group(1)), int(m.group(3))
            name = {1: "D", 2: "MW", 3: "T"}.get(st)
            if name and key <= 3 and name not in cur:
                cur[name] = key
    if cur is not None:
        if all(k in cur for k in ("D", "MW", "T")):
            probes.append(cur)
        else:
            dropped += 1
    return probes, dropped


def align(probes, ev, sf=SF):
    """Place text-file questions on the EEG time line using 128 events (deviation 1)."""
    on = ev.loc[ev["value"].astype(int) == 128, "sample"].astype(float).values / sf
    if len(on) == 0:
        return None, 0
    cands = np.round(np.array([o - p["t"] for o in on for p in probes]) * 2) / 2
    best, nbest = None, -1
    for c in np.unique(cands):
        n = sum(np.min(np.abs(on - (p["t"] + c))) <= 1.0 for p in probes)
        if n > nbest:
            best, nbest = c, n
    out = []
    for p in probes:
        tt = p["t"] + best
        d = np.abs(on - tt)
        tt = on[np.argmin(d)] if d.min() <= 1.0 else tt
        out.append(dict(onset=int(round(tt * sf)), D=p["D"], MW=p["MW"], T=p["T"]))
    return out, nbest


def text_file(beh_dir, sub, ses):
    n = int(sub.split("-")[1]); k = int(ses.split("-")[1])
    names = [f"sub{n:02d}_info.txt", f"sub{n:02d}__info.txt"] if k == 1 else [f"sub{n:02d}_{k}_info.txt"]
    for nm in names:
        p = os.path.join(beh_dir, nm)
        if os.path.exists(p):
            return p
    return None


def session(args):
    import mne
    from scipy.signal import welch
    from lz import lz_norm, phase_randomise
    mne.set_log_level("ERROR")
    bdf, evf, seed, beh_dir = args
    sub = os.path.basename(bdf).split("_")[0]
    ses = os.path.basename(bdf).split("_")[1]
    base = dict(sub=sub, ses=ses)
    tf = text_file(beh_dir, sub, ses)
    if tf is None:
        return [dict(base, note="no text file")]
    tp, dropped = parse_text(tf)
    probes, nmatch = align(tp, pd.read_csv(evf, sep="\t"))
    base["n_matched_128"] = nmatch
    if not probes or nmatch < 3:
        return [dict(base, note=f"alignment failed ({nmatch} matches); text probes {len(tp)}")]
    raw = mne.io.read_raw_bdf(bdf, preload=True)
    eeg = [c for c in raw.ch_names[:64]]
    raw.pick(eeg)
    raw.set_eeg_reference("average", projection=False)
    raw.filter(1.0, 45.0, fir_design="firwin")
    sd = raw.get_data().std(axis=1)
    med = np.median(sd)
    bad = [eeg[i] for i in np.where((sd < 1e-7) | (sd > 5 * med))[0]]
    if len(eeg) - len(bad) < 48:
        return [dict(base, note=f"only {len(eeg)-len(bad)} channels")]
    raw.drop_channels(bad)
    raw.set_eeg_reference("average", projection=False)
    x = raw.get_data()
    eps, owner = [], []
    for j, p in enumerate(probes):
        stop = p["onset"] - SF
        for e in range(9):
            a = stop - (9 - e) * EP
            if a >= 0 and a + EP <= x.shape[1]:
                eps.append(x[:, a:a + EP]); owner.append(j)
    eps, owner = np.array(eps), np.array(owner)
    p2p = (eps.max(axis=2) - eps.min(axis=2)).max(axis=1)
    m, mad = np.median(p2p), np.median(np.abs(p2p - np.median(p2p)))
    clean = p2p <= m + 5 * mad
    rng = np.random.default_rng(seed)
    f, pw = welch(eps, fs=SF, nperseg=EP, window="hann", axis=2)
    bb = (f >= 1) & (f <= 45)
    na = bb & ~((f > 7) & (f < 13))
    rows = []
    for j, p in enumerate(probes):
        sel = (owner == j) & clean
        r = dict(base, **p, n_ep=int(sel.sum()), n_ch=x.shape[0], bad_ch=";".join(bad), dropped_probes=dropped)
        if sel.sum() < 5:
            r["note"] = "fewer than 5 clean epochs"
            rows.append(r); continue
        e = eps[sel]
        r["A"] = float(np.log10(pw[sel][:, :, bb].sum(axis=2).mean()))
        r["A_noalpha"] = float(np.log10(pw[sel][:, :, na].sum(axis=2).mean()))
        C, Cs = [], []
        for i in range(e.shape[0]):
            for c in range(e.shape[1]):
                v = lz_norm(e[i, c], rng)
                C.append(v)
                Cs.append(v / np.mean([lz_norm(phase_randomise(e[i, c], rng), rng) for _ in range(5)]))
        r["C"], r["C_spec"] = float(np.mean(C)), float(np.mean(Cs))
        rows.append(r)
    return rows


def features(bids, out, beh_dir):
    bdfs = sorted(glob.glob(os.path.join(bids, "sub-*", "ses-*", "eeg", "*_eeg.bdf")))
    args = [(b, b.replace("_eeg.bdf", "_events.tsv"), 141 + k, beh_dir) for k, b in enumerate(bdfs)]
    with Pool(4) as pool:
        res = pool.map(session, args)
    pd.DataFrame([r for rr in res for r in rr]).to_csv(out, index=False)
    print("wrote", out)


def mixed(df, y, x, covs, slope=True):
    import statsmodels.formula.api as smf
    form = f"{y} ~ {x}" + "".join(f" + {c}" for c in covs)
    try:
        if not slope:
            raise ValueError
        m = smf.mixedlm(form, df, groups=df["sub"], re_formula=f"~{x}").fit(reml=True)
        if not m.converged:
            raise ValueError
        kind = "random intercept + slope"
    except Exception:
        m = smf.mixedlm(form, df, groups=df["sub"]).fit(reml=True)
        kind = "random intercept"
    ci = m.conf_int().loc[x].tolist()
    return dict(beta=float(m.params[x]), se=float(m.bse[x]), p=float(m.pvalues[x]), ci=[float(ci[0]), float(ci[1])], model=kind, n_probes=int(len(df)), n_sub=int(df["sub"].nunique()))


def analyze(feat, out):
    from scipy import stats
    os.makedirs(out, exist_ok=True)
    F = pd.read_csv(feat)
    notes = F[F["note"].notna()] if "note" in F else F.iloc[0:0]
    F = F[F["A"].notna()].copy()
    nps = F.groupby(["sub", "ses"])["A"].transform("size")
    F = F[nps >= 2].copy()  # within-session z needs at least 2 probes
    cnt = F.groupby("sub").size()
    excl = cnt[cnt < 10].index.tolist()
    F = F[~F["sub"].isin(excl)].copy()
    for k in ("A", "A_noalpha", "C", "C_spec"):
        F[k + "_z"] = F.groupby(["sub", "ses"])[k].transform(lambda v: (v - v.mean()) / v.std(ddof=1))
    grp = pd.read_csv(os.path.join(os.path.dirname(feat), "participants.tsv"), sep="\t") if os.path.exists(os.path.join(os.path.dirname(feat), "participants.tsv")) else None
    R = dict(n_probes=int(len(F)), n_sub=int(F["sub"].nunique()), excluded_subjects=excl,
             dropped_probes=int(F.groupby(["sub", "ses"])["dropped_probes"].first().sum()),
             depth_distribution={int(k): int(v) for k, v in F["D"].value_counts().sort_index().items()})
    m1 = mixed(F, "A_z", "D", ["T"]); m2 = mixed(F, "C_z", "D", ["T"])
    ps = [m1["p"], m2["p"]]; o = np.argsort(ps); adj = [0, 0]
    adj[o[0]] = min(1, 2 * ps[o[0]]); adj[o[1]] = min(1, max(adj[o[0]], ps[o[1]]))
    m1["p_holm"], m2["p_holm"] = adj
    R["M1_activity"], R["M2_complexity"] = m1, m2
    s1 = lambda t, sg: t["p_holm"] < 0.05 and np.sign(t["beta"]) == sg
    if s1(m1, 1):
        v = "M1 beta_D > 0 significant: against the filter auxiliary's direction on activity"
    elif s1(m2, 1):
        v = "M2 beta_D > 0 significant: against the impairment reading (deeper = more complex)"
    elif s1(m1, -1):
        v = "M1 beta_D < 0 significant, M2 not > 0: consistent with the filter auxiliary in meditation; not discriminating"
    else:
        v = "Neither significant: inconclusive"
    if s1(m1, 1) and s1(m2, 1):
        v = "M1 and M2 beta_D > 0 significant: against the filter auxiliary on activity and complexity"
    R["verdict"] = v
    sec = {}
    sec["S1_Cspec"] = mixed(F, "C_spec_z", "D", ["T"])
    sec["S2_A_noT"] = mixed(F, "A_z", "D", []); sec["S2_C_noT"] = mixed(F, "C_z", "D", [])
    sec["S3_MW_A"] = mixed(F, "A_z", "MW", ["T"]); sec["S3_MW_C"] = mixed(F, "C_z", "MW", ["T"])
    sec["S5_A_noalpha"] = mixed(F, "A_noalpha_z", "D", ["T"])
    pz = {}
    for k in ("A", "C"):
        zs = []
        for s, g in F.groupby("sub"):
            if g["D"].nunique() > 1:
                zs.append(np.arctanh(np.clip(stats.spearmanr(g["D"], g[k + "_z"])[0], -0.999, 0.999)))
        t = stats.ttest_1samp(zs, 0)
        pz[k] = dict(n=len(zs), mean_rho=float(np.tanh(np.mean(zs))), t=float(t.statistic), p=float(t.pvalue))
    sec["S4_per_subject"] = pz
    if grp is not None:
        F = F.merge(grp[["participant_id", "group"]], left_on="sub", right_on="participant_id", how="left")
        F["expert"] = (F["group"] == "expert").astype(int)
        import statsmodels.formula.api as smf
        for k in ("A_z", "C_z"):
            m = smf.mixedlm(f"{k} ~ D * expert + T", F, groups=F["sub"]).fit(reml=True)
            sec[f"S6_{k}_DxExpert"] = dict(beta=float(m.params["D:expert"]), p=float(m.pvalues["D:expert"]))
    R["secondary"] = sec
    json.dump(R, open(os.path.join(out, "summary.json"), "w"), indent=2)
    F.drop(columns=[c for c in F.columns if c in ("participant_id",)]).to_csv(os.path.join(out, "per_probe.csv"), index=False)
    print(json.dumps({k: R[k] for k in ("n_probes", "n_sub", "excluded_subjects", "dropped_probes", "M1_activity", "M2_complexity", "verdict")}, indent=1))


if __name__ == "__main__":
    {"features": features, "analyze": analyze}[sys.argv[1]](*sys.argv[2:])
