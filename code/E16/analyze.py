"""E16: dreams dated before unforeseen global events (preregistro/E16-dreams-before-unforeseen-events.md).
Usage: python analyze.py sddb.csv outdir"""
import sys, os, json, re
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from events import EVENTS
from embed import embed

SEED = 16
NSURR = 10000
PRE, POST = (-7, -1), (1, 14)


def load(path):
    d = pd.read_csv(path)
    n0 = len(d)
    d["date"] = pd.to_datetime(d["Dream Date"], errors="coerce", format="mixed").dt.normalize()
    d = d[d.date.notna()]
    d["text"] = d["Dream Text"].fillna("").astype(str)
    d["nw"] = d.text.str.split().str.len()
    d = d[d.nw >= 20]
    d["norm"] = d.text.str.lower().str.replace(r"\s+", " ", regex=True).str.strip()
    d = d.drop_duplicates("norm").sort_values("date").reset_index(drop=True)
    return d, n0


def embed_chunked(texts, cdir, size=4000):
    os.makedirs(cdir, exist_ok=True); parts = []
    for i in range(0, len(texts), size):
        f = f"{cdir}/{i:06d}.npy"
        if not os.path.exists(f):
            np.save(f, embed(texts[i:i + size])); print("embedded", i + size, flush=True)
        parts.append(np.load(f))
    return np.vstack(parts)


def keyword_rates(texts, nwords):
    out = np.zeros((len(texts), len(EVENTS)))
    low = [t.lower() for t in texts]
    for j, (_, _, _, kws) in enumerate(EVENTS):
        pats = [re.compile(r"\b" + re.escape(k) + r"\b") for k in kws]
        out[:, j] = [sum(len(p.findall(t)) for p in pats) for t in low]
    return out / nwords[:, None] * 1000


class Windows:
    """Per-day cumulative sums so any window mean/SD is O(1)."""
    def __init__(self, day_idx, S, ndays):
        self.cnt = np.concatenate([[0], np.cumsum(np.bincount(day_idx, minlength=ndays))])
        self.s1 = np.vstack([np.zeros(S.shape[1]), np.cumsum(np.array([np.bincount(day_idx, S[:, j], ndays) for j in range(S.shape[1])]).T, 0)])
        self.s2 = np.vstack([np.zeros(S.shape[1]), np.cumsum(np.array([np.bincount(day_idx, S[:, j] ** 2, ndays) for j in range(S.shape[1])]).T, 0)])
        self.ndays = ndays

    def rng_sum(self, a, b, j):  # inclusive day indices, clipped
        a = np.clip(a, 0, self.ndays); b = np.clip(b + 1, 0, self.ndays)
        return self.cnt[b] - self.cnt[a], self.s1[b, j] - self.s1[a, j], self.s2[b, j] - self.s2[a, j]

    def window(self, t, lo, hi, j):
        return self.rng_sum(t + lo, t + hi, j)

    def baseline(self, t, j):
        n1, a1, q1 = self.rng_sum(t - 365, t + 365, j)
        n2, a2, q2 = self.rng_sum(t - 30, t + 60, j)
        n, s, q = n1 - n2, a1 - a2, q1 - q2
        mu = s / np.maximum(n, 1); sd = np.sqrt(np.maximum(q / np.maximum(n, 1) - mu ** 2, 1e-12))
        return n, mu, sd

    def z(self, t, lo, hi, j):
        n, s, _ = self.window(t, lo, hi, j)
        nb, mu, sd = self.baseline(t, j)
        return (s / np.maximum(n, 1) - mu) / (sd / np.sqrt(np.maximum(n, 1))), n, nb

    def eligible(self, t, pre=PRE, post=POST, j=0):
        _, npre, nb = self.z(t, *pre, j)
        _, npost, _ = self.z(t, *post, j)
        return (npre >= 10) & (npost >= 10) & (nb >= 200)


def specificity(W, t, lo, hi, j, J):
    zm, _, _ = W.z(t, lo, hi, j)
    others = [W.z(t, lo, hi, k)[0] for k in range(J) if k != j]
    return zm - np.mean(others, axis=0)


