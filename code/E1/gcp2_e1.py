"""E1 amendment 2: confirmatory test on public GCP 2.0 per-second Global Network coherence
(preregistro/E1-amendment2-gcp2.md).

Usage: python gcp2_e1.py --data DIR_WITH_MONTHLY_ZIPS --out results/E1/gcp2 [--e1 results/E1/resultado.json]
Monthly zips: gcp2.net/data-results/data-download, "Network Coherence", group "Global Network".
"""
import argparse, calendar, datetime as dt, glob, hashlib, io, json, os, zipfile
from math import erfc, sqrt

import numpy as np
import pandas as pd

from gcp_e1 import bf10, days_of, ts

SEED = 20261211
NDRAW = 10000
MIN_DEV = 10
# official exclusion list as shown on gcp2.net/data-results/display-exclusion-dates on 2026-12-11
EXCL = [("2023-06-01 00:00", "2023-06-10 00:00"), ("2023-09-28 00:00", "2023-09-30 00:00"),
        ("2023-11-27 00:00", "2023-11-28 00:00"), ("2024-02-06 00:00", "2024-02-07 00:00"),
        ("2024-02-27 00:00", "2024-03-14 00:00"), ("2024-09-25 00:00", "2024-09-26 00:00"),
        ("2025-12-11 00:00", "2025-12-12 00:00"), ("2026-02-12 12:00", "2026-02-12 20:00"),
        ("2026-02-14 15:00", "2026-02-14 16:29"), ("2026-03-01 00:00", "2026-03-02 00:00")]


def events():
    ev = []
    for y in (2024, 2025, 2026):
        mid = calendar.timegm(dt.datetime(y, 1, 1).timetuple())
        ev.append(dict(id=f"NY{y}", cat="new_year",
                       win=[(mid - h * 3600 - 300, mid - h * 3600 + 300) for h in range(-10, 13)]))
    fixed = [("ECL2024", "eclipse", "2024-04-08 17:17", 2), ("EURO2024", "final", "2024-07-14 19:00", 2),
             ("OG2024", "olympics", "2024-07-26 17:30", 3), ("INAUG2025", "ceremony", "2025-01-20 17:00", 2),
             ("FUN_FRANCIS", "ceremony", "2025-04-26 08:00", 2), ("LEO14", "ceremony", "2025-05-18 08:00", 2),
             ("OW2026", "olympics", "2026-02-06 19:00", 3), ("WC2026", "final", "2026-07-19 19:00", 2),
             ("ECL2026", "eclipse", "2026-08-12 16:46", 2)]
    for i, c, s, h in fixed:
        t0 = ts(s)
        ev.append(dict(id=i, cat=c, win=[(t0, t0 + h * 3600)]))
    return ev


def load(data):
    parts = []
    for f in sorted(glob.glob(os.path.join(data, "*.zip"))):
        with zipfile.ZipFile(f) as z:
            for n in z.namelist():
                if n.endswith(".csv"):
                    parts.append(pd.read_csv(z.open(n)))
    df = pd.concat(parts, ignore_index=True)
    df.columns = [c.strip() for c in df.columns]
    df = df.apply(pd.to_numeric, errors="coerce").dropna()
    df = df[df.active_devices >= MIN_DEV]
    t = df.epoch_time_utc.astype(np.int64).values
    keep = np.ones(len(t), bool)
    for a, b in EXCL:
        keep &= ~((t >= ts(a)) & (t < ts(b)))
    df = df[keep].drop_duplicates("epoch_time_utc").sort_values("epoch_time_utc")
    return df.epoch_time_utc.astype(np.int64).values, df.network_coherence.values, df.active_devices.values


def window_vals(T, NC, D, win):
    idx, need = [], 0
    for a, b in win:
        i0, i1 = np.searchsorted(T, a), np.searchsorted(T, b)
        idx.append(np.arange(i0, i1))
        need += b - a
    idx = np.concatenate(idx) if idx else np.array([], int)
    return NC[idx], D[idx], need


