"""E21: variance channel of a shared background field in GCP 1 (preregistro/E21-variance-channel-gcp.md).

Same pipeline as E18 BG1 with u = z^2 - 1 instead of z, on 1,000 fresh days (E18 days excluded).
  python variance_channel.py gcp1 --data DIR --out OUT     (downloads, processes, deletes raw files; resumable)
  python variance_channel.py test --out OUT --e18 ../../results/E18/gcp1_day_hour_summary.csv.gz
"""
import argparse, datetime as dt, gzip, json, os, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "E18"))
import bg_field as bg  # noqa: E402  (E18 helpers; also imports E1 egg cleaning)

SEED = 20261214


def e18_days(path):
    with gzip.open(path, "rt") as f:
        next(f)
        return {line.split(",")[0] for line in f}


def sample_days(excl):
    rng = np.random.default_rng(SEED)
    span = (bg.END - bg.START).days + 1
    pool = [i for i in range(span) if (bg.START + dt.timedelta(days=i)).isoformat() not in excl]
    idx = rng.choice(len(pool), 1200, replace=False)
    return [bg.START + dt.timedelta(days=pool[int(i)]) for i in idx]


def gcp1(a):
    outf = os.path.join(a.out, "gcp1_u_hours.npz")
    done = dict(np.load(outf, allow_pickle=True)) if os.path.exists(outf) else {}
    days, N, P = list(done.get("days", [])), list(done.get("N", [])), list(done.get("P", []))
    skipped, used = list(done.get("skipped", [])), int(done.get("used", 0))
    seen = set(days) | set(skipped)
    for day in sample_days(e18_days(a.e18)):
        if used >= 1000:
            break
        key = day.isoformat()
        if key in seen:
            continue
        d = bg.gcp_e1.load_day(day, a.data)
        bg.gcp_e1._cache.clear()
        p = os.path.join(a.data, f"{day}.csv.gz")
        if d is None:
            skipped.append(key); continue
        t0, z, nbad, n = d
        good = np.sum(~np.isnan(z), 0) > 0
        if good.sum() < 10:
            skipped.append(key)
            if os.path.exists(p): os.remove(p)
            continue
        u = z[:, good] ** 2 - 1.0          # NaN stays NaN
        hn, hp = [], []
        for h in range(24):
            nn, pp = bg.hour_stats(u[h * 3600:(h + 1) * 3600])
            hn.append(nn); hp.append(pp)
        days.append(key); N.append(np.array(hn)); P.append(np.array(hp)); used += 1
        if os.path.exists(p): os.remove(p)
        if used % 25 == 0:
            np.savez(outf, days=np.array(days), N=np.array(N), P=np.array(P), used=used, skipped=np.array(skipped))
            print(used, key, flush=True)
    np.savez(outf, days=np.array(days), N=np.array(N), P=np.array(P), used=used, skipped=np.array(skipped))
    print("done", used, "skipped", len(skipped))


def test(a):
    from scipy.stats import ttest_1samp
    d = np.load(os.path.join(a.out, "gcp1_u_hours.npz"), allow_pickle=True)
    N, P, days = d["N"], d["P"], d["days"]
    Nd, Pd = N.sum(1), P.sum(1)
    with np.errstate(invalid="ignore", divide="ignore"):
        cd = Nd / Pd
    exc = cd[:, 0] - cd[:, 1:].mean(1)
    exc = exc[np.isfinite(exc)]
    t = ttest_1samp(exc, 0, alternative="greater")
    rng = np.random.default_rng(SEED)
    flips = np.array([np.mean(exc * rng.choice([-1, 1], len(exc))) for _ in range(10000)])
    se = exc.std(ddof=1) / np.sqrt(len(exc))
    up = exc.mean() + 1.645 * se                    # one-sided 95 % upper bound on 16 Var(e^2)
    var_e2 = max(up, 0) / 16
    e_rms = float(np.sqrt(np.sqrt(var_e2)))         # e^2 with coefficient of variation 1: sd(e^2) = mean(e^2)
    years = np.array([int(s[:4]) for s in days])
    R = dict(n_days=int(len(days)), n_skipped=int(len(d["skipped"])),
             mean_excess=float(exc.mean()), se=float(se), ci95=[float(exc.mean() - 1.96 * se), float(exc.mean() + 1.96 * se)],
             t=float(t.statistic), p_t=float(t.pvalue), p_signflip=float((1 + np.sum(flips >= exc.mean())) / 10001),
             mean_c0=float(np.nanmean(cd[:, 0])), mean_c_lags=float(np.nanmean(cd[:, 1:])),
             upper95_16Var_e2=float(up), implied_rms_bias_e=e_rms,
             by_year={int(y): float(np.nanmean(cd[years == y, 0] - cd[years == y, 1:].mean(1))) for y in np.unique(years)})
    R["decision"] = "pass" if (R["p_t"] < 0.05 and R["p_signflip"] < 0.05) else "null"
    json.dump(R, open(os.path.join(a.out, "resultado.json"), "w"), indent=1)
    print(json.dumps(R, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["gcp1", "test"])
    ap.add_argument("--data", default="data")
    ap.add_argument("--out", required=True)
    ap.add_argument("--e18", default=os.path.join(os.path.dirname(__file__), "..", "..", "results", "E18",
                                                  "gcp1_day_hour_summary.csv.gz"))
    a = ap.parse_args()
    os.makedirs(a.data, exist_ok=True); os.makedirs(a.out, exist_ok=True)
    {"gcp1": gcp1, "test": test}[a.step](a)
