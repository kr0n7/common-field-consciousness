"""E18: background-field signatures in GCP RNG networks (preregistro/E18-background-field-rng.md).

Step 1 (GCP 1, per day):  python bg_field.py gcp1 --data DIR --out OUT   (downloads, processes, deletes raw files)
Step 2 (GCP 2):           python bg_field.py gcp2 --data DIR_WITH_MONTHLY_ZIPS --out OUT
Step 3 (tests):           python bg_field.py test --out OUT
"""
import argparse, datetime as dt, glob, json, os, sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "E1"))
import gcp_e1  # noqa: E402  (egg cleaning of E1 amendment 1)

MAXL = 300
SEED = 20261212
START, END = dt.date(1998, 8, 5), dt.date(2025, 10, 31)


def _acorr(x, maxl):
    """Non-circular autocorrelation sums along axis 0 for lags 0..maxl. x: (T, k)."""
    T = x.shape[0]
    n = 1 << int(np.ceil(np.log2(2 * T)))
    F = np.fft.rfft(x, n=n, axis=0)
    r = np.fft.irfft(F * np.conj(F), n=n, axis=0)[:maxl + 1]
    return r.sum(axis=1) if r.ndim == 2 else r


def hour_stats(z):
    """z: (3600, n) with NaN. Returns numerator N_L and pair counts P_L, L = 0..MAXL."""
    v = (~np.isnan(z)).astype(float)
    z0 = np.nan_to_num(z)
    S, nv = z0.sum(1), v.sum(1)
    num = _acorr(S[:, None], MAXL) - _acorr(z0, MAXL)
    cnt = _acorr(nv[:, None], MAXL) - _acorr(v, MAXL)
    return num, np.rint(cnt)


def sample_days():
    rng = np.random.default_rng(SEED)
    span = (END - START).days + 1
    idx = rng.choice(span, 1200, replace=False)
    return [START + dt.timedelta(days=int(i)) for i in idx]


def gcp1(a):
    os.makedirs(a.out, exist_ok=True)
    outf = os.path.join(a.out, "gcp1_hours.npz")
    done = {}
    if os.path.exists(outf):
        d = np.load(outf, allow_pickle=True)
        done = {k: d[k] for k in d.files}
    days, N, P, used, skipped = (list(done.get("days", [])), list(done.get("N", [])), list(done.get("P", [])),
                                 int(done.get("used", 0)), list(done.get("skipped", [])))
    seen = set(days) | set(skipped)
    for day in sample_days():
        if used >= 1000:
            break
        key = day.isoformat()
        if key in seen:
            continue
        d = gcp_e1.load_day(day, a.data)
        gcp_e1._cache.clear()
        p = os.path.join(a.data, f"{day}.csv.gz")
        if d is None:
            skipped.append(key)
            continue
        t0, z, nbad, n = d
        good = np.sum(~np.isnan(z), 0) > 0
        if good.sum() < 10:
            skipped.append(key)
            if os.path.exists(p):
                os.remove(p)
            continue
        z = z[:, good]
        hn, hp = [], []
        for h in range(24):
            nn, pp = hour_stats(z[h * 3600:(h + 1) * 3600])
            hn.append(nn)
            hp.append(pp)
        days.append(key)
        N.append(np.array(hn))
        P.append(np.array(hp))
        used += 1
        if os.path.exists(p):
            os.remove(p)
        if used % 25 == 0:
            np.savez(outf, days=np.array(days), N=np.array(N), P=np.array(P), used=used, skipped=np.array(skipped))
            print(used, key, flush=True)
    np.savez(outf, days=np.array(days), N=np.array(N), P=np.array(P), used=used, skipped=np.array(skipped))
    print("done", used, "skipped", len(skipped))


def gcp2(a):
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "E1"))
    import gcp2_e1
    T, NC, D = gcp2_e1.load(a.data)
    hrs = T // 3600
    u, inv = np.unique(hrs, return_inverse=True)
    s = np.bincount(inv, weights=NC)
    c = np.bincount(inv)
    np.savez(os.path.join(a.out, "gcp2_hours.npz"), hour=u, sum=s, n=c)
    print("gcp2 hours", len(u))


def gmst_hours(unix):
    jd = unix / 86400.0 + 2440587.5
    return (18.697374558 + 24.06570982441908 * (jd - 2451545.0)) % 24


def harmonics(unix):
    ut = (unix % 86400) / 3600.0
    sid = gmst_hours(unix)
    ast = (2 * ut - sid) % 24  # anti-sidereal time: 2 x solar rate - sidereal rate
    cols, names = [np.ones_like(ut)], ["const"]
    for nm, x in (("sid", sid), ("sol", ut), ("ast", ast)):
        for k in (1, 2):
            cols += [np.cos(2 * np.pi * k * x / 24), np.sin(2 * np.pi * k * x / 24)]
            names += [f"{nm}_c{k}", f"{nm}_s{k}"]
    return np.column_stack(cols), names


