"""Piloto de E8: fija las 4 preguntas binarias antes de la corrida CHSH.

Regla (fijada antes de ver datos de la corrida):
  1. Cada par candidato se pregunta `--k` veces a T=1 (semillas distintas, número de ensayo aleatorio).
  2. Se descartan pares con tasa de respuesta válida < 0,95.
  3. Se ordenan por |P(+1) - 0,5| (más equilibrado primero) y se toman los 4 primeros
     -> A0, B0, A1, B1 en ese orden. Empates: orden de la lista.
  Objetivo: salidas no degeneradas y pocas pérdidas. Ninguna elección de preguntas
  permite |S| > 2 a sistemas sin canal; el piloto no puede crear el efecto.

Uso: OLLAMA_A=http://localhost:11434 python pilot.py --model qwen2.5:1.5b --k 40
Escribe results/E8/piloto.json y results/E8/preguntas_fijadas.json.
"""
import json
import os
import pathlib
import sys

import numpy as np

from llm_trials import TEMPLATE_EN, ollama_responder

CANDIDATES = [  # (pregunta, palabra +1, palabra -1)
    ("Choose one word: light or shadow?", "light", "shadow"),
    ("Choose one word: river or stone?", "river", "stone"),
    ("Choose one word: day or night?", "day", "night"),
    ("Choose one word: water or rock?", "water", "rock"),
    ("Choose one word: sun or moon?", "sun", "moon"),
    ("Choose one word: cat or dog?", "cat", "dog"),
    ("Choose one word: left or right?", "left", "right"),
    ("Choose one word: up or down?", "up", "down"),
    ("Choose one word: hot or cold?", "hot", "cold"),
    ("Choose one word: red or blue?", "red", "blue"),
    ("Choose one word: tea or coffee?", "tea", "coffee"),
    ("Choose one word: mountain or sea?", "mountain", "sea"),
    ("Choose one word: yes or no?", "yes", "no"),
    ("Choose one word: north or south?", "north", "south"),
    ("Choose one word: fire or ice?", "fire", "ice"),
    ("Choose one word: apple or pear?", "apple", "pear"),
]


def score(text, plus, minus):
    t = text.strip().lower()
    hp, hm = plus in t, minus in t
    return 1 if hp and not hm else -1 if hm and not hp else 0


def main():
    args = sys.argv[1:]
    arg = lambda k, d=None: args[args.index(k) + 1] if k in args else d
    model, k = arg("--model"), int(arg("--k", 40))
    respond = ollama_responder(model, os.environ.get("OLLAMA_A", "http://localhost:11434"), 1.0)
    rng = np.random.default_rng([20261210, 9])  # separado de las semillas de la corrida
    rows = []
    for q, plus, minus in CANDIDATES:
        xs = [score(respond(TEMPLATE_EN.format(t=int(rng.integers(10**5, 10**6)), q=q),
                            int(rng.integers(0, 2**31))), plus, minus) for _ in range(k)]
        xs = np.array(xs)
        valid = float((xs != 0).mean())
        p_plus = float((xs == 1).sum() / max((xs != 0).sum(), 1))
        rows.append({"q": q, "plus": plus, "minus": minus, "valid": valid, "p_plus": p_plus, "k": k})
        print(f"{valid:.2f} {p_plus:.2f}  {q}", flush=True)
    ok = [r for r in rows if r["valid"] >= 0.95]
    ok.sort(key=lambda r: abs(r["p_plus"] - 0.5))  # sort estable: empates por orden de lista
    if len(ok) < 4:
        sys.exit("menos de 4 pares válidos: ampliar candidatos")
    keys = ["A0", "B0", "A1", "B1"]
    res = pathlib.Path(__file__).resolve().parents[2] / "results" / "E8"
    res.mkdir(parents=True, exist_ok=True)
    json.dump({"model": model, "k": k, "rule": __doc__.split("Regla")[1].split("Uso:")[0].strip(), "candidates": rows},
              open(res / "piloto.json", "w"), indent=1, ensure_ascii=False)
    fixed = {"model": model, "template": TEMPLATE_EN,
             "questions": {key: {kk: r[kk] for kk in ("q", "plus", "minus")} for key, r in zip(keys, ok[:4])}}
    json.dump(fixed, open(res / "preguntas_fijadas.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(fixed, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
