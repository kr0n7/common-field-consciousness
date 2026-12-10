"""E8-A: validación del pipeline CHSH con modelos simulados de verdad conocida.

Ejecuta: python simulate.py [--reps R] [--out ../../results/E8]
Escribe validacion.json y validacion.md. Semilla fija => reproducible.
"""
from __future__ import annotations

import json
import math
import sys
from dataclasses import asdict
from pathlib import Path

import numpy as np

from chsh import SIGN, TSIRELSON, analyse, norm_sf

SEED = 20261210
N_COMBO = 2500  # preregistro: ~2.500 ensayos por combinación
# Ángulos (rad) que maximizan S con la convención S = E00 - E01 + E10 + E11
TH_A = np.array([0.0, math.pi / 2])
TH_B = np.array([math.pi / 4, 3 * math.pi / 4])


def settings(n, rng):
    return rng.integers(0, 2, n), rng.integers(0, 2, n)


# ---------- Modelos. Cada uno: (n, rng) -> a, b, x, y ----------

def m_independent(n, rng):
    a, b = settings(n, rng)
    return a, b, rng.choice([-1, 1], n), rng.choice([-1, 1], n)


def _lhv(a, b, rng, flip=0.0):
    """Origen común (variable oculta λ compartida, análogo a pesos compartidos).
    Modelo de Bell con ángulos óptimos: alcanza exactamente S = 2."""
    lam = rng.uniform(0, 2 * math.pi, len(a))
    x = np.where(np.cos(lam - TH_A[a]) >= 0, 1, -1)
    y = np.where(np.cos(lam - TH_B[b]) >= 0, 1, -1)
    if flip:
        x = np.where(rng.random(len(a)) < flip, -x, x)
        y = np.where(rng.random(len(a)) < flip, -y, y)
    return x, y


def m_lhv(n, rng):
    a, b = settings(n, rng)
    return (a, b, *_lhv(a, b, rng))


def m_lhv_noisy(n, rng):
    a, b = settings(n, rng)
    return (a, b, *_lhv(a, b, rng, flip=0.10))


def m_lhv_memory(n, rng):
    """Local con memoria: la estrategia del ensayo t depende de los ajustes previos
    (ambos lados los conocen a posteriori). Ataque típico a tests i.i.d."""
    a, b = settings(n, rng)
    x, y = np.empty(n, int), np.empty(n, int)
    strategies = [(lambda i: 1, lambda j: 1), (lambda i: 1 - 2 * i, lambda j: 1),
                  (lambda i: 1, lambda j: 1 - 2 * j), (lambda i: -1, lambda j: -1)]
    k = 0
    for t in range(n):
        fa, fb = strategies[k]
        x[t], y[t] = fa(a[t]), fb(b[t])
        k = (k + a[t] + 2 * b[t]) % 4
    return a, b, x, y


def _quantum(a, b, rng, v=1.0):
    """Control positivo: correlaciones de un par de Bell (E = v·cos Δ), marginales
    uniformes, sin señalización. Representa el techo físico sin canal."""
    E = v * np.cos(TH_A[a] - TH_B[b])
    x = rng.choice([-1, 1], len(a))
    y = np.where(rng.random(len(a)) < (1 + E) / 2, x, -x)
    return x, y


def m_quantum(n, rng):
    a, b = settings(n, rng)
    return (a, b, *_quantum(a, b, rng))


def m_quantum_s21(n, rng):
    a, b = settings(n, rng)
    return (a, b, *_quantum(a, b, rng, v=2.1 / TSIRELSON))


def m_leak_signaling(n, rng):
    """Fuga ingenua: B ve el ajuste de A y se deja sesgar (como un LLM que lee el
    prompt del otro). Cambia la marginal de B => detectable por no-señalización."""
    a, b = settings(n, rng)
    x, y = _lhv(a, b, rng)
    leak = rng.random(n) < 0.25
    y = np.where(leak, np.where(a == 0, 1, -1), y)
    return a, b, x, y


