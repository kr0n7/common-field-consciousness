"""E21 amendment 1, rule 11: FFT pipeline vs direct pair loop on 20 random day-hours.
python check_routes.py --data DIR --out OUT   (uses days already processed in OUT/gcp1_u_hours.npz)"""
import argparse, datetime as dt, json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "E18"))
import bg_field as bg  # noqa: E402

ap = argparse.ArgumentParser(); ap.add_argument("--data", required=True); ap.add_argument("--out", required=True)
a = ap.parse_args()
d = np.load(os.path.join(a.out, "gcp1_u_hours.npz"), allow_pickle=True)
rng = np.random.default_rng(20261214)
picks = [(str(d["days"][i]), int(rng.integers(24))) for i in rng.choice(len(d["days"]), 20, replace=False)]
rows = []
for day, h in picks:
    r = bg.gcp_e1.load_day(dt.date.fromisoformat(day), a.data); bg.gcp_e1._cache.clear()
    t0, z, nbad, n = r
    z = z[:, np.sum(~np.isnan(z), 0) > 0]
    u = z[h * 3600:(h + 1) * 3600] ** 2 - 1
    Nf, Pf = bg.hour_stats(u)
    # direct route: lagged matrix products over all egg pairs (no FFT), own-egg terms removed
    T = u.shape[0]; L = bg.MAXL
    v = (~np.isnan(u)).astype(float); u0 = np.nan_to_num(u)
    Nd = np.zeros(L + 1); Pd = np.zeros(L + 1)
    for lag in range(L + 1):
        A = u0[:T - lag].T @ u0[lag:]; V = v[:T - lag].T @ v[lag:]
        Nd[lag] = A.sum() - np.trace(A); Pd[lag] = V.sum() - np.trace(V)
    k = u.shape[1]
    # FFT route counts lag pairs (t, t+L) once per ordered pair with sign convention of _acorr (both directions summed)
    cf, cdir = Nf / Pf, Nd / Pd
    rows.append(dict(day=day, hour=h, eggs=k, c0_fft=cf[0], c0_direct=cdir[0],
                     lagmean_fft=cf[1:].mean(), lagmean_direct=cdir[1:].mean(),
                     relerr_c0=abs(cf[0] - cdir[0]) / max(abs(cdir[0]), 1e-300),
                     relerr_lag=abs(cf[1:].mean() - cdir[1:].mean()) / max(abs(cdir[1:].mean()), 1e-300)))
    print(rows[-1], flush=True)
    p = os.path.join(a.data, f"{day}.csv.gz")
    if os.path.exists(p): os.remove(p)
R = dict(rows=rows, max_relerr_c0=max(r["relerr_c0"] for r in rows), max_relerr_lag=max(r["relerr_lag"] for r in rows))
R["pass"] = bool(R["max_relerr_c0"] < 1e-8 and R["max_relerr_lag"] < 1e-8)
json.dump(R, open(os.path.join(a.out, "check_routes.json"), "w"), indent=1, default=float)
print("max relerr", R["max_relerr_c0"], R["max_relerr_lag"], "pass", R["pass"])
