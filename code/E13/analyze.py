"""E13: confirmatory reanalysis of public Physarum habituation data (H14).

Implements preregistro/E13-physarum-habituation-reanalysis.md exactly.
Usage: python analyze.py <data_dir> <out_dir>
Data: Zenodo 4943324 (Data_Ms_REV.sav) and 4990580 (Habituation.txt, Transfer.txt).
"""
import io
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadstat
import statsmodels.formula.api as smf
from scipy import stats

SEED = 13
TOST = 0.2


def read_txt(p):
    t = open(p, encoding="latin1").read().replace("\r\n", "\n").replace("\r", "\n")
    df = pd.read_csv(io.StringIO(t), sep="\t")
    df.columns = [c.strip() for c in df.columns]
    return df


def crossing(df, log):
    d = df.dropna(subset=["ContactPont", "ContactFood"])
    share = float((d.ContactFood >= d.ContactPont).mean())
    if share >= 0.99:
        x = df.ContactFood - df.ContactPont
        rule = "ContactFood - ContactPont"
    else:
        x = df.ContactFood
        rule = "ContactFood"
    log["crossing_rule"] = {"share_food_ge_bridge": share, "rule": rule}
    return x


def one_sided(coef, se, direction):
    z = coef / se
    return float(stats.norm.sf(z) if direction > 0 else stats.norm.cdf(z))


def welch_one_sided(a, b):
    """H: mean(a) > mean(b)."""
    t, p2 = stats.ttest_ind(a, b, equal_var=False)
    return float(t), float(p2 / 2 if t > 0 else 1 - p2 / 2)


def tost(a, b, bound=TOST):
    d = a.mean() - b.mean()
    se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    df = len(a) + len(b) - 2
    p_lo = stats.t.sf((d + bound) / se, df)
    p_hi = stats.t.cdf((d - bound) / se, df)
    return {"diff": float(d), "p_tost": float(max(p_lo, p_hi)), "equivalent": bool(max(p_lo, p_hi) < 0.05)}


def d1(path, R):
    df, _ = pyreadstat.read_sav(str(path))
    n0 = len(df)
    df = df[(df.Crossing_time > 0)].copy()
    R["D1_rows"] = {"total": n0, "used": len(df)}
    df["Y"] = np.log(df.Crossing_time)
    df["Yc"] = np.log(df.Contact.where(df.Contact > 0))
    out = {}
    # A1 decrement, days 1-5
    tr = df[(df.Day <= 5) & (((df.Treatment == "Q") & (df.Bridge == "Q")) | ((df.Treatment == "CA") & (df.Bridge == "CAF")) | ((df.Treatment == "CC") & (df.Bridge == "A")))].copy()
    tr["g"] = pd.Categorical(tr.Treatment, ["CC", "Q", "CA"])
    for y in ["Y", "Yc"]:
        m = smf.ols(f"{y} ~ g * Day", tr.dropna(subset=[y])).fit(cov_type="HC3")
        res = {}
        for g in ["Q", "CA"]:
            k = f"g[T.{g}]:Day"
            res[g] = {"slope_diff": float(m.params[k]), "se": float(m.bse[k]), "p": one_sided(m.params[k], m.bse[k], -1)}
        res["slopes"] = {g: float(np.polyfit(tr[tr.Treatment == g].Day, tr[tr.Treatment == g][y].fillna(tr[y].mean()), 1)[0]) for g in ["CC", "Q", "CA"]}
        out[f"A1_{y}"] = res
    out["A1_met"] = all(out["A1_Y"][g]["slope_diff"] < 0 and out["A1_Y"][g]["p"] < 0.025 for g in ["Q", "CA"])
    # A2 specificity, day 6
    d6 = df[df.Day == 6]
    a2 = {}
    for g, own, other in [("Q", "Q", "CAF"), ("CA", "CAF", "Q")]:
        a = d6[(d6.Treatment == g) & (d6.Bridge == other)].Y
        b = d6[(d6.Treatment == g) & (d6.Bridge == own)].Y
        t, p = welch_one_sided(a, b)
        naive = d6[(d6.Treatment == "C") & (d6.Bridge == other)].Y
        a2[g] = {"n_other": len(a), "n_own": len(b), "mean_other": float(a.mean()), "mean_own": float(b.mean()), "t": t, "p": p,
                 "vs_naive_same_bridge": tost(a, naive) | {"n_naive": len(naive)}}
    out["A2"] = a2
    out["A2_met"] = all(a2[g]["t"] > 0 and a2[g]["p"] < 0.025 for g in a2)
    # A3 recovery: day 9 - day 6 on trained stimulus, trained vs C
    a3 = {}
    for g, br in [("Q", "Q"), ("CA", "CAF")]:
        s = df[df.Day.isin([6, 9]) & (df.Bridge == br) & df.Treatment.isin([g, "C"])].copy()
        s["trained"] = (s.Treatment == g).astype(int)
        s["d9"] = (s.Day == 9).astype(int)
        m = smf.ols("Y ~ trained * d9", s).fit(cov_type="HC3")
        k = "trained:d9"
        cells = s.groupby(["Treatment", "Day"]).Y.agg(["mean", "count"]).reset_index().to_dict("records")
        a3[g] = {"interaction": float(m.params[k]), "se": float(m.bse[k]), "p": one_sided(m.params[k], m.bse[k], +1), "cells": cells}
    out["A3"] = a3
    out["A3_met"] = all(a3[g]["interaction"] > 0 and a3[g]["p"] < 0.025 for g in a3)
    # robustness: ranks
    tr["rY"] = tr.Y.rank()
    m = smf.ols("rY ~ g * Day", tr).fit(cov_type="HC3")
    out["robust_rank_A1"] = {g: {"coef": float(m.params[f"g[T.{g}]:Day"]), "p": one_sided(m.params[f"g[T.{g}]:Day"], m.bse[f"g[T.{g}]:Day"], -1)} for g in ["Q", "CA"]}
    out["day_means"] = tr.groupby(["Treatment", "Day"]).Crossing_time.median().unstack().round(1).to_dict()
    return out


