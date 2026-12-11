"""E1 enmienda 1: análisis confirmatorio GCP 1 (preregistro/E1-enmienda1-gcp.md).

Uso: python gcp_e1.py --data DIR --out DIR   (descarga lo que falte)
"""
import argparse, calendar, datetime as dt, gzip, hashlib, io, json, os, sys, urllib.request
import numpy as np

URL = "https://global-mind.org/data/eggsummary/{y}/basketdata-{y}-{m:02d}-{d:02d}.csv.gz"
DATA_END = dt.date(2025, 10, 31)
MIN_EGGS = 10
SEED = 20261211
NDRAW = 10000


def ts(s):
    return calendar.timegm(dt.datetime.strptime(s, "%Y-%m-%d %H:%M").timetuple())


def events():
    ev = []
    for y in range(2016, 2026):
        mid = calendar.timegm(dt.datetime(y, 1, 1).timetuple())
        ev.append(dict(id=f"NY{y}", cat="ano_nuevo",
                       win=[(mid - h * 3600 - 300, mid - h * 3600 + 300) for h in range(-10, 13)]))
    fixed = [
        ("WC2018", "mundial", "2018-07-15 15:00", 2), ("WC2022", "mundial", "2022-12-18 15:00", 2),
        ("OG2016", "olimpiadas", "2016-08-05 23:00", 3), ("OW2018", "olimpiadas", "2018-02-09 11:00", 3),
        ("OG2020", "olimpiadas", "2021-07-23 11:00", 3), ("OW2022", "olimpiadas", "2022-02-04 12:00", 3),
        ("OG2024", "olimpiadas", "2024-07-26 17:30", 3), ("FUN_ISABEL2", "ceremonia", "2022-09-19 10:00", 2),
        ("CORON_CARLOS3", "ceremonia", "2023-05-06 10:00", 2), ("FUN_FRANCISCO", "ceremonia", "2025-04-26 08:00", 2),
        ("ECL2017", "eclipse", "2017-08-21 17:25", 2), ("ECL2024", "eclipse", "2024-04-08 17:17", 2)]
    for i, c, s, h in fixed:
        t0 = ts(s)
        ev.append(dict(id=i, cat=c, win=[(t0, t0 + h * 3600)]))
    return ev


def days_of(win):
    out = set()
    for a, b in win:
        for t in range(a - a % 86400, b, 86400):
            out.add(dt.datetime.utcfromtimestamp(t).date())
    return out


def event_days(ev):
    s = set()
    for e in ev:
        s |= days_of(e["win"])
    return s


def controls(e, evdays):
    out = []
    for k in [s * k for k in range(1, 11) for s in (-1, 1)]:
        w = [(a + k * 7 * 86400, b + k * 7 * 86400) for a, b in e["win"]]
        ds = days_of(w)
        if any(abs((d - x).days) <= 1 for d in ds for x in evdays):
            continue
        if max(ds) > DATA_END:
            continue
        out.append((k, w))
    return out


def fetch(day, data):
    p = os.path.join(data, f"{day}.csv.gz")
    if not os.path.exists(p):
        u = URL.format(y=day.year, m=day.month, d=day.day)
        try:
            b = urllib.request.urlopen(u, timeout=120).read()
        except Exception as ex:  # noqa
            print("falta", day, ex, file=sys.stderr)
            return None
        open(p, "wb").write(b)
    return p


_cache = {}


def load_day(day, data):
    """Devuelve (t0, z[86400, n]) con NaN en huevo-segundos inválidos o huevos podridos."""
    if day in _cache:
        return _cache[day]
    p = fetch(day, data)
    if p is None:
        _cache[day] = None
        return None
    import pandas as pd
    with gzip.open(p, "rt") as f:
        lines = f.read().splitlines()
    t0 = int([l for l in lines if l.startswith("11,2,")][0].split(",")[2])
    data13 = "\n".join(l for l in lines if l.startswith("13,"))
    n = max(l.count(",") for l in lines if l.startswith("13,")) - 2
    df = pd.read_csv(io.StringIO(data13), header=None, names=range(n + 3))
    secs = df[1].to_numpy() - t0
    x = np.full((86400, n), np.nan)
    keep = (secs >= 0) & (secs < 86400)
    x[secs[keep]] = df.iloc[:, 3:].to_numpy(dtype=float)[keep]
    x[(x < 0) | (x > 200)] = np.nan
    # huevos podridos por día entero
    nv = np.sum(~np.isnan(x), 0)
    with np.errstate(invalid="ignore"):
        m = np.nanmean(x, 0)
    with np.errstate(invalid="ignore", divide="ignore"):
        zm = (m - 100) / np.sqrt(50 / nv)
        s2 = np.nanvar(x, 0, ddof=1)
        zv = (s2 / 50 - 1) * np.sqrt((nv - 1) / 2)
    bad = (nv < 3600) | (np.abs(zm) > 5) | (np.abs(zv) > 5) | np.isnan(zm)
    x[:, bad] = np.nan
    z = (x - 100) / np.sqrt(50)
    out = (t0, z, int(bad.sum()), int(n))
    _cache[day] = out
    return out