def m_leak_prbox(n, rng):
    """Fuga óptima: B ve a y x y juega la caja PR una fracción q. Marginales
    intactas: el test de no-señalización NO la ve; solo S (q=1 => S=4)."""
    a, b = settings(n, rng)
    x, y = _lhv(a, b, rng)
    leak = rng.random(n) < 0.5
    y = np.where(leak, x * SIGN[a, b], y)
    return a, b, x, y


def m_leak_outcome(n, rng):
    """B ve solo la respuesta x de A (no su ajuste): sigue siendo local, S <= 2."""
    a, b = settings(n, rng)
    x = rng.choice([-1, 1], n)
    y = np.where(b == 0, x, -x)
    return a, b, x, y


def m_rng_biased(n, rng):
    """Ajustes no independientes (mismo RNG/semilla para ambos lados, sesgo)."""
    a = (rng.random(n) < 0.55).astype(int)
    b = np.where(rng.random(n) < 0.6, a, 1 - a)
    return (a, b, *_lhv(a, b, rng))


def m_superdeterminism(n, rng):
    """La fuente conoce los ajustes antes de generarse (ajustes uniformes e
    independientes en apariencia). Inapreciable en estadística; solo lo evita el diseño."""
    a, b = settings(n, rng)
    x, y = _lhv(a, b, rng)
    y = np.where(rng.random(n) < 0.3, x * SIGN[a, b], y)
    return a, b, x, y


def m_postselection(n, rng):
    """Local, pero se descartan ensayos desfavorables (marcados como perdidos)."""
    a, b = settings(n, rng)
    x, y = _lhv(a, b, rng)
    drop = (x * y != SIGN[a, b]) & (rng.random(n) < 0.3)
    return a, b, np.where(drop, 0, x), np.where(drop, 0, y)


def m_postselection_silent(n, rng):
    """Igual, pero los ensayos descartados desaparecen del fichero."""
    a, b = settings(n, rng)
    x, y = _lhv(a, b, rng)
    keep = ~((x * y != SIGN[a, b]) & (rng.random(n) < 0.3))
    return a[keep], b[keep], x[keep], y[keep]


MODELS = {
    # nombre: (función, S teórico, ¿debe dar S>2?, flag esperado o None)
    "independiente": (m_independent, 0.0, False, None),
    "local_origen_comun": (m_lhv, 2.0, False, None),
    "local_ruido10": (m_lhv_noisy, 2.0 * 0.8 ** 2, False, None),
    "local_memoria": (m_lhv_memory, None, False, None),
    "salida_compartida": (m_leak_outcome, 2.0, False, None),
    "cuantico_tsirelson": (m_quantum, TSIRELSON, True, None),
    "cuantico_S2.1": (m_quantum_s21, 2.1, True, None),
    "fuga_senalizacion": (m_leak_signaling, None, None, "SEÑALIZACIÓN"),
    "fuga_cajaPR": (m_leak_prbox, 3.0, True, None),
    "rng_sesgado": (m_rng_biased, None, None, "AJUSTES_NO_ALEATORIOS"),
    "superdeterminismo": (m_superdeterminism, 2.0 * 0.7 + 4 * 0.3, True, None),
    "postseleccion_marcada": (m_postselection, None, None, "PÉRDIDAS"),
    "postseleccion_silenciosa": (m_postselection_silent, None, None, "PÉRDIDAS"),
}


