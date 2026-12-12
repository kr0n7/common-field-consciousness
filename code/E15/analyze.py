"""E15: invariance of the NDE feature profile across era, language and culture.
Preregistration: preregistro/E15-nde-phenomenology-invariance.md. Usage: python analyze.py nde_experiences.csv outdir"""
import sys, json, warnings
import numpy as np, pandas as pd
import statsmodels.api as sm
from scipy import stats
warnings.filterwarnings("ignore")
SEED = 15
FLAGS = ["ai_obe", "ai_unity", "ai_hellish", "ai_clinical", "ai_esp", "ai_past_lives", "ai_world_future", "ai_aliens"]
OUTS = FLAGS + ["validated", "greyson_score"]
WEST = {"united states", "usa", "canada", "united kingdom", "england", "britain", "scotland", "wales", "ireland",
        "australia", "new zealand", "france", "belgium", "germany", "sweden", "switzerland", "poland", "norway",
        "spain", "denmark", "italy", "cyprus", "netherlands", "austria", "portugal", "finland", "greece",
        "luxembourg", "iceland", "czech republic", "hungary", "romania", "bulgaria", "croatia", "slovenia",
        "slovakia", "estonia", "latvia", "lithuania", "malta", "liechtenstein"}
# Normalisation of free-text country values (US states/cities -> USA, cities -> country, junk -> missing)
ALIAS = {"ohio": "united states", "iowa": "united states", "oregon": "united states", "bridgeport": "united states",
         "american samoa": "united states", "geneva": "switzerland", "u": None, "unknown": None, "hospital": None}
LANG = {"fr": "french", "français": "french", "es": "spanish", "español": "spanish", "sv": "swedish", "nl": "dutch",
        "nederlands": "dutch", "ar": "arabic", "id": "indonesian"}


def prep(path):
    d = pd.read_csv(path)
    n0 = len(d)
    d["exp_year"] = pd.to_datetime(d.exp_date, errors="coerce").dt.year
    d["post_year"] = pd.to_datetime(d.post_date, errors="coerce").dt.year
    excl = {"no_exp_year": int(d.exp_year.isna().sum())}
    d = d[d.exp_year.notna()]
    bad = (d.exp_year < 1900) | (d.post_year.notna() & (d.exp_year > d.post_year))
    excl["impossible_dates"] = int(bad.sum())
    d = d[~bad].copy()
    # recall delay: missing post year -> median delay of the era group is not used; set to median overall
    delay = (d.post_year - d.exp_year)
    excl["missing_post_year_imputed_median_delay"] = int(delay.isna().sum())
    d["log_delay"] = np.log1p(delay.fillna(delay.median()).clip(lower=0))
    d["male"] = (d.gender == "M").astype(float)
    d["pre1976"] = (d.exp_year < 1976).astype(int)
    d["pre1980"] = (d.exp_year < 1980).astype(int)
    lang = d.language.str.lower().str.strip().map(lambda x: LANG.get(x, x))
    d["non_english"] = (lang != "english").astype(int)
    c = d.country.fillna("").str.lower().str.strip().map(lambda x: ALIAS.get(x, x) if x else None)
    d["non_western"] = c.map(lambda x: np.nan if x is None else int(x not in WEST))
    d["validated"] = (d.greyson_score >= 7).astype(float).where(d.greyson_score.notna())
    for f in FLAGS:
        d[f] = d[f].astype(float)
    return d, n0, excl


def effect(df, grp, out):
    """Average marginal effect of grp on out with covariates male, log_delay."""
    X = sm.add_constant(df[[grp, "male", "log_delay"]].astype(float))
    y = df[out].astype(float)
    if out == "greyson_score":
        m = sm.OLS(y, X).fit(cov_type="HC3")
        return float(m.params[grp]), float(m.pvalues[grp]), "ols"
    try:
        m = sm.Logit(y, X).fit(disp=0, maxiter=200)
        if not m.mle_retvals.get("converged", True) or np.any(np.abs(m.params) > 15):
            raise ValueError("separation")
        X1, X0 = X.copy(), X.copy(); X1[grp] = 1; X0[grp] = 0
        return float((m.predict(X1) - m.predict(X0)).mean()), float(m.pvalues[grp]), "logit"
    except Exception:
        a, b = y[df[grp] == 1], y[df[grp] == 0]
        tab = [[a.sum(), len(a) - a.sum()], [b.sum(), len(b) - b.sum()]]
        return float(a.mean() - b.mean()), float(stats.fisher_exact(tab)[1]), "unadjusted+fisher"


def holm(p):
    p = np.asarray(p); o = np.argsort(p); m = len(p); adj = np.empty(m); run = 0
    for r, i in enumerate(o):
        run = max(run, (m - r) * p[i]); adj[i] = min(1, run)
    return adj


