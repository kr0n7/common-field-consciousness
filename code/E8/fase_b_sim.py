"""E8-B (humans) without participants: realistic simulation, audit and power analysis.

Simulated design: P pairs × T trials; each trial, local setting per side, ±1 answer within a
fixed window; if there is no answer in time ("lapse") the preregistered policy applies:
  - "derrota" (loss): the trial counts as lost (x = 0), current rule of the preregistration.
  - "moneda" (coin): the client uses a local coin generated at the start of the trial (still a
    local strategy => the 3/4 bound holds) and marks the trial as a lapse.
Primary: CHSH game aggregated over all pairs, p = P(Bin(N, 3/4) >= wins).

Usage: python fase_b_sim.py [--reps 500] [--out ../../results/E8/faseB]
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

from chsh import SIGN, TSIRELSON, analyse, binom_sf, norm_sf

SEED = 20261211
Z95 = 1.6448536269514722


def p_win_from_S(S):
    return 0.5 + S / 8


# ---------------- Generators for one pair (T trials) ----------------
# Each one returns a, b, x, y (x,y in ±1, no lapses); lapses are applied afterwards.

def pair_bias(T, rng):
    """Humans without a strategy: own response bias per question (Beta), local."""
    a, b = rng.integers(0, 2, T), rng.integers(0, 2, T)
    pa, pb = rng.beta(4, 4, 2), rng.beta(4, 4, 2)
    x = np.where(rng.random(T) < pa[a], 1, -1)
    y = np.where(rng.random(T) < pb[b], 1, -1)
    return a, b, x, y


def pair_alternation(T, rng):
    """Human sequential dependence: tendency to alternate answers (local, with memory)."""
    a, b = rng.integers(0, 2, T), rng.integers(0, 2, T)
    x, y = np.empty(T, int), np.empty(T, int)
    x[0], y[0] = rng.choice([-1, 1], 2)
    for t in range(1, T):
        x[t] = -x[t - 1] if rng.random() < 0.6 else x[t - 1]
        y[t] = -y[t - 1] if rng.random() < 0.6 else y[t - 1]
    return a, b, x, y


def pair_pact(T, rng, err=0.0):
    """Pair that knows the game and agrees on the optimal local strategy (always +1, 75 %),
    with execution errors `err` per side. err=0 is the exact boundary S = 2."""
    a, b = rng.integers(0, 2, T), rng.integers(0, 2, T)
    x = np.where(rng.random(T) < err, -1, 1)
    y = np.where(rng.random(T) < err, -1, 1)
    return a, b, x, y


def pair_feedback_memory(T, rng):
    """With trial-by-trial feedback (both know previous a, b, x, y): rotates among the 4
    optimal deterministic strategies according to the history. Local with memory: S ≈ 2."""
    a, b = rng.integers(0, 2, T), rng.integers(0, 2, T)
    strat = [(lambda i: 1, lambda j: 1), (lambda i: 1 - 2 * i, lambda j: 1),
             (lambda i: 1, lambda j: 1 - 2 * j), (lambda i: -1, lambda j: -1)]
    x, y = np.empty(T, int), np.empty(T, int)
    k = 0
    for t in range(T):
        fa, fb = strat[k]
        x[t], y[t] = fa(a[t]), fb(b[t])
        k = (k + a[t] + 2 * b[t] + (x[t] * y[t] == SIGN[a[t], b[t]])) % 4
    return a, b, x, y


def pair_effect(T, rng, S=2.1):
    """Hypothetical effect: Bell-type correlations of strength S, uniform marginals."""
    a, b = rng.integers(0, 2, T), rng.integers(0, 2, T)
    th_a, th_b = np.array([0, math.pi / 2]), np.array([math.pi / 4, 3 * math.pi / 4])
    E = (S / TSIRELSON) * np.cos(th_a[a] - th_b[b])
    x = rng.choice([-1, 1], T)
    y = np.where(rng.random(T) < (1 + E) / 2, x, -x)
    return a, b, x, y


def pair_leak_call(T, rng, frac=0.3):
    """Conventional leak: the pair communicates (call, messages) and B biases its answer
    towards A's setting in a fraction of trials. It changes B's marginal."""
    a, b, x, y = pair_pact(T, rng, err=0.05)
    leak = rng.random(T) < frac
    y = np.where(leak, np.where(a == 0, 1, -1), y)
    return a, b, x, y


def pair_leak_pr(T, rng, frac=0.3):
    """Optimal leak: B knows a and x in time and plays the PR box in a fraction of trials.
    Invisible to no-signalling: only design (timestamps) or S > 2√2 detect it."""
    a, b = rng.integers(0, 2, T), rng.integers(0, 2, T)
    x = rng.choice([-1, 1], T)
    y = x.copy()  # base local strategy: same as A (75 %)
    leak = rng.random(T) < frac
    y = np.where(leak, x * SIGN[a, b], y)
    return a, b, x, y


def apply_lapses(a, b, x, y, rng, L, policy, fatigue=True):
    """Lapses with mean rate L (increasing over the session if `fatigue`). Independent of the
    remote setting. Returns x, y and lapse masks per side."""
    T = len(a)
    ramp = np.linspace(0.5, 1.5, T) if fatigue else np.ones(T)
    la = rng.random(T) < L * ramp
    lb = rng.random(T) < L * ramp
    if policy == "derrota":
        x, y = np.where(la, 0, x), np.where(lb, 0, y)
    else:  # local coin, drawn at the start of the trial
        x = np.where(la, rng.choice([-1, 1], T), x)
        y = np.where(lb, rng.choice([-1, 1], T), y)
    return x, y, la, lb


def study(gen, P, T, rng, L=0.0, policy="moneda", **kw):
    cols = [[], [], [], [], []]
    lap = []
    for p in range(P):
        a, b, x, y = gen(T, rng, **kw)
        x, y, la, lb = apply_lapses(a, b, x, y, rng, L, policy)
        for c, v in zip(cols, (a, b, x, y, np.full(T, p))):
            c.append(v)
        lap.append(la | lb)
    a, b, x, y, pid = (np.concatenate(c) for c in cols)
    return a, b, x, y, pid, np.concatenate(lap)


def lapse_audit(a, b, lapse_a, lapse_b, alpha=0.01):
    """Each side's lapses must not depend on the remote setting (two-proportion z)."""
    ps = []
    for lap, other in ((lapse_a, b), (lapse_b, a)):
        n0, n1 = (other == 0).sum(), (other == 1).sum()
        p0, p1 = lap[other == 0].mean(), lap[other == 1].mean()
        pp = (p0 * n0 + p1 * n1) / (n0 + n1)
        se = math.sqrt(max(pp * (1 - pp), 1e-12) * (1 / n0 + 1 / n1))
        ps.append(2 * norm_sf(abs((p1 - p0) / se)))
    return min(1.0, 2 * min(ps))


