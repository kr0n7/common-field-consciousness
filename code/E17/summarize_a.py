"""E17 Part A summary: A1 timing fit and A2 proxy validity. Usage: python summarize_a.py results/E17"""
import sys, json
import numpy as np, pandas as pd
from scipy import stats
out = sys.argv[1]
r = pd.DataFrame(json.load(open(f"{out}/part_a_raw.json")))
# IIT 4.0 treats phi_s <= 0 as reducible (phi_s = 0); this PyPhi branch returns negative values in some states,
# so each state value is clipped at 0 (and |x| < 1e-9 is a floating-point zero) before the mean over states.
r["phi_s"] = [float(np.mean([p if p > 1e-9 else 0.0 for p in ph])) if ph else np.nan for ph in r.phis]
res = {"by_n": r.groupby("n").agg(networks=("phi_s", "size"), phi_positive=("phi_s", lambda x: int((x > 0).sum())),
                                  strongly_connected=("strongly_connected", "sum"), time_mean_s=("time_mean", "mean"),
                                  time_max_s=("time_max", "max"), timeouts=("timeouts", "sum")).reset_index().to_dict("records")}
# A1: log(time) on n and on n^2 (per-network mean time)
x, y = r.n.values.astype(float), np.log(r.time_mean.values)
fits = {}
for name, X in [("n", x), ("n2", x ** 2)]:
    lr = stats.linregress(X, y); fits[name] = dict(slope=lr.slope, intercept=lr.intercept, r2=lr.rvalue ** 2)
best = max(fits, key=lambda k: fits[k]["r2"]); f = fits[best]
ext = {str(n): float(np.exp(f["intercept"] + f["slope"] * (n if best == "n" else n ** 2))) for n in (20, 100)}
res["A1"] = dict(fits=fits, best=best, extrapolated_seconds=ext,
                 note="dominated by reducible networks (phi_s = 0 found fast); see part_a_xor_timing.json")
# A2
rng = np.random.default_rng(17)
a2 = {}
for p in [c for c in r.columns if c.endswith("_uniform") or c.endswith("_stationary")]:
    d = {}
    for scope, sub in [("pooled", r)] + [(f"n{n}", r[r.n == n]) for n in sorted(r.n.unique())]:
        rho = stats.spearmanr(sub.phi_s, sub[p]).correlation
        d[scope] = None if np.isnan(rho) else float(rho)
    boots = []
    for _ in range(5000):
        s = r.iloc[rng.integers(len(r), size=len(r))]
        boots.append(stats.spearmanr(s.phi_s, s[p]).correlation)
    lo, hi = np.nanpercentile(boots, [2.5, 97.5])
    d["pooled_ci95"] = [float(lo), float(hi)]
    d["adequate"] = bool(d["pooled"] is not None and d["pooled"] >= 0.7 and lo > 0.5)
    a2[p] = d
res["A2"] = a2
res["any_proxy_adequate"] = any(v["adequate"] for v in a2.values())
# exploratory: within phi_s > 0 or strongly connected only
sc = r[r.strongly_connected]
res["exploratory_strongly_connected"] = {p: float(stats.spearmanr(sc.phi_s, sc[p]).correlation) for p in a2}
json.dump(res, open(f"{out}/part_a_summary.json", "w"), indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