def d2(path, R, rng):
    df = read_txt(path)
    log = {}
    df["cross"] = crossing(df, log)
    R["D2_crossing"] = log
    n0 = len(df)
    df = df[df.cross > 0].copy()
    R["D2_rows"] = {"total": n0, "used": len(df)}
    df["Y"] = np.log(df.cross)
    df["ind"] = df.Session.astype(str) + "_" + df.Condition + "_" + df.Replicat.astype(str)
    df["nacl"] = (df.Condition == "NaCl").astype(int)
    out = {}
    tr = df[df.Jour.str.startswith("Jour")].copy()
    tr["day"] = tr.Jour.str[-1].astype(int)
    m = smf.mixedlm("Y ~ nacl * day", tr, groups=tr["ind"]).fit(reml=True)
    k = "nacl:day"
    out["B1"] = {"interaction": float(m.params[k]), "se": float(m.bse[k]), "p": one_sided(m.params[k], m.bse[k], -1),
                 "median_min": tr.groupby(["Condition", "day"]).cross.median().unstack().round(1).to_dict()}
    out["B1_met"] = out["B1"]["interaction"] < 0 and out["B1"]["p"] < 0.05
    te = df[df.Jour.isin(["Test1", "Test2"])].copy()
    te["t2"] = (te.Jour == "Test2").astype(int)
    m = smf.mixedlm("Y ~ nacl * t2", te, groups=te["ind"]).fit(reml=True)
    k = "nacl:t2"
    out["B2"] = {"interaction": float(m.params[k]), "se": float(m.bse[k]), "p": one_sided(m.params[k], m.bse[k], +1),
                 "median_min": te.groupby(["Condition", "Jour"]).cross.median().unstack().round(1).to_dict(),
                 "test2_tost": tost(te[(te.t2 == 1) & (te.nacl == 1)].Y, te[(te.t2 == 1) & (te.nacl == 0)].Y)}
    out["B2_met"] = out["B2"]["interaction"] > 0 and out["B2"]["p"] < 0.05
    out["recovery_days_median_min"] = df[df.Jour.str.startswith("Recovery")].groupby(["Condition", "Jour"]).cross.median().unstack().round(1).to_dict()
    out["H14b"] = {c: shape_test(tr[tr.Condition == c], rng) for c in ["NaCl", "Agar"]}
    return out


def fits(y):
    """Return (rss_linear, rss_step) for one individual's 5 values (days 1-5)."""
    x = np.arange(1, 6)
    b = np.polyfit(x, y, 1)
    rss_lin = float(((y - np.polyval(b, x)) ** 2).sum())
    rss_step = min(float(((y[:k] - y[:k].mean()) ** 2).sum() + ((y[k:] - y[k:].mean()) ** 2).sum()) for k in range(1, 5))
    return rss_lin, rss_step


