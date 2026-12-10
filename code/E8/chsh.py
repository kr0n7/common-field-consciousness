"""Análisis CHSH para E8 (H8). Solo numpy + stdlib.

Formato de datos: una fila por ensayo con columnas
    a, b  : ajuste de cada lado (0 = a / b, 1 = a' / b')
    x, y  : respuesta de cada lado (+1 / -1; 0 = ensayo perdido)
Convención: S = E(a,b) - E(a,b') + E(a',b) + E(a',b')  (término negativo en a=0, b=1).

Uso CLI:  python chsh.py ensayos.csv [--n-plan N] [--seed S]
"""
from __future__ import annotations

import csv
import json
import math
import sys
from dataclasses import dataclass, asdict

import numpy as np

SIGN = np.array([[1, -1], [1, 1]])  # SIGN[a, b]
TSIRELSON = 2 * math.sqrt(2)
P_WIN_LOCAL = 0.75  # máximo clásico del juego CHSH con ajustes uniformes


def norm_sf(z: float) -> float:
    return 0.5 * math.erfc(z / math.sqrt(2))


def chi2_df1_sf(x: float) -> float:
    return math.erfc(math.sqrt(max(x, 0.0) / 2))


def binom_sf(k: int, n: int, p: float) -> float:
    """P(Bin(n,p) >= k), en log-espacio (válido para n ~ 1e5)."""
    if k <= 0:
        return 1.0
    if k > n:
        return 0.0
    i = np.arange(k, n + 1)
    lg = np.vectorize(math.lgamma)
    logs = (math.lgamma(n + 1) - lg(i + 1) - lg(n - i + 1)
            + i * math.log(p) + (n - i) * math.log1p(-p))
    m = logs.max()
    return float(min(1.0, math.exp(m) * np.exp(logs - m).sum()))


def correlators(a, b, x, y):
    """E[a,b], n[a,b] sobre ensayos válidos (x,y != 0)."""
    ok = (x != 0) & (y != 0)
    E = np.zeros((2, 2))
    n = np.zeros((2, 2), dtype=int)
    for i in (0, 1):
        for j in (0, 1):
            m = ok & (a == i) & (b == j)
            n[i, j] = int(m.sum())
            E[i, j] = float((x[m] * y[m]).mean()) if n[i, j] else 0.0
    return E, n


def s_value(E):
    return float((SIGN * E).sum())


def s_se(E, n):
    # +1/n evita SE = 0 con correlaciones deterministas (|E| = 1)
    return float(math.sqrt(sum((1 - E[i, j] ** 2 + 1 / max(n[i, j], 1)) / max(n[i, j], 1)
                               for i in (0, 1) for j in (0, 1))))


def bootstrap_ci(a, b, x, y, reps=2000, alpha=0.05, rng=None):
    """IC percentil estratificado por combinación de ajustes."""
    rng = rng or np.random.default_rng(0)
    ok = (x != 0) & (y != 0)
    prods = [(x * y)[ok & (a == i) & (b == j)] for i in (0, 1) for j in (0, 1)]
    signs = [SIGN[i, j] for i in (0, 1) for j in (0, 1)]
    S = np.zeros(reps)
    for p, s in zip(prods, signs):
        if len(p) == 0:
            continue
        # p toma valores ±1: remuestrear = binomial sobre la cuenta de +1
        k = rng.binomial(len(p), (p == 1).mean(), size=reps)
        S += s * (2 * k / len(p) - 1)
    lo, hi = np.quantile(S, [alpha / 2, 1 - alpha / 2])
    return float(lo), float(hi)


def bayes_factor(S, se, s_max=TSIRELSON, grid=400):
    """BF10 propuesto (prior POR FIJAR en el preregistro):
    H0: S = 2 (frontera local, peor caso); H1: S ~ U(2, s_max). Verosimilitud normal."""
    s = np.linspace(2, s_max, grid)
    ll1 = -0.5 * ((S - s) / se) ** 2
    m = ll1.max()
    log_bf = m + math.log(np.exp(ll1 - m).mean()) + 0.5 * ((S - 2) / se) ** 2
    return float(math.exp(min(log_bf, 700)))


def chsh_game_test(a, b, x, y):
    """Juego CHSH: gana si x*y == SIGN[a,b]. Bajo modelo local con ajustes
    uniformes e independientes P(ganar) <= 3/4 en cada ensayo, aun con memoria
    entre ensayos (supermartingala) => p = P(Bin(n,3/4) >= victorias).
    Ensayos perdidos cuentan como derrota (conservador)."""
    win = (x * y == SIGN[a, b]) & (x != 0) & (y != 0)
    n, k = len(a), int(win.sum())
    return {"n": n, "wins": k, "p_win": k / n if n else 0.0,
            "p_value": binom_sf(k, n, P_WIN_LOCAL)}


