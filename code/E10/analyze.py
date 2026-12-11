"""Preregistered E10 analysis: sigmoid vs linear (ΔAIC), threshold vs N.
Usage: python analyze.py results/E10/raw_*.csv --out results/E10
"""
import argparse, glob, json, os
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
from scipy.stats import linregress


def sig(x, lo, hi, x0, w):
    return lo + (hi - lo) / (1 + np.exp(-(x - x0) / w))


def aic_gauss(res, k):
    n = len(res)
    rss = max(float(np.sum(res ** 2)), 1e-12)
    return n * np.log(rss / n) + 2 * (k + 1)


def fit(x, y):
    sl = linregress(x, y)
    a_lin = aic_gauss(y - (sl.intercept + sl.slope * x), 2)
    best = None
    for x0 in np.linspace(x.min(), x.max(), 9):
        for w in (1, 3, 8):
            try:
                p, _ = curve_fit(sig, x, y, p0=[y.min(), y.max(), x0, w],
                                 bounds=([-0.05, -0.05, x.min() - 20, 0.3], [1.05, 1.05, x.max() + 20, 60]),
                                 maxfev=20000)
            except Exception:
                continue
            a = aic_gauss(y - sig(x, *p), 4)
            if best is None or a < best[0]:
                best = (a, p)
    a_sig, p = best
    return dict(aic_lin=a_lin, aic_sig=a_sig, dAIC=a_lin - a_sig, lo=p[0], hi=p[1], x0=p[2], w=p[3],
                slope_lin=sl.slope, amp=p[1] - p[0])


def boot_x0(x, y, B=200, seed=0):
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(B):
        i = rng.integers(0, len(x), len(x))
        try:
            f = fit(x[i], y[i])
            if f["amp"] > 0.1:
                out.append(f["x0"])
        except Exception:
            pass
    return (np.percentile(out, [2.5, 97.5]).tolist() if len(out) > 20 else [np.nan, np.nan]), len(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--metric", default="adopt")
    ap.add_argument("--boot", type=int, default=200)
    a = ap.parse_args()
    files = [f for g in a.files for f in glob.glob(g)]
    df = pd.concat([pd.read_csv(f) for f in files])
    rows = []
    for (m, c, N), g in df.groupby(["model", "cond", "N"]):
        x = g["level"].to_numpy(float); y = g[a.metric].to_numpy(float)
        f = fit(x, y)
        ci, nb = boot_x0(x, y, a.boot)
        f.update(model=m, cond=c, N=int(N), n=len(g), x0_lo=ci[0], x0_hi=ci[1], boot_ok=nb,
                 sharp=(f["dAIC"] >= 10 and f["amp"] >= 0.3))
        rows.append(f)
    res = pd.DataFrame(rows)[["model", "cond", "N", "n", "dAIC", "sharp", "x0", "x0_lo", "x0_hi", "w", "lo", "hi", "amp", "slope_lin", "boot_ok"]]
    os.makedirs(a.out, exist_ok=True)
    res.to_csv(os.path.join(a.out, f"fits_{a.metric}.csv"), index=False)
    # H10b: slope of the threshold against log2 N with limited board (only cells with a sharp sigmoid)
    h2 = {}
    for m, g in res[(res.cond == "limited") & res.sharp].groupby("model"):
        if len(g) >= 2:
            s = linregress(np.log2(g.N), g.x0)
            h2[m] = dict(slope_x0_per_log2N=s.slope, n_cells=len(g))
    with open(os.path.join(a.out, f"h10b_{a.metric}.json"), "w") as f:
        json.dump(h2, f, indent=1)
    # curvas medias
    curves = df.groupby(["model", "cond", "N", "level"])[a.metric].agg(["mean", "sem", "count"]).reset_index()
    curves.to_csv(os.path.join(a.out, f"curves_{a.metric}.csv"), index=False)
    try:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        models = sorted(df.model.unique()); conds = ["limited", "unlimited", "neighbors"]
        fig, ax = plt.subplots(len(models), 3, figsize=(12, 3.2 * len(models)), squeeze=False, sharey=True)
        for i, m in enumerate(models):
            for j, c in enumerate(conds):
                for N in sorted(df.N.unique()):
                    cc = curves[(curves.model == m) & (curves.cond == c) & (curves.N == N)]
                    ax[i, j].errorbar(cc.level, cc["mean"], cc["sem"], marker="o", ms=3, label=f"N={N}")
                ax[i, j].set_title(f"{m.split('/')[-1]} · {c}", fontsize=9)
                ax[i, j].set_xlabel("confianza señal (%)")
            ax[i, 0].set_ylabel(a.metric); ax[i, 0].legend(fontsize=7)
        fig.tight_layout(); fig.savefig(os.path.join(a.out, f"curves_{a.metric}.png"), dpi=120)
    except Exception as e:
        print("plot failed", e)
    print(res.to_string(index=False)); print(json.dumps(h2, indent=1))


if __name__ == "__main__":
    main()
