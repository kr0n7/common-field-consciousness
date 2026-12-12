"""E17 Part C: Rosas et al. (2020) causal-emergence criterion Psi on simple binary systems.
Psi = I(V_t; V_t+1) - sum_j I(X^j_t; V_t+1), bits, plug-in, minus the mean of 100 time-shuffled surrogates.
Usage: python part_c.py outdir"""
import os, sys, json
import numpy as np, networkx as nx
from scipy import stats
SEED, RUNS, STEPS, BURN, NSURR, N = 17, 20, 100_000, 10_000, 100, 64


def ising(T, rng):
    L = 8; s = rng.choice([-1, 1], size=(RUNS, L, L))
    ii, jj = np.indices((L, L)); masks = [((ii + jj) % 2 == c) for c in (0, 1)]
    X = np.zeros((STEPS, RUNS, N), np.int8)
    for t in range(BURN + STEPS):
        for m in masks:  # checkerboard Glauber: one sweep = both sublattices
            h = np.roll(s, 1, 1) + np.roll(s, -1, 1) + np.roll(s, 1, 2) + np.roll(s, -1, 2)
            p_up = 1 / (1 + np.exp(-2 * h / T))
            new = np.where(rng.random(s.shape) < p_up, 1, -1)
            s = np.where(m, new, s)
        if t >= BURN:
            X[t - BURN] = (s.reshape(RUNS, N) > 0)
    return X


def majority(G, noise, rng):
    Adj = nx.to_numpy_array(G, nodelist=range(N)) + np.eye(N)
    s = rng.choice([-1, 1], size=(RUNS, N)).astype(float)
    X = np.zeros((STEPS, RUNS, N), np.int8)
    for t in range(BURN + STEPS):
        h = s @ Adj
        maj = np.where(h > 0, 1, np.where(h < 0, -1, s))
        flip = rng.random(s.shape) < noise
        s = np.where(flip, -maj, maj)
        if t >= BURN:
            X[t - BURN] = s > 0
    return X


def independent(rng):
    return (rng.random((STEPS, RUNS, N)) < 0.5).astype(np.int8)


def parity(rng):
    X = (rng.random((STEPS, RUNS, N)) < 0.5).astype(np.int8)
    par = X[0].sum(1) % 2
    for t in range(1, STEPS):
        keep = rng.random(RUNS) < 0.9
        target = np.where(keep, par, 1 - par)
        cur = X[t, :, :-1].sum(1) % 2
        X[t, :, -1] = (target - cur) % 2
        par = target
    return X


def mi_bits(a, b):
    """a: (T, k) binary, b: (T,) binary -> MI per column."""
    T = len(b); out = []
    for j in range(a.shape[1]):
        c = np.bincount(a[:, j] * 2 + b, minlength=4).reshape(2, 2) / T
        pa, pb = c.sum(1, keepdims=True), c.sum(0, keepdims=True); m = c > 0
        out.append((c[m] * np.log2(c[m] / (pa @ pb)[m])).sum())
    return np.array(out)


def psi_run(X, macro, rng):
    V = macro(X).astype(np.int64)
    Xt, Vt, Vn = X[:-1].astype(np.int64), V[:-1], V[1:]
    def psi(vn):
        return mi_bits(Vt[:, None], vn)[0] - mi_bits(Xt, vn).sum()
    raw = psi(Vn)
    surr = np.mean([psi(rng.permutation(Vn)) for _ in range(NSURR)])
    return raw - surr, raw


def mag_sign(X):
    return (X.mean(1) >= 0.5).astype(np.int8)


def par_macro(X):
    return (X.sum(1) % 2).astype(np.int8)


def modular64(rng):
    from part_b import graph
    return graph("modular", N, rng)


def main(out):
    os.makedirs(out, exist_ok=True)
    rng = np.random.default_rng(SEED)
    systems = {
        "independent_noise (neg. control)": (lambda: independent(rng), mag_sign),
        "parity (pos. control)": (lambda: parity(rng), par_macro),
        "ising_T1.5": (lambda: ising(1.5, rng), mag_sign),
        "ising_Tc2.269": (lambda: ising(2.269, rng), mag_sign),
        "ising_T3.5": (lambda: ising(3.5, rng), mag_sign),
        "majority_modular": (lambda: majority(modular64(rng), 0.1, rng), mag_sign),
        "majority_random_regular": (lambda: majority(nx.random_regular_graph(6, N, seed=int(rng.integers(2**31))), 0.1, rng), mag_sign),
    }
    res = {}
    for name, (sim, macro) in systems.items():
        X = sim()
        vals = [psi_run(X[:, r, :], macro, rng) for r in range(RUNS)]
        psi = np.array([v[0] for v in vals]); raw = np.array([v[1] for v in vals])
        m, se = psi.mean(), psi.std(ddof=1) / np.sqrt(RUNS)
        ci = m + np.array([-1, 1]) * stats.t.ppf(0.975, RUNS - 1) * se
        Vfrac = float(macro(X.reshape(-1, N)).mean())
        res[name] = dict(psi_mean=m, ci95=ci.tolist(), raw_mean=raw.mean(), macro_mean=Vfrac,
                         positive=bool(ci[0] > 0), nonpositive=bool(ci[1] <= 0 or ci[0] <= 0 <= ci[1] and m <= 0))
        print(name, {k: (np.round(v, 4) if isinstance(v, float) else v) for k, v in res[name].items()}, flush=True)
    valid = res["parity (pos. control)"]["positive"] and not res["independent_noise (neg. control)"]["positive"]
    res["validation_ok"] = bool(valid)
    res["ising_positive_below_or_at_Tc"] = bool(res["ising_T1.5"]["positive"] or res["ising_Tc2.269"]["positive"])
    json.dump(res, open(f"{out}/part_c_results.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    main(sys.argv[1])