def omnibus(df, grp, rng, nperm=10000):
    sub = df[FLAGS + [grp]].dropna()
    Y = sub[FLAGS].values; g = sub[grp].values.astype(bool)
    def stat(g):
        a, b = Y[g], Y[~g]
        p = Y.mean(0); se = np.sqrt(p * (1 - p) * (1 / len(a) + 1 / len(b))) + 1e-12
        return float((((a.mean(0) - b.mean(0)) / se) ** 2).sum())
    s0 = stat(g); null = np.array([stat(rng.permutation(g)) for _ in range(nperm)])
    return s0, float((1 + (null >= s0).sum()) / (nperm + 1))


def contrast(d, grp, rng, nboot=5000):
    rows = []
    for out in OUTS:
        df = d[[grp, "male", "log_delay", out]].dropna()
        n1, n0 = int((df[grp] == 1).sum()), int((df[grp] == 0).sum())
        est, p, how = effect(df, grp, out)
        boots = []
        idx1, idx0 = np.where(df[grp] == 1)[0], np.where(df[grp] == 0)[0]
        for _ in range(nboot):
            s = np.concatenate([rng.choice(idx1, len(idx1)), rng.choice(idx0, len(idx0))])
            boots.append(effect(df.iloc[s], grp, out)[0])
        boots = np.array(boots)
        margin = 2.0 if out == "greyson_score" else 0.10
        ci90 = np.percentile(boots, [5, 95]); ci95 = np.percentile(boots, [2.5, 97.5])
        rows.append(dict(outcome=out, n_group=n1, n_ref=n0, mean_group=float(df[out][df[grp] == 1].mean()),
                         mean_ref=float(df[out][df[grp] == 0].mean()), effect=est, p=p, method=how,
                         ci95_lo=ci95[0], ci95_hi=ci95[1], ci90_lo=ci90[0], ci90_hi=ci90[1],
                         equivalent=bool(ci90[0] > -margin and ci90[1] < margin)))
    t = pd.DataFrame(rows); t["p_holm"] = holm(t.p)
    s0, pom = omnibus(d, grp, rng)
    if (t.p_holm < 0.05).any() or pom < 0.05:
        reading = "variation"
    elif t.equivalent.all():
        reading = "invariance"
    else:
        reading = "inconclusive"
    return t, dict(omnibus_stat=s0, omnibus_p=pom, reading=reading)


def main(path, out):
    import os; os.makedirs(out, exist_ok=True)
    rng = np.random.default_rng(SEED)
    d, n0, excl = prep(path)
    res = {"n_raw": n0, "n_used": len(d), "exclusions": excl,
           "group_sizes": {k: int(d[k].sum()) for k in ["pre1976", "pre1980", "non_english"]} |
                          {"non_western": int(d.non_western.sum()), "country_known": int(d.non_western.notna().sum())}}
    for name, grp, sub in [("T1_era", "pre1976", d), ("T2_language", "non_english", d),
                           ("T3_culture", "non_western", d[d.non_western.notna()]),
                           ("S1_era_validated", "pre1976", d[d.greyson_score >= 7]), ("S2_era_1980", "pre1980", d)]:
        t, o = contrast(sub, grp, rng)
        t.to_csv(f"{out}/{name}.csv", index=False)
        res[name] = o | {"holm_significant": t.outcome[t.p_holm < 0.05].tolist(),
                         "n_equivalent": int(t.equivalent.sum())}
        print(name, o, t[["outcome", "n_group", "effect", "ci95_lo", "ci95_hi", "p_holm", "equivalent"]].round(3).to_string(), sep="\n")
    post = d[d.pre1976 == 0]
    s3 = {}
    for f in OUTS:
        df = post[["log_delay", f]].dropna()
        r, p = stats.spearmanr(df.log_delay, df[f]); s3[f] = dict(rho=float(r), p=float(p))
    res["S3_delay_within_post"] = s3
    for era in [1, 0]:
        sub = d[d.pre1976 == era][FLAGS]
        sub.corr().round(3).to_csv(f"{out}/S4_phi_{'pre' if era else 'post'}1976.csv")
    rd = [res[k]["reading"] for k in ["T1_era", "T2_language", "T3_culture"]]
    res["H17"] = ("supported" if rd[0] == "invariance" and "invariance" in rd[1:] and "variation" not in rd
                  else "weakened" if "variation" in rd else "not decided (inconclusive)")
    json.dump(res, open(f"{out}/results.json", "w"), indent=2, default=float)
    print(json.dumps({k: res[k] for k in ["n_used", "group_sizes", "H17"]}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