# ---------------- Analytical power (normal approx. of the binomial test) ----------------

def power_analytic(N, p1, p0=0.75, alpha=0.05):
    if N <= 0:
        return 0.0
    s0, s1 = math.sqrt(p0 * (1 - p0)), math.sqrt(p1 * (1 - p1))
    crit = p0 + Z95 * s0 / math.sqrt(N)
    return float(norm_sf((crit - p1) / (s1 / math.sqrt(N))))


def n_needed(p1, power=0.8, p0=0.75):
    if p1 <= p0:
        return math.inf
    s0, s1 = math.sqrt(p0 * (1 - p0)), math.sqrt(p1 * (1 - p1))
    zb = {0.8: 0.8416212335729143, 0.9: 1.2815515655446004}[power]
    return math.ceil(((Z95 * s0 + zb * s1) / (p1 - p0)) ** 2)


def p_eff(S, L, policy, f=1.0):
    """Mean P(win): fraction f of pairs with effect S, the rest at the local boundary (3/4)."""
    pw = f * p_win_from_S(S) + (1 - f) * 0.75
    lapse_win = 0.0 if policy == "derrota" else 0.5
    q = 1 - (1 - L) ** 2  # trial with a lapse on some side
    # with coin: if there is a lapse on one side, the win is 1/2 (independent coin)
    return (1 - q) * pw + q * lapse_win


