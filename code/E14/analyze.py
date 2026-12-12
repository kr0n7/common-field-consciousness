"""E14 confirmatory and secondary analysis. Usage: python analyze.py <features.csv> <scales_results.csv> <out_dir>"""
import json, os, re, sys
import numpy as np
import pandas as pd
from scipy import stats
from scipy.integrate import quad

X_COLS = ["5D-Unity", "5D-Disembodiment", "NDE-Trasc", "Post-Mystical"]
B = 10000


def num(v):
    if isinstance(v, str):
        v = v.replace(",", ".").strip()
    try:
        return float(v)
    except Exception:
        return np.nan


def bf10_r(r, n):
    """Jeffreys' approximate BF10 for a correlation, uniform prior on rho (Wagenmakers et al.; Ly et al. 2016)."""
    lik = lambda rho: (1 - rho ** 2) ** ((n - 1) / 2) * (1 - rho * r) ** (1.5 - n)
    return quad(lambda rho: 0.5 * lik(rho), -1, 1)[0] / lik(0.0)


def corr(x, y, method="spearman", seed=14):
    m = np.isfinite(x) & np.isfinite(y)
    x, y = np.asarray(x)[m], np.asarray(y)[m]
    n = len(x)
    f = stats.spearmanr if method == "spearman" else stats.pearsonr
    r, p = f(x, y)[:2]
    rng = np.random.default_rng(seed)
    bs = []
    for _ in range(B):
        i = rng.integers(0, n, n)
        if np.ptp(x[i]) > 0 and np.ptp(y[i]) > 0:
            bs.append(f(x[i], y[i])[0])
    rr = stats.pearsonr(stats.rankdata(x), stats.rankdata(y))[0] if method == "spearman" else r
    return dict(n=int(n), r=float(r), p=float(p), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], bf10=float(bf10_r(rr, n)))


def holm(ps):
    o = np.argsort(ps)
    adj = np.empty(len(ps))
    run = 0
    for k, i in enumerate(o):
        run = max(run, (len(ps) - k) * ps[i])
        adj[i] = min(1, run)
    return adj


def main(feat_csv, scales_csv, out):
    os.makedirs(out, exist_ok=True)
    F = pd.read_csv(feat_csv)
    excl = F[F["excluded"].fillna("") != ""][["sid", "excluded"]]
    F = F[F["excluded"].fillna("") == ""].copy()
    S = pd.read_csv(scales_csv, dtype=str)
    S = S.rename(columns={S.columns[0]: "id"})
    S["sid"] = S["id"].map(lambda s: int(re.match(r"[sS](\d+)", s).group(1)))
    for c in S.columns:
        if c not in ("id", "sid"):
            S[c] = S[c].map(num)
    D = F.merge(S, on="sid", how="inner")
    z = pd.DataFrame({c: (D[c] - D[c].mean()) / D[c].std(ddof=1) for c in X_COLS})
    ok = z.notna().sum(axis=1) >= 3
    D["X"] = z.mean(axis=1).where(ok)
    D["I"] = D["5D-Total"]
    for k in ("A", "A_noalpha", "C", "C_spec"):
        D[f"d{k}"] = D[f"{k}_DMT"] - D[f"{k}_EC"]
    for k in ("A", "C"):
        D[f"d{k}_norej"] = D[f"{k}_DMT_norej"] - D[f"{k}_EC_norej"]
        D[f"d{k}_half1"] = D[f"{k}_DMT_half1"] - D[f"{k}_EC"]
        D[f"d{k}_EO"] = D[f"{k}_DMT"] - D[f"{k}_EO"]
    R = dict(n_included=int(D["X"].notna().sum()), excluded=excl.to_dict("records"))
    t1 = corr(D["X"], D["dC"]); t2 = corr(D["X"], D["dA"])
    adj = holm(np.array([t1["p"], t2["p"]]))
    t1["p_holm"], t2["p_holm"] = float(adj[0]), float(adj[1])
    R["T1_X_dC"], R["T2_X_dA"] = t1, t2
    sig = lambda t, sgn: t["p_holm"] < 0.05 and np.sign(t["r"]) == sgn
    if sig(t1, 1):
        verdict = "T1 rho > 0 significant: against the filter/impairment auxiliary; for entropic physicalism"
    elif sig(t1, -1) and sig(t2, -1):
        verdict = "T1 and T2 rho < 0 significant: for the filter auxiliary; against entropic physicalism"
    elif sig(t2, -1):
        verdict = "T2 rho < 0 significant, T1 not: consistent with filter on activity, not discriminating"
    elif sig(t2, 1):
        verdict = "T2 rho > 0 significant: against the filter auxiliary on activity"
    else:
        verdict = "Neither significant: inconclusive at this n"
    R["verdict"] = verdict
    G = {}
    for k in ("dA", "dA_noalpha", "dC", "dC_spec"):
        v = D[k].dropna()
        G[k] = dict(n=int(len(v)), median=float(v.median()), n_positive=int((v > 0).sum()), wilcoxon_p=float(stats.wilcoxon(v).pvalue))
    R["G_group"] = G
    sec = {}
    sec["S1_X_dCspec"] = corr(D["X"], D["dC_spec"])
    sec["S2_I_dC"] = corr(D["I"], D["dC"]); sec["S2_I_dA"] = corr(D["I"], D["dA"])
    comp = {}
    for c in X_COLS:
        comp[f"{c}_dC"] = corr(D[c], D["dC"]); comp[f"{c}_dA"] = corr(D[c], D["dA"])
    a = holm(np.array([v["p"] for v in comp.values()]))
    for (k, v), pa in zip(comp.items(), a):
        v["p_holm"] = float(pa)
    sec["S3_components"] = comp
    sec["S4_half1_dC"] = corr(D["X"], D["dC_half1"]); sec["S4_half1_dA"] = corr(D["X"], D["dA_half1"])
    sec["R1_pearson_dC"] = corr(D["X"], D["dC"], "pearson"); sec["R1_pearson_dA"] = corr(D["X"], D["dA"], "pearson")
    sec["R2_norej_dC"] = corr(D["X"], D["dC_norej"]); sec["R2_norej_dA"] = corr(D["X"], D["dA_norej"])
    sec["R3_EO_dC"] = corr(D["X"], D["dC_EO"]); sec["R3_EO_dA"] = corr(D["X"], D["dA_EO"])
    sec["R4_noalpha_dA"] = corr(D["X"], D["dA_noalpha"])
    R["secondary"] = sec
    ex = {}
    if "MBS2-Idealismo" in D and "MBS1-Idealismo" in D:
        d = D["MBS2-Idealismo"] - D["MBS1-Idealismo"]
        v = d.dropna()
        ex["idealism_belief_change"] = dict(n=int(len(v)), median=float(v.median()), n_up=int((v > 0).sum()), n_down=int((v < 0).sum()), wilcoxon_p=float(stats.wilcoxon(v[v != 0]).pvalue) if (v != 0).sum() > 5 else None)
        ex["belief_change_vs_X"] = corr(D["X"], d)
    R["exploratory"] = ex
    json.dump(R, open(os.path.join(out, "summary.json"), "w"), indent=2)
    D[["sid", "n_ch", "n_ep_DMT", "n_ep_EC", "X", "I", "dA", "dA_noalpha", "dC", "dC_spec"]].to_csv(os.path.join(out, "per_participant.csv"), index=False)
    print(json.dumps({k: R[k] for k in ("n_included", "T1_X_dC", "T2_X_dA", "verdict", "G_group")}, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:4])