def dbic(Y):
    n = 5
    tot = 0.0
    for y in Y:
        rl, rs = fits(y)
        rl, rs = max(rl, 1e-9), max(rs, 1e-9)
        bic_l = n * np.log(rl / n) + 3 * np.log(n)
        bic_s = n * np.log(rs / n) + 4 * np.log(n)
        tot += bic_l - bic_s
    return tot


def shape_test(tr, rng, B=1000):
    w = tr.pivot_table(index="ind", columns="day", values="Y").dropna()
    Y = w.values
    obs = dbic(Y)
    x = np.arange(1, 6)
    coefs = np.array([np.polyfit(x, y, 1) for y in Y])
    resid = np.concatenate([y - np.polyval(c, x) for y, c in zip(Y, coefs)])
    sigma = float(np.sqrt((resid ** 2).sum() / (Y.size - 2 * len(Y))))
    null = np.array([dbic(np.array([np.polyval(c, x) for c in coefs]) + rng.normal(0, sigma, Y.shape)) for _ in range(B)])
    lo, hi = np.percentile(null, [5, 95])
    verdict = "step" if obs > hi else ("gradual" if obs < lo else "undecided")
    return {"n_individuals": int(len(Y)), "dBIC_obs": float(obs), "null_p5": float(lo), "null_p95": float(hi),
            "p_step": float((null >= obs).mean()), "verdict": verdict}


def d3(path, R):
    df = read_txt(path)
    log = {}
    df["cross"] = crossing(df, log)
    R["D3_crossing"] = log
    n0 = len(df)
    df = df[df.cross > 0].copy()
    R["D3_rows"] = {"total": n0, "used": len(df)}
    df["Y"] = np.log(df.cross)
    df["n"] = df.Configuration.str.len()
    df["f"] = df.Configuration.str.count("H") / df.n
    df["anyH"] = (df.f > 0).astype(int)
    df["batch"] = df.Date.astype(str)
    ml = smf.ols("Y ~ f + n + C(batch)", df).fit()
    ms = smf.ols("Y ~ anyH + n + C(batch)", df).fit()
    mb = smf.ols("Y ~ f + anyH + n + C(batch)", df).fit()
    out = {"AIC_lin": float(ml.aic), "AIC_step": float(ms.aic),
           "both_f": {"coef": float(mb.params["f"]), "p": float(mb.pvalues["f"])},
           "both_anyH": {"coef": float(mb.params["anyH"]), "p": float(mb.pvalues["anyH"])},
           "median_by_fraction": df.groupby(df.f.round(2)).cross.agg(["median", "count"]).round(1).reset_index().to_dict("records")}
    graded = out["AIC_lin"] <= out["AIC_step"] - 2 and out["both_f"]["coef"] < 0 and out["both_f"]["p"] < 0.05 and out["both_anyH"]["p"] >= 0.05
    thresh = out["AIC_step"] <= out["AIC_lin"] - 2 and out["both_anyH"]["coef"] < 0 and out["both_anyH"]["p"] < 0.05 and out["both_f"]["p"] >= 0.05
    out["verdict"] = "graded" if graded else ("threshold" if thresh else "mixed")
    return out


def main():
    data, outd = Path(sys.argv[1]), Path(sys.argv[2])
    outd.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    R = {}
    R["D1"] = d1(data / "Data_Ms_REV.sav", R)
    R["D2"] = d2(data / "Habituation.txt", R, rng)
    R["D3"] = d3(data / "Transfer.txt", R)
    R["H14_met"] = all([R["D1"]["A1_met"], R["D1"]["A2_met"], R["D1"]["A3_met"], R["D2"]["B1_met"], R["D2"]["B2_met"]])
    json.dump(R, open(outd / "results.json", "w"), indent=1, default=str)
    print(json.dumps({k: R[k] for k in ["H14_met"]}, indent=1))
    print("A1", R["D1"]["A1_met"], "A2", R["D1"]["A2_met"], "A3", R["D1"]["A3_met"], "B1", R["D2"]["B1_met"], "B2", R["D2"]["B2_met"])
    print("H14b", R["D2"]["H14b"])
    print("H14c", R["D3"]["verdict"])


if __name__ == "__main__":
    main()
