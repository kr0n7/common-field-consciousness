"""F8: no-signalling / common-cause bound on correlators and CHSH with fixed marginals (docs/12, task F8).

Binary outcomes x, y in {-1, +1}; settings a, b in {0, 1}; CHSH convention of code/E8/chsh.py:
S = E00 - E01 + E10 + E11.
Analytic route (Frechet-Hoeffding, proved in formal/CFC/Basic.lean section 10):
    -1 + |alpha_a + beta_b| <= E_ab <= 1 - |alpha_a - beta_b|
Exact route: linear programme over the local polytope (mixtures of the 16 deterministic strategies)
with the four marginals fixed.
  python fixed_marginals.py --csv ../../results/E8/ensayos_llm.csv --out ../../results/F8/bound_E8A.json
  python fixed_marginals.py --selftest
"""
import argparse, itertools, json
import numpy as np
from scipy.optimize import linprog

SIGN = {(0, 0): 1, (0, 1): -1, (1, 0): 1, (1, 1): 1}
STRATS = list(itertools.product([-1, 1], repeat=4))  # (A0, A1, B0, B1)


def fh(al, be):
    return -1 + abs(al + be), 1 - abs(al - be)


def fh_S(alpha, beta):
    lo = hi = 0.0
    for (i, j), s in SIGN.items():
        l, u = fh(alpha[i], beta[j])
        lo += s * (l if s > 0 else u)
        hi += s * (u if s > 0 else l)
    return lo, hi


def lp_S(alpha, beta):
    c = np.array([sum(s * st[i] * st[2 + j] for (i, j), s in SIGN.items()) for st in STRATS], float)
    Aeq = [np.ones(16)] + [np.array([st[k] for st in STRATS], float) for k in range(4)]
    beq = [1.0, alpha[0], alpha[1], beta[0], beta[1]]
    out = []
    for sgn in (1, -1):
        r = linprog(sgn * c, A_eq=np.array(Aeq), b_eq=beq, bounds=[(0, 1)] * 16, method="highs")
        if r.status != 0:
            return None
        out.append(sgn * r.fun)
    return out[0], out[1]  # min, max


def correlator_lp(alpha, beta, i, j):
    c = np.array([st[i] * st[2 + j] for st in STRATS], float)
    Aeq = [np.ones(16)] + [np.array([st[k] for st in STRATS], float) for k in range(4)]
    beq = [1.0, alpha[0], alpha[1], beta[0], beta[1]]
    lo = linprog(c, A_eq=np.array(Aeq), b_eq=beq, bounds=[(0, 1)] * 16, method="highs").fun
    hi = -linprog(-c, A_eq=np.array(Aeq), b_eq=beq, bounds=[(0, 1)] * 16, method="highs").fun
    return lo, hi


def analyse(a, b, x, y):
    ok = (x != 0) & (y != 0)
    a, b, x, y = a[ok], b[ok], x[ok], y[ok]
    alpha = [float(x[a == i].mean()) for i in (0, 1)]
    beta = [float(y[b == j].mean()) for j in (0, 1)]
    E = {(i, j): float((x * y)[(a == i) & (b == j)].mean()) for i in (0, 1) for j in (0, 1)}
    S = sum(s * E[k] for k, s in SIGN.items())
    R = dict(n=int(ok.sum()), alpha=alpha, beta=beta, E={f"{i}{j}": v for (i, j), v in E.items()}, S=S)
    R["fh_correlators"] = {f"{i}{j}": list(fh(alpha[i], beta[j])) for i in (0, 1) for j in (0, 1)}
    R["lp_correlators"] = {f"{i}{j}": list(correlator_lp(alpha, beta, i, j)) for i in (0, 1) for j in (0, 1)}
    R["fh_S"] = list(fh_S(alpha, beta))
    R["fh_S_capped"] = [max(-2.0, R["fh_S"][0]), min(2.0, R["fh_S"][1])]
    R["lp_S"] = list(lp_S(alpha, beta))
    R["inside_correlators"] = all(R["fh_correlators"][k][0] - 1e-12 <= v <= R["fh_correlators"][k][1] + 1e-12
                                  for k, v in R["E"].items())
    R["inside_S"] = bool(R["lp_S"][0] - 1e-12 <= S <= R["lp_S"][1] + 1e-12)
    # robustness: marginals conditional on the remote setting (finite-sample signalling)
    cond = []
    for j in (0, 1):
        for i in (0, 1):
            al = [float(x[(a == k) & (b == j)].mean()) for k in (0, 1)]
            be = [float(y[(b == k) & (a == i)].mean()) for k in (0, 1)]
            cond.append(lp_S(al, be))
    R["lp_S_conditional_marginals_range"] = [min(c[0] for c in cond), max(c[1] for c in cond)]
    return R


def selftest():
    # 1) unbiased marginals: LP and FH give the usual |S| <= 2
    assert np.allclose(lp_S([0, 0], [0, 0]), (-2, 2))
    # 2) deterministic marginals: S fixed
    lo, hi = lp_S([1, 1], [1, -1]); assert abs(lo - hi) < 1e-9 and abs(hi - (1 + 1 + 1 - 1)) < 1e-9
    # 3) FH correlator bounds are attained by the LP for every random marginal set
    rng = np.random.default_rng(0)
    for _ in range(200):
        al, be = rng.uniform(-1, 1, 2), rng.uniform(-1, 1, 2)
        for i in (0, 1):
            for j in (0, 1):
                assert np.allclose(correlator_lp(al, be, i, j), fh(al[i], be[j]), atol=1e-8)
        lo, hi = lp_S(al, be)
        flo, fhi = fh_S(al, be)
        assert flo - 1e-8 <= lo and hi <= fhi + 1e-8 and -2 - 1e-8 <= lo and hi <= 2 + 1e-8
    # 4) simulated local data lie inside
    n = 20000; lam = rng.uniform(-1, 1, n); a = rng.integers(0, 2, n); b = rng.integers(0, 2, n)
    x = np.where(np.sign(lam + 0.3 * a - 0.1) >= 0, 1, -1); y = np.where(np.sign(lam - 0.2 * b) >= 0, 1, -1)
    R = analyse(a, b, x, y); assert R["inside_S"] or abs(R["S"] - R["lp_S"][1]) < 0.05
    print("F8 selftest passed")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv"); ap.add_argument("--out"); ap.add_argument("--selftest", action="store_true")
    a_ = ap.parse_args()
    if a_.selftest:
        selftest()
    else:
        d = np.genfromtxt(a_.csv, delimiter=",", names=True, dtype=None, encoding="utf-8")
        R = analyse(np.asarray(d["a"], int), np.asarray(d["b"], int), np.asarray(d["x"], int), np.asarray(d["y"], int))
        json.dump(R, open(a_.out, "w"), indent=1)
        print(json.dumps(R, indent=1))