def zs_seconds(win, data, min_eggs=MIN_EGGS):
    """Stouffer Z por segundo para los segundos válidos de la ventana."""
    zs, need = [], 0
    for a, b in win:
        need += b - a
        for t in range(a - a % 86400, b, 86400):
            d = load_day(dt.datetime.utcfromtimestamp(t).date(), data)
            if d is None:
                continue
            t0, z, _, _ = d
            lo, hi = max(a, t) - t0, min(b, t + 86400) - t0
            blk = z[lo:hi]
            nn = np.sum(~np.isnan(blk), 1)
            s = np.nansum(blk, 1) / np.sqrt(np.maximum(nn, 1))
            zs.append(s[nn >= min_eggs])
    zs = np.concatenate(zs) if zs else np.array([])
    return zs, need


def stat(zs):
    T = len(zs)
    return float(np.sum(zs ** 2 - 1) / np.sqrt(2 * T)) if T else np.nan


def bf10(zcal, E, mu=0.33, sd=0.10, n=20001):
    d = np.linspace(1e-6, mu + 8 * sd, n)
    prior = np.exp(-0.5 * ((d - mu) / sd) ** 2)
    prior /= np.trapezoid(prior, d)
    like = np.exp(-0.5 * (zcal - d * np.sqrt(E)) ** 2)
    return float(np.trapezoid(like * prior, d) / np.exp(-0.5 * zcal ** 2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data")
    ap.add_argument("--out", default="../../results/E1")
    ap.add_argument("--min-eggs", type=int, default=MIN_EGGS)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    os.makedirs(a.data, exist_ok=True); os.makedirs(a.out, exist_ok=True)
    ev = events(); evd = event_days(ev)
    res, nulls = [], {}
    for e in ev:
        zs, need = zs_seconds(e["win"], a.data, a.min_eggs)
        ok = len(zs) >= 0.5 * need
        r = dict(id=e["id"], cat=e["cat"], T=len(zs), T_needed=need, valid=ok, Z=stat(zs) if ok else None)
        cz = []
        for k, w in controls(e, evd):
            czs, cneed = zs_seconds(w, a.data, a.min_eggs)
            if len(czs) >= 0.5 * cneed:
                cz.append(stat(czs))
        r["n_controls"] = len(cz); r["controls_Z"] = cz
        res.append(r)
        print(e["id"], r["T"], r["Z"], len(cz), np.round(np.mean(cz), 3) if cz else None, flush=True)
        _cache.clear()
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
    # control positivo: inyectar δ = 0,33 por evento en las combinaciones nulas
    rng2 = np.random.default_rng(SEED + 1)
    inj = np.zeros(NDRAW)
    for r in use:
        c = np.array(r["controls_Z"]) + 0.33
        inj += c[rng2.integers(0, len(c), NDRAW)]
    inj /= np.sqrt(E)
    crit = np.quantile(draws, 0.95)
    from math import erfc, sqrt
    summ = dict(E=E, excluded=[r["id"] for r in res if r not in use], Z_comb=float(zobs), p_emp=p_emp,
                p_theor=0.5 * erfc(zobs / sqrt(2)), null_mean=mu0, null_sd=sd0, Z_cal=float(zcal),
                BF10=bf10(zcal, E), power_injected_0p33=float(np.mean(inj >= crit)), min_eggs=a.min_eggs)
    bf = summ["BF10"]
    summ["decision"] = ("replicación" if p_emp < 0.05 else
                        ("evidencia contra efecto tamaño GCP" if bf < 1 / 3 else "no concluyente"))
    json.dump(dict(summary=summ, events=res), open(os.path.join(a.out, f"resultado{a.tag}.json"), "w"),
              indent=1, ensure_ascii=False)
    print(json.dumps(summ, indent=1, ensure_ascii=False))
    with open(os.path.join(a.out, f"ficheros_sha256{a.tag}.txt"), "w") as f:
        for fn in sorted(os.listdir(a.data)):
            f.write(hashlib.sha256(open(os.path.join(a.data, fn), "rb").read()).hexdigest() + "  " + fn + "\n")


if __name__ == "__main__":
    main()