def run(S, day_idx, ndays, ev_days, rng, pre=PRE, label=""):
    W = Windows(day_idx, S, ndays)
    J = S.shape[1]
    elig = [j for j in range(J) if W.eligible(np.array([ev_days[j]]), pre=pre)[0]]
    res = {"eligible_events": [EVENTS[j][1] for j in elig]}
    if len(elig) < 5:
        res["status"] = "not evaluable (<5 eligible events)"
        return res, None
    alld = np.arange(ndays)
    pool = alld[W.eligible(alld, pre=pre)]
    per = []
    for j in elig:
        t = np.array([ev_days[j]])
        zpre, npre, nb = W.z(t, *pre, j); zpost, npost, _ = W.z(t, *POST, j)
        per.append(dict(event=EVENTS[j][1], date=EVENTS[j][0], n_pre=int(npre[0]), n_post=int(npost[0]), n_base=int(nb[0]),
                        z_pre=float(zpre[0]), z_post=float(zpost[0]), spec_pre=float(specificity(W, t, *pre, j, J)[0])))
    k = len(elig)
    obs = {"Z_post": sum(p["z_post"] for p in per) / np.sqrt(k), "Z_pre": sum(p["z_pre"] for p in per) / np.sqrt(k),
           "Z_spec": sum(p["spec_pre"] for p in per) / np.sqrt(k)}
    T = rng.choice(pool, size=(NSURR, k))
    null = {"Z_post": np.zeros(NSURR), "Z_pre": np.zeros(NSURR), "Z_spec": np.zeros(NSURR)}
    for c, j in enumerate(elig):
        null["Z_post"] += W.z(T[:, c], *POST, j)[0]
        null["Z_pre"] += W.z(T[:, c], *pre, j)[0]
        null["Z_spec"] += specificity(W, T[:, c], *pre, j, J)
    for kk in null:
        null[kk] /= np.sqrt(k)
        res[kk] = float(obs[kk]); res["p_" + kk] = float((1 + (null[kk] >= obs[kk]).sum()) / (NSURR + 1))
        res["null95_" + kk] = float(np.percentile(null[kk], 95))
    res["surrogate_pool_days"] = int(len(pool))
    return res, pd.DataFrame(per)


def main(path, out):
    os.makedirs(out, exist_ok=True)
    d, n0 = load(path)
    origin = d.date.min() - pd.Timedelta(days=400)
    day_idx = (d.date - origin).dt.days.values
    ndays = int(day_idx.max()) + 400
    ev_days = [int((pd.Timestamp(e[0]) - origin).days) for e in EVENTS]
    cache = f"{out}/../.e16_cache.npy"
    if os.path.exists(cache):
        S = np.load(cache)
    else:
        E = embed_chunked(d.text.tolist(), f"{out}/../.e16_chunks")
        Dv = embed([e[2] for e in EVENTS])
        S = E @ Dv.T
        np.save(cache, S)
    K = keyword_rates(d.text.tolist(), d.nw.values.astype(float))
    summary = {"n_raw": int(n0), "n_used": int(len(d)), "date_range": [str(d.date.min().date()), str(d.date.max().date())]}
    variants = {"primary": (S, d.index.values, PRE), "lexical": (K, d.index.values, PRE),
                "S1_pre_incl_day_t": (S, d.index.values, (-7, 0)), "S2_pre_3days": (S, d.index.values, (-3, -1))}
    # S3: one report per participant per day; S4: drop the two largest surveys
    first = ~d.duplicated(["Participant ID", "date"])
    variants["S3_one_per_participant_day"] = (S[first.values], np.where(first)[0], PRE)
    big = d["Survey ID"].value_counts().index[:2]
    keep = ~d["Survey ID"].isin(big)
    variants["S4_drop_two_largest_surveys"] = (S[keep.values], np.where(keep)[0], PRE)
    summary["S4_dropped_surveys"] = [str(x) for x in d.loc[d["Survey ID"].isin(big), "Survey Name"].unique()]
    for name, (M, rows, pre) in variants.items():
        rng = np.random.default_rng(SEED)
        res, per = run(M, day_idx[rows], ndays, ev_days, rng, pre=pre)
        summary[name] = res
        if per is not None:
            per.to_csv(f"{out}/per_event_{name}.csv", index=False)
        print(name, json.dumps(res, indent=1, default=float))
    p = summary["primary"]
    if "p_Z_post" in p:
        if p["p_Z_post"] >= 0.05:
            reading = "T0 fails: method not sensitive; T1 not informative"
        elif p["p_Z_pre"] >= 0.05:
            reading = "null with a working control"
        elif p["p_Z_spec"] < 0.05:
            reading = "anomaly (needs time-stamped replication)"
        else:
            reading = "non-specific pre-event shift"
        summary["reading"] = reading
    json.dump(summary, open(f"{out}/results.json", "w"), indent=2, default=float)
    print("READING:", summary.get("reading"))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
