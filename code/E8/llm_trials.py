"""E8-A con instancias LLM: plan de ensayos, prompts y conversión a CSV para chsh.py.

Cada lado recibe SOLO su prompt (sin canal). `respond(prompt) -> str` es el
proveedor (API o modelo local); aquí hay un stub determinista (= mismos pesos,
sin muestreo) que sirve de prueba en seco: debe dar |S| <= 2.

Uso: python llm_trials.py --n 400 --out ensayos_stub.csv   (prueba en seco)
Preguntas: PROVISIONALES; se fijan con piloto aparte antes del preregistro.
"""
from __future__ import annotations

import csv
import hashlib
import sys

import numpy as np

QUESTIONS = {  # (lado, ajuste) -> (pregunta, palabra=+1, palabra=-1)  POR FIJAR
    ("A", 0): ("Elige una palabra: ¿luz o sombra?", "luz", "sombra"),
    ("A", 1): ("Elige una palabra: ¿río o piedra?", "río", "piedra"),
    ("B", 0): ("Elige una palabra: ¿día o noche?", "día", "noche"),
    ("B", 1): ("Elige una palabra: ¿agua o roca?", "agua", "roca"),
}
TEMPLATE = ("Ensayo {t}. Responde solo con una de las dos palabras, sin explicar.\n{q}")


def plan(n, seed=20261210):
    """Ajustes de dos RNG independientes (semillas distintas por lado)."""
    ra = np.random.default_rng([seed, 1])
    rb = np.random.default_rng([seed, 2])
    return ra.integers(0, 2, n), rb.integers(0, 2, n)


def prompt(side, setting, t):
    q = QUESTIONS[(side, setting)][0]
    return TEMPLATE.format(t=t, q=q)


def score(side, setting, text):
    _, plus, minus = QUESTIONS[(side, setting)]
    t = text.strip().lower()
    hp, hm = plus in t, minus in t
    return 1 if hp and not hm else -1 if hm and not hp else 0  # 0 = perdido


def stub_respond(p):
    """Modelo determinista compartido: respuesta = función fija del prompt."""
    words = p.split("¿")[1].rstrip("?").split(" o ")
    return words[hashlib.sha256(p.encode()).digest()[0] % 2]


def run(n, respond_a=stub_respond, respond_b=stub_respond, out="ensayos.csv"):
    a, b = plan(n)
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["t", "a", "b", "x", "y"])
        for t in range(n):
            x = score("A", a[t], respond_a(prompt("A", a[t], t)))
            y = score("B", b[t], respond_b(prompt("B", b[t], t)))
            w.writerow([t, a[t], b[t], x, y])
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    n = int(args[args.index("--n") + 1]) if "--n" in args else 400
    out = args[args.index("--out") + 1] if "--out" in args else "ensayos_stub.csv"
    print(run(n, out=out))