def stat(nc):
    return float(np.sum(nc) / np.sqrt(2 * len(nc))) if len(nc) else np.nan


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--e1", default=None, help="amendment 1 resultado.json for the pooled secondary")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    T, NC, D = load(a.data)
    tmin, tmax = T.min(), T.max()
    ev = events()
    evd = set()
    for e in ev:
        evd |= days_of(e["win"])
    res = []
    for e in ev:
        nc, dv, need = window_vals(T, NC, D, e["win"])
        ok = len(nc) >= 0.5 * need
        r = dict(id=e["id"], cat=e["cat"], T=int(len(nc)), T_needed=int(need), valid=bool(ok),
                 Z=stat(nc) if ok else None, mean_devices=float(dv.mean()) if len(dv) else None)
        cz = []
        for k in [s * k for k in range(1, 11) for s in (-1, 1)]:
            w = [(x + k * 7 * 86400, y + k * 7 * 86400) for x, y in e["win"]]
            ds = days_of(w)
            if any(abs((d - q).days) <= 1 for d in ds for q in evd):
                continue
            cnc, _, cneed = window_vals(T, NC, D, w)
            if len(cnc) >= 0.5 * cneed:
                cz.append(stat(cnc))
        r["n_controls"], r["controls_Z"] = len(cz), cz
        res.append(r)
        print(e["id"], r["T"], r["Z"], len(cz), round(float(np.mean(cz)), 3) if cz else None, flush=True)
    use = [r for r in res if r["valid"] and r["n_controls"] > 0]
    E = len(use)
    zobs = sum(r["Z"] for r in use) / np.sqrt(E)
    rng = np.random.default_rng(SEED)
    draws = np.zeros(NDRAW)
    for r in use:
        c = np.array(r["controls_Z"])
        draws += c[rng.integers(0, len(c), NDRAW)]
    draws /= np.sqrt(E)
    p_emp = float((np.sum(draws >= zobs) + 1) / (NDRAW + 1))
    mu0, sd0 = float(draws.mean()), float(draws.std(ddof=1))
    zcal = (zobs - mu0) / sd0
    rng2 = np.random.default_rng(SEED + 1)
    inj = np.zeros(NDRAW)
    allc = np.concatenate([r["controls_Z"] for r in use])
    for r in use:
        c = np.array(r["controls_Z"]) + 0.33
        inj += c[rng2.integers(0, len(c), NDRAW)]
    inj /= np.sqrt(E)
    crit = np.quantile(draws, 0.95)
    bf = bf10(zcal, E)
    summ = dict(E=E, excluded=[r["id"] for r in res if r not in use], data_span_utc=[int(tmin), int(tmax)],
                Z_comb=float(zobs), p_emp=p_emp, p_theor=0.5 * erfc(zobs / sqrt(2)), null_mean=mu0, null_sd=sd0,
                Z_cal=float(zcal), BF10=bf, power_injected_0p33=float(np.mean(inj >= crit)),
                control_Ze_mean=float(allc.mean()), control_Ze_sd=float(allc.std(ddof=1)), n_control_windows=int(len(allc)))
    summ["decision"] = ("replication" if p_emp < 0.05 else
                        ("evidence against an effect of GCP size" if bf < 1 / 3 else "inconclusive"))
    if a.e1 and os.path.exists(a.e1):
        s1 = json.load(open(a.e1))["summary"]
        E1n = s1["E"]
        zpool = (np.sqrt(E1n) * s1["Z_cal"] + np.sqrt(E) * zcal) / np.sqrt(E1n + E)
        summ["pooled_GCP1_GCP2"] = dict(E=E1n + E, Z=float(zpool), p=0.5 * erfc(zpool / sqrt(2)), BF10=bf10(zpool, E1n + E))
    json.dump(dict(summary=summ, events=res), open(os.path.join(a.out, "resultado.json"), "w"), indent=1)
    print(json.dumps(summ, indent=1))
    with open(os.path.join(a.out, "ficheros_sha256.txt"), "w") as f:
        for fn in sorted(os.listdir(a.data)):
            if fn.endswith(".zip"):
                f.write(hashlib.sha256(open(os.path.join(a.data, fn), "rb").read()).hexdigest() + "  " + fn + "\n")


if __name__ == "__main__":
    main()