def run(reps=500, out=Path("../../results/E8/faseB")):
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    res = {"_meta": {"seed": SEED, "reps": reps}}

    # 1) Null models and leaks with a realistic human design: P=25 pairs × T=400 trials.
    P, T = 25, 400
    models = {
        "sesgo_individual": (pair_bias, {}, "local"),
        "alternancia": (pair_alternation, {}, "local"),
        "pacto_optimo_sin_error": (pair_pact, {"err": 0.0}, "local (frontera)"),
        "pacto_optimo_err5": (pair_pact, {"err": 0.05}, "local"),
        "feedback_memoria": (pair_feedback_memory, {}, "local"),
        "efecto_S2.1": (pair_effect, {"S": 2.1}, "S>2"),
        "efecto_S2.2": (pair_effect, {"S": 2.2}, "S>2"),
        "fuga_llamada": (pair_leak_call, {}, "SEÑALIZACIÓN"),
        "fuga_PR_30": (pair_leak_pr, {}, "S>2 (invisible: solo diseño)"),
    }
    tab = {}
    for name, (gen, kw, exp) in models.items():
        for L, pol in ((0.0, "moneda"), (0.02, "moneda"), (0.02, "derrota")):
            rej, ver, Ss, lap_flags = 0, {}, [], 0
            for _ in range(reps):
                a, b, x, y, pid, lap = study(gen, P, T, rng, L=L, policy=pol, **kw)
                r = analyse(a, b, x, y, n_plan=P * T, boot=False)
                rej += r.game["p_value"] < 0.05
                k = r.verdict.split(" (")[0]
                ver[k] = ver.get(k, 0) + 1
                Ss.append(r.S)
            top = max(ver, key=ver.get)
            tab[f"{name}|L={L}|{pol}"] = {"esperado": exp, "S_media": float(np.mean(Ss)),
                                          "rechazo_juego": rej / reps, "veredicto": top,
                                          "frac_veredicto": ver[top] / reps}
    res["modelos"] = tab

    # 2) Analytical power: total trials needed (power 0.8 and 0.9).
    grid = {}
    for S in (2.05, 2.1, 2.2, 2.4):
        for f in (1.0, 0.5, 0.2):
            for L in (0.0, 0.01, 0.02, 0.05):
                for pol in ("moneda", "derrota"):
                    p1 = p_eff(S, L, pol, f)
                    grid[f"S={S}|f={f}|L={L}|{pol}"] = {
                        "p_win": round(p1, 5), "N_0.8": n_needed(p1, 0.8), "N_0.9": n_needed(p1, 0.9)}
    res["N_necesario"] = grid

    # 3) Monte Carlo check of the analytical power in the proposed design.
    mc = {}
    for (S, f, L, pol, P_, T_) in ((2.1, 1.0, 0.0, "moneda", 25, 400), (2.1, 1.0, 0.01, "moneda", 30, 400),
                                    (2.1, 1.0, 0.02, "derrota", 25, 400), (2.2, 0.5, 0.01, "moneda", 25, 400),
                                    (2.0, 1.0, 0.0, "moneda", 25, 400)):
        k = 0
        for _ in range(reps):
            gen_kw = {"S": S}
            # heterogeneity: fraction f of pairs with effect, the rest at the local boundary
            cols = []
            for p in range(P_):
                g, kw = (pair_effect, gen_kw) if rng.random() < f else (pair_pact, {"err": 0.0})
                a, b, x, y = g(T_, rng, **kw)
                x, y, _, _ = apply_lapses(a, b, x, y, rng, L, pol)
                cols.append((a, b, x, y))
            a, b, x, y = (np.concatenate([c[i] for c in cols]) for i in range(4))
            win = ((x * y == SIGN[a, b]) & (x != 0) & (y != 0)).sum()
            k += binom_sf(int(win), len(a), 0.75) < 0.05
        N = P_ * T_
        mc[f"S={S}|f={f}|L={L}|{pol}|{P_}x{T_}"] = {
            "potencia_MC": k / reps, "potencia_analitica": round(power_analytic(N, p_eff(S, L, pol, f)), 3)}
    res["verificacion_MC"] = mc
    (out / "potencia.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float))
    (out / "potencia.md").write_text(to_md(res))
    return res


def fmt_n(v):
    return "∞" if v == math.inf else f"{v:,}".replace(",", ".")


def to_md(r):
    L = ["# E8-B (humanos): simulación, auditoría y potencia sin participantes", "",
         f"Generado por `code/E8/fase_b_sim.py` (semilla {r['_meta']['seed']}, {r['_meta']['reps']} réplicas).", "",
         "## 1. Modelos humanos de verdad conocida (25 parejas × 400 ensayos = 10.000)", "",
         "| Modelo | Lapsos | Política | S medio | Rechazo juego (α 0,05) | Veredicto dominante | Esperado |",
         "|---|---|---|---|---|---|---|"]
    for k, v in r["modelos"].items():
        name, lap, pol = k.split("|")
        L.append(f"| {name} | {lap[2:]} | {pol} | {v['S_media']:.3f} | {v['rechazo_juego']:.3f} | "
                 f"{v['veredicto']} ({v['frac_veredicto']:.0%}) | {v['esperado']} |")
    L += ["", "## 2. Ensayos totales necesarios (test del juego, unilateral α 0,05)", "",
          "f = fracción de parejas con efecto (resto en la frontera local); L = tasa de lapso por lado.", "",
          "| S | f | L | Política | P(ganar) | N (potencia 0,8) | N (0,9) |", "|---|---|---|---|---|---|---|"]
    for k, v in r["N_necesario"].items():
        S, f, lp, pol = (s.split("=")[-1] for s in k.split("|"))
        L.append(f"| {S} | {f} | {lp} | {pol} | {v['p_win']:.4f} | {fmt_n(v['N_0.8'])} | {fmt_n(v['N_0.9'])} |")
    L += ["", "## 3. Comprobación Monte Carlo de la potencia analítica", "",
          "| Escenario | Potencia MC | Analítica |", "|---|---|---|"]
    for k, v in r["verificacion_MC"].items():
        L.append(f"| {k.replace('|', ' · ')} | {v['potencia_MC']:.3f} | {v['potencia_analitica']:.3f} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    a = sys.argv[1:]
    reps = int(a[a.index("--reps") + 1]) if "--reps" in a else 500
    out = Path(a[a.index("--out") + 1]) if "--out" in a else Path(__file__).parent / "../../results/E8/faseB"
    print(to_md(run(reps, out.resolve())))