def run(reps=200, out=Path("../../results/E8")):
    out.mkdir(parents=True, exist_ok=True)
    n = 4 * N_COMBO
    rng = np.random.default_rng(SEED)
    summary = {}
    for name, (fn, s_th, expect_viol, expect_flag) in MODELS.items():
        rep = analyse(*fn(n, rng), n_plan=n, seed=SEED)
        S, z_rej, g_rej, flags, verdicts = [], 0, 0, {}, {}
        for _ in range(reps):
            r = analyse(*fn(n, rng), n_plan=n, boot=False)
            S.append(r.S)
            z_rej += r.p_one_sided < 0.05
            g_rej += r.game["p_value"] < 0.05
            key = r.verdict.split(" (")[0]
            verdicts[key] = verdicts.get(key, 0) + 1
        S = np.array(S)
        summary[name] = {
            "S_teorico": s_th, "S_media": float(S.mean()), "S_sd": float(S.std(ddof=1)),
            "tasa_S>2_z": z_rej / reps, "tasa_S>2_juego": g_rej / reps,
            "veredictos": {k: v / reps for k, v in sorted(verdicts.items())},
            "esperado_violacion": expect_viol, "esperado_flag": expect_flag,
            "ejemplo": asdict(rep),
        }
    summary["_potencia"] = power_curve(rng)
    summary["_meta"] = {"seed": SEED, "n_por_combinacion": N_COMBO, "reps": reps}
    (out / "validacion.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False, default=float))
    (out / "validacion.md").write_text(to_md(summary))
    return summary


def power_curve(rng, reps=1000):
    """Potencia (z y juego) para S verdadero = 2,1 según ensayos por combinación,
    y tasa de error tipo I en la frontera local S = 2."""
    res = {}
    for nc in (500, 1000, 1500, 2000, 2500, 3000, 4000):
        pz = pg = fz = fg = 0
        for _ in range(reps):
            r = analyse(*m_quantum_s21(4 * nc, rng), boot=False)
            pz += r.p_one_sided < 0.05
            pg += r.game["p_value"] < 0.05
            r0 = analyse(*m_lhv(4 * nc, rng), boot=False)
            fz += r0.p_one_sided < 0.05
            fg += r0.game["p_value"] < 0.05
        # analítico: SE con E = v·cos(π/4) en las 4 combinaciones
        e = 2.1 / 4
        se = math.sqrt(4 * (1 - e * e) / nc)
        res[nc] = {"potencia_z": pz / reps, "potencia_juego": pg / reps,
                   "tipoI_z": fz / reps, "tipoI_juego": fg / reps,
                   "potencia_z_analitica": norm_sf(1.645 - 0.1 / se)}
    return res


def to_md(s):
    meta = s["_meta"]
    L = ["# E8-A: validación del pipeline CHSH (simulación)", "",
         f"Semilla {meta['seed']}, {meta['n_por_combinacion']} ensayos por combinación "
         f"({4 * meta['n_por_combinacion']} por réplica), {meta['reps']} réplicas por modelo. "
         "Generado por `code/E8/simulate.py`.", "",
         "| Modelo | S teórico | S medio ± sd | S>2 (z) | S>2 (juego) | Veredicto dominante | Esperado |",
         "|---|---|---|---|---|---|---|"]
    for k, v in s.items():
        if k.startswith("_"):
            continue
        th = "—" if v["S_teorico"] is None else f"{v['S_teorico']:.3f}"
        top = max(v["veredictos"], key=v["veredictos"].get)
        exp = v["esperado_flag"] or ("S>2" if v["esperado_violacion"] else "local")
        L.append(f"| {k} | {th} | {v['S_media']:.3f} ± {v['S_sd']:.3f} | {v['tasa_S>2_z']:.2f} | "
                 f"{v['tasa_S>2_juego']:.2f} | {top} ({v['veredictos'][top]:.0%}) | {exp} |")
    L += ["", "## Potencia para S = 2,1 y error tipo I en S = 2", "",
          "| Ensayos/combinación | Potencia z | Potencia z (analítica) | Potencia juego | Tipo I z | Tipo I juego |",
          "|---|---|---|---|---|---|"]
    for nc, v in s["_potencia"].items():
        L.append(f"| {nc} | {v['potencia_z']:.2f} | {v['potencia_z_analitica']:.2f} | "
                 f"{v['potencia_juego']:.2f} | {v['tipoI_z']:.3f} | {v['tipoI_juego']:.3f} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    a = sys.argv[1:]
    reps = int(a[a.index("--reps") + 1]) if "--reps" in a else 200
    out = Path(a[a.index("--out") + 1]) if "--out" in a else Path(__file__).parent / "../../results/E8"
    s = run(reps, out.resolve())
    print(to_md(s))
