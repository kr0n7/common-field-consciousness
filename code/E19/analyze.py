"""E19 analysis (preregistro/E19-erowid-phenomenology-mechanism.md). Usage: python analyze.py outdir"""
import os, sys, json
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spec
F = list(spec.FEATURES)
NPERM = 10000


def load(out, which):
    rows = [json.loads(l) for l in open(f"{out}/codes_{which}.jsonl")]
    d = pd.DataFrame([dict(exp_id=r["exp_id"], cls=r["cls"], ok=r["ok"], **r["codes"]) for r in rows])
    return d


def kappa(a, b):
    a, b = np.asarray(a), np.asarray(b)
    po = (a == b).mean(); pe = a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean())
    return float((po - pe) / (1 - pe)) if pe < 1 else float("nan")


def holm(p):
    p = np.asarray(p, float); o = np.argsort(p); m = len(p); adj = np.empty(m); run = 0
    for r, i in enumerate(o):
        run = max(run, (m - r) * p[i]); adj[i] = min(1, run)
    return adj


def chi2_stat(Y, g, classes):
    tot = 0.0
    for j in range(Y.shape[1]):
        tab = np.array([[Y[g == c, j].sum(), (g == c).sum() - Y[g == c, j].sum()] for c in classes])
        exp = tab.sum(1, keepdims=True) * tab.sum(0, keepdims=True) / tab.sum()
        with np.errstate(divide="ignore", invalid="ignore"):
            tot += np.nansum(np.where(exp > 0, (tab - exp) ** 2 / exp, 0))
    return tot


def main(out):
    rng = np.random.default_rng(spec.SEED)
    p = load(out, "primary"); res = {"n_coded": len(p), "n_parse_fail": int((~p.ok).sum())}
    p = p[p.ok]
    # validity: kappa with the second coder
    kap = {}
    if os.path.exists(f"{out}/codes_second.jsonl"):
        s = load(out, "second"); s = s[s.ok]
        m = p.merge(s, on="exp_id", suffixes=("", "_2"))
        kap = {f: kappa(m[f], m[f + "_2"]) for f in F}
        res["second_n"] = len(m)
    res["kappa"] = kap
    valid = [f for f in F if kap.get(f, 0) >= 0.4]
    res["valid_features"] = valid
    # rates by class
    rates = p.groupby("cls")[F].mean().T
    rates["n_hallucinogen_pooled"] = p[p.cls.isin(spec.HALLUCINOGEN_CLASSES)][F].mean()
    rates.to_csv(f"{out}/rates_by_class.csv")
    res["n_by_class"] = p.cls.value_counts().to_dict()
    # T0: mystical core composite, hallucinogens > controls (one-sided permutation)
    core = [f for f in spec.MYSTICAL_CORE if f in valid]
    res["T0_core_features_used"] = core
    if core:
        h = p[p.cls.isin(spec.HALLUCINOGEN_CLASSES + ["control"])].copy()
        h["core"] = h[core].mean(1); g = (h.cls != "control").values; x = h.core.values
        obs = x[g].mean() - x[~g].mean()
        null = np.array([(lambda gg: x[gg].mean() - x[~gg].mean())(rng.permutation(g)) for _ in range(NPERM)])
        res["T0"] = dict(diff=float(obs), p=float((1 + (null >= obs).sum()) / (NPERM + 1)),
                         hallucinogen=float(x[g].mean()), control=float(x[~g].mean()))
    # T1: class specificity among the four hallucinogen classes, valid features only
    hh = p[p.cls.isin(spec.HALLUCINOGEN_CLASSES)]
    Y = hh[valid].values; g = hh.cls.values
    classes = spec.HALLUCINOGEN_CLASSES
    if valid:
        obs = chi2_stat(Y, g, classes)
        null = np.array([chi2_stat(Y, rng.permutation(g), classes) for _ in range(NPERM)])
        res["T1_omnibus"] = dict(stat=float(obs), p=float((1 + (null >= obs).sum()) / (NPERM + 1)))
        per = []
        for f in valid:
            tab = np.array([[hh[hh.cls == c][f].sum(), (hh.cls == c).sum() - hh[hh.cls == c][f].sum()] for c in classes])
            pv = stats.chi2_contingency(tab)[1] if (tab.sum(0) > 0).all() else 1.0
            r = hh.groupby("cls")[f].mean().reindex(classes)
            # largest pairwise difference with bootstrap 90 % CI
            hi, lo = r.idxmax(), r.idxmin()
            a, b = hh[hh.cls == hi][f].values, hh[hh.cls == lo][f].values
            bs = [rng.choice(a, len(a)).mean() - rng.choice(b, len(b)).mean() for _ in range(5000)]
            ci90 = np.percentile(bs, [5, 95])
            per.append(dict(feature=f, p=pv, max_class=hi, min_class=lo, max_rate=float(r.max()), min_rate=float(r.min()),
                            max_diff=float(r.max() - r.min()), ci90_lo=float(ci90[0]), ci90_hi=float(ci90[1])))
        per = pd.DataFrame(per); per["p_holm"] = holm(per.p)
        per["equivalent_15pp"] = per.ci90_hi < 0.15
        per.to_csv(f"{out}/T1_per_feature.csv", index=False)
        spec_hit = per[(per.p_holm < 0.05) & (per.max_diff >= 0.15)].feature.tolist()
        res["T1_specific_features"] = spec_hit
        if res["T1_omnibus"]["p"] < 0.05 and spec_hit:
            reading = "mechanism-specific"
        elif per.equivalent_15pp.all() and res["T1_omnibus"]["p"] >= 0.05:
            reading = "mechanism-invariant"
        else:
            reading = "inconclusive"
        res["T1_reading"] = reading
    # T0 gate
    if "T0" in res and res["T0"]["p"] >= 0.05:
        res["T1_reading"] = "not interpretable (T0 failed)"
    # exploratory: NDE-like composite by class
    p["nde_like"] = p[[f for f in spec.NDE_LIKE]].mean(1)
    res["exploratory_nde_like_by_class"] = p.groupby("cls").nde_like.mean().to_dict()
    json.dump(res, open(f"{out}/results.json", "w"), indent=2, default=float)
    print(json.dumps(res, indent=1, default=float)); print(rates.round(3).to_string())


if __name__ == "__main__":
    main(sys.argv[1])