def wls_F(y, X, w, names, group):
    from scipy.stats import f as fdist
    sw = np.sqrt(w)
    Xw, yw = X * sw[:, None], y * sw
    beta, *_ = np.linalg.lstsq(Xw, yw, rcond=None)
    res = yw - Xw @ beta
    dof = len(y) - X.shape[1]
    s2 = res @ res / dof
    cov = s2 * np.linalg.inv(Xw.T @ Xw)
    idx = [i for i, n in enumerate(names) if n.startswith(group)]
    b = beta[idx]
    F = float(b @ np.linalg.solve(cov[np.ix_(idx, idx)], b) / len(idx))
    p = float(fdist.sf(F, len(idx), dof))
    amp1 = float(np.hypot(beta[names.index(f"{group}_c1")], beta[names.index(f"{group}_s1")]))
    phase1 = float((np.degrees(np.arctan2(beta[names.index(f"{group}_s1")], beta[names.index(f"{group}_c1")])) % 360) / 15)
    return dict(F=F, p=p, amp_k1=amp1, phase_k1_hours=phase1)


def test(a):
    from scipy.stats import ttest_1samp
    d = np.load(os.path.join(a.out, "gcp1_hours.npz"), allow_pickle=True)
    N, P, days = d["N"], d["P"], d["days"]  # (D, 24, L)
    R = {"n_days": int(len(days)), "n_skipped": int(len(d["skipped"]))}
    # BG1
    Nd, Pd = N.sum(1), P.sum(1)
    with np.errstate(invalid="ignore", divide="ignore"):
        cd = Nd / Pd
    exc = cd[:, 0] - cd[:, 1:].mean(1)
    exc = exc[np.isfinite(exc)]
    t = ttest_1samp(exc, 0, alternative="greater")
    rng = np.random.default_rng(SEED)
    flips = np.array([np.mean(exc * rng.choice([-1, 1], len(exc))) for _ in range(10000)])
    R["BG1"] = dict(mean_excess=float(exc.mean()), se=float(exc.std(ddof=1) / np.sqrt(len(exc))),
                    ci95=[float(exc.mean() - 1.96 * exc.std(ddof=1) / np.sqrt(len(exc))),
                          float(exc.mean() + 1.96 * exc.std(ddof=1) / np.sqrt(len(exc)))],
                    t=float(t.statistic), p_t=float(t.pvalue),
                    p_signflip=float((1 + np.sum(flips >= exc.mean())) / 10001),
                    mean_c0=float(np.nanmean(cd[:, 0])), mean_c_lags=float(np.nanmean(cd[:, 1:])))
    years = np.array([int(s[:4]) for s in days])
    R["BG1_by_year"] = {int(y): float(np.nanmean((cd[years == y, 0] - cd[years == y, 1:].mean(1)))) for y in np.unique(years)}
    # BG2 on GCP 1
    ch = N / np.where(P > 0, P, np.nan)
    dh = ch[:, :, 0] - np.nanmean(ch[:, :, 1:], axis=2)
    w = P[:, :, 0]
    base = np.array([dt.datetime.fromisoformat(s).replace(tzinfo=dt.timezone.utc).timestamp() for s in days])
    unix = (base[:, None] + 3600 * np.arange(24)[None, :] + 1800).ravel()
    y, ww = dh.ravel(), w.ravel()
    ok = np.isfinite(y) & (ww > 0)
    X, names = harmonics(unix[ok])
    R["BG2_gcp1"] = {g: wls_F(y[ok], X, ww[ok], names, g) for g in ("sid", "sol", "ast")}
    # BG2-R on GCP 2
    f2 = os.path.join(a.out, "gcp2_hours.npz")
    if os.path.exists(f2):
        g = np.load(f2)
        m = g["n"] >= 1800
        yy = g["sum"][m] / g["n"][m]
        X2, n2 = harmonics(g["hour"][m] * 3600.0 + 1800)
        R["BG2R_gcp2"] = {k: wls_F(yy, X2, g["n"][m].astype(float), n2, k) for k in ("sid", "sol", "ast")}
        R["BG2R_gcp2"]["n_hours"] = int(m.sum())
    b1 = R["BG1"]
    R["decision"] = dict(
        BG1="pass" if (b1["p_t"] < 0.05 and b1["p_signflip"] < 0.05) else "null",
        BG2=("not interpretable (anti-sidereal significant)" if R["BG2_gcp1"]["ast"]["p"] < 0.05 else
             ("pass" if R["BG2_gcp1"]["sid"]["p"] < 0.05 else "null")))
    if "BG2R_gcp2" in R:
        s1, s2 = R["BG2_gcp1"]["sid"]["phase_k1_hours"], R["BG2R_gcp2"]["sid"]["phase_k1_hours"]
        dph = min(abs(s1 - s2), 24 - abs(s1 - s2))
        R["decision"]["BG2R"] = ("not interpretable (anti-sidereal significant)" if R["BG2R_gcp2"]["ast"]["p"] < 0.05 else
                                 ("pass" if (R["BG2R_gcp2"]["sid"]["p"] < 0.05 and dph <= 3) else "null"))
        R["decision"]["phase_difference_hours"] = dph
    json.dump(R, open(os.path.join(a.out, "resultado.json"), "w"), indent=1)
    print(json.dumps(R, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["gcp1", "gcp2", "test"])
    ap.add_argument("--data", default="data")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.data, exist_ok=True)
    os.makedirs(a.out, exist_ok=True)
    {"gcp1": gcp1, "gcp2": gcp2, "test": test}[a.step](a)