def no_signaling(a, b, x, y):
    """Marginales locales independientes del ajuste remoto (z de dos proporciones)."""
    ok = (x != 0) & (y != 0)
    out = {}
    for side, own, other, r in (("A", a, b, x), ("B", b, a, y)):
        for s in (0, 1):
            m0 = ok & (own == s) & (other == 0)
            m1 = ok & (own == s) & (other == 1)
            p0, p1 = (r[m0] == 1).mean(), (r[m1] == 1).mean()
            n0, n1 = m0.sum(), m1.sum()
            pp = (p0 * n0 + p1 * n1) / (n0 + n1)
            se = math.sqrt(max(pp * (1 - pp), 1e-12) * (1 / n0 + 1 / n1))
            z = (p1 - p0) / se
            out[f"{side}{s}"] = {"diff": float(p1 - p0), "z": float(z),
                                 "p": float(2 * norm_sf(abs(z)))}
    p_min = min(v["p"] for v in out.values())
    return {"tests": out, "p_bonferroni": min(1.0, 4 * p_min)}


def settings_check(a, b):
    """Uniformidad de cada RNG e independencia a⊥b (chi² df=1)."""
    n = len(a)
    res = {}
    for name, s in (("a", a), ("b", b)):
        k = s.sum()
        res[f"uniform_{name}"] = chi2_df1_sf((2 * k - n) ** 2 / n)
    t = np.array([[((a == i) & (b == j)).sum() for j in (0, 1)] for i in (0, 1)], float)
    e = t.sum(1, keepdims=True) * t.sum(0, keepdims=True) / n
    res["independent_ab"] = chi2_df1_sf(float(((t - e) ** 2 / e).sum()))
    res["p_bonferroni"] = min(1.0, 3 * min(res.values()))
    return res


def missing_check(a, b, x, y, n_plan=None):
    lost = (x == 0) | (y == 0)
    per = {f"{i}{j}": float(lost[(a == i) & (b == j)].mean()) for i in (0, 1) for j in (0, 1)}
    t = np.array([[(lost & (a == i) & (b == j)).sum(), (~lost & (a == i) & (b == j)).sum()]
                  for i in (0, 1) for j in (0, 1)], float)
    # chi² homogeneidad 4x2 (df=3) vía Wilson-Hilferty -> normal
    if lost.any():
        e = t.sum(1, keepdims=True) * t.sum(0, keepdims=True) / t.sum()
        c = float(((t - e) ** 2 / np.where(e > 0, e, 1)).sum())
        k = 3
        z = ((c / k) ** (1 / 3) - (1 - 2 / (9 * k))) / math.sqrt(2 / (9 * k))
        p = norm_sf(z)
    else:
        p = 1.0
    short = (n_plan - len(a)) if n_plan else 0
    return {"rate": float(lost.mean()), "per_combo": per, "p_homog": float(p),
            "missing_vs_plan": int(short)}


@dataclass
class Report:
    n: int
    E: list
    n_combo: list
    S: float
    se: float
    ci95: tuple
    z_vs_2: float
    p_one_sided: float
    bf10: float
    game: dict
    no_signaling: dict
    settings: dict
    missing: dict
    verdict: str


def analyse(a, b, x, y, n_plan=None, alpha=0.05, alpha_audit=0.01, seed=0, boot=True) -> Report:
    a, b = np.asarray(a, int), np.asarray(b, int)
    x, y = np.asarray(x, int), np.asarray(y, int)
    E, n = correlators(a, b, x, y)
    S = s_value(E)
    se = s_se(E, n)
    ci = bootstrap_ci(a, b, x, y, rng=np.random.default_rng(seed)) if boot else (S - 1.96 * se, S + 1.96 * se)
    z = (S - 2) / se if se > 0 else 0.0
    game = chsh_game_test(a, b, x, y)
    ns = no_signaling(a, b, x, y)
    st = settings_check(a, b)
    ms = missing_check(a, b, x, y, n_plan)
    # Veredicto: auditoría primero; S>2 solo cuenta si el pipeline está limpio.
    flags = []
    # Auditoría con alpha 0,01 (Bonferroni dentro de cada bloque): ~3 % de falsas invalidaciones.
    if ns["p_bonferroni"] < alpha_audit:
        flags.append("SEÑALIZACIÓN")
    if st["p_bonferroni"] < alpha_audit:
        flags.append("AJUSTES_NO_ALEATORIOS")
    if ms["rate"] > 0.05 or ms["p_homog"] < alpha_audit or ms["missing_vs_plan"] > 0:
        flags.append("PÉRDIDAS")
    if S - 1.96 * se > TSIRELSON:
        flags.append("SUPRACUÁNTICO")  # ningún sistema físico sin canal supera 2√2
    violation = game["p_value"] < alpha and norm_sf(z) < alpha
    if flags:
        verdict = "FUGA/INVÁLIDO: " + ",".join(flags) + (" (S>2 no interpretable)" if violation else "")
    elif violation:
        verdict = "S>2 con pipeline limpio"
    else:
        verdict = "compatible con modelo local (|S|<=2)"
    return Report(len(a), E.round(4).tolist(), n.tolist(), S, se, ci, z, norm_sf(z),
                  bayes_factor(S, se), game, ns, st, ms, verdict)


def load_csv(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    return [np.array([int(r[c]) for r in rows]) for c in ("a", "b", "x", "y")]


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    n_plan = int(args[args.index("--n-plan") + 1]) if "--n-plan" in args else None
    seed = int(args[args.index("--seed") + 1]) if "--seed" in args else 0
    rep = analyse(*load_csv(args[0]), n_plan=n_plan, seed=seed)
    print(json.dumps(asdict(rep), indent=2, ensure_ascii=False))
