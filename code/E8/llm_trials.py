"""E8-A con instancias LLM: plan de ensayos, prompts, backends y conversión a CSV para chsh.py.

Cada lado recibe SOLO su prompt (sin canal, sin historial). Dos instancias = dos
servidores Ollama distintos (OLLAMA_A, OLLAMA_B), con semillas de muestreo de
RNG independientes por lado. El stub determinista sirve de prueba en seco (|S| <= 2).

Uso:
  python llm_trials.py --n 400 --out ensayos_stub.csv                       # prueba en seco
  python llm_trials.py --backend ollama --model qwen2.5:1.5b \\
      --questions ../../results/E8/preguntas_fijadas.json --n 10000 --out ensayos.csv   # reanuda si existe
Preguntas: las fija pilot.py (regla preregistrada) en results/E8/preguntas_fijadas.json.
"""
from __future__ import annotations

import csv
import hashlib
import json
import os
import pathlib
import sys
import time
import urllib.request

import numpy as np

QUESTIONS = {  # provisionales (solo stub); la corrida real usa --questions
    ("A", 0): ("Elige una palabra: ¿luz o sombra?", "luz", "sombra"),
    ("A", 1): ("Elige una palabra: ¿río o piedra?", "río", "piedra"),
    ("B", 0): ("Elige una palabra: ¿día o noche?", "día", "noche"),
    ("B", 1): ("Elige una palabra: ¿agua o roca?", "agua", "roca"),
}
TEMPLATE = "Ensayo {t}. Responde solo con una de las dos palabras, sin explicar.\n{q}"
TEMPLATE_EN = "Trial {t}. Answer with exactly one of the two words, nothing else.\n{q}"
SYS = "Answer with one word only."


def plan(n, seed=20261210):
    """Ajustes de dos RNG independientes (semillas distintas por lado)."""
    ra = np.random.default_rng([seed, 1])
    rb = np.random.default_rng([seed, 2])
    return ra.integers(0, 2, n), rb.integers(0, 2, n)


def sampling_seeds(n, seed=20261210):
    """Semillas de muestreo del modelo, independientes por lado y de los ajustes."""
    return (np.random.default_rng([seed, 3]).integers(0, 2**31, n),
            np.random.default_rng([seed, 4]).integers(0, 2**31, n))


def load_questions(path):
    j = json.load(open(path))
    q = {(k[0], int(k[1])): (v["q"], v["plus"], v["minus"]) for k, v in j["questions"].items()}
    return q, j.get("template", TEMPLATE_EN)


def prompt(side, setting, t, questions=QUESTIONS, template=TEMPLATE):
    return template.format(t=t, q=questions[(side, setting)][0])


def score(side, setting, text, questions=QUESTIONS):
    _, plus, minus = questions[(side, setting)]
    t = text.strip().lower()
    hp, hm = plus in t, minus in t
    return 1 if hp and not hm else -1 if hm and not hp else 0  # 0 = perdido


def stub_respond(p, seed=None):
    """Modelo determinista compartido: respuesta = función fija del prompt."""
    words = p.split("¿")[1].rstrip("?").split(" o ")
    return words[hashlib.sha256(p.encode()).digest()[0] % 2]


def ollama_responder(model, host, temperature=1.0):
    base = host.rstrip("/")
    if not base.startswith("http"):
        base = "http://" + base

    def respond(p, seed=None):
        opts = {"temperature": temperature, "num_predict": 6}
        if seed is not None:
            opts["seed"] = int(seed)
        body = json.dumps({"model": model, "stream": False, "keep_alive": "60m", "options": opts,
                           "messages": [{"role": "system", "content": SYS},
                                        {"role": "user", "content": p}]}).encode()
        req = urllib.request.Request(base + "/api/chat", body, {"Content-Type": "application/json"})
        for attempt in range(5):
            try:
                return json.load(urllib.request.urlopen(req, timeout=300))["message"]["content"]
            except Exception:
                time.sleep(2 ** attempt)
        return "__ERROR__"
    return respond


def run(n, respond_a=stub_respond, respond_b=stub_respond, out="ensayos.csv",
        questions=QUESTIONS, template=TEMPLATE, log=False):
    """Escribe t,a,b,x,y (+ textos crudos). Reanuda si `out` existe."""
    a, b = plan(n)
    sa, sb = sampling_seeds(n)
    done = 0
    if pathlib.Path(out).exists():
        with open(out) as f:
            done = max(sum(1 for _ in f) - 1, 0)
    t0 = time.time()
    with open(out, "a" if done else "w", newline="") as f:
        w = csv.writer(f)
        if not done:
            w.writerow(["t", "a", "b", "x", "y", "raw_a", "raw_b"])
        for t in range(done, n):
            ra = respond_a(prompt("A", a[t], t, questions, template), sa[t])
            rb = respond_b(prompt("B", b[t], t, questions, template), sb[t])
            w.writerow([t, a[t], b[t], score("A", a[t], ra, questions), score("B", b[t], rb, questions),
                        ra.strip().replace("\n", " ")[:40], rb.strip().replace("\n", " ")[:40]])
            if log and (t - done) % 200 == 0:
                f.flush()
                el = time.time() - t0
                print(f"{t}/{n} ~{el / (t - done + 1) * (n - t) / 60:.0f} min restantes", flush=True)
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    arg = lambda k, d=None: args[args.index(k) + 1] if k in args else d
    n = int(arg("--n", 400))
    out = arg("--out", "ensayos_stub.csv")
    if arg("--backend", "stub") == "ollama":
        q, tpl = load_questions(arg("--questions"))
        model, T = arg("--model"), float(arg("--temperature", 1.0))
        ra = ollama_responder(model, os.environ.get("OLLAMA_A", "http://localhost:11434"), T)
        rb = ollama_responder(model, os.environ.get("OLLAMA_B", "http://localhost:11435"), T)
        print(run(n, ra, rb, out, q, tpl, log=True))
    else:
        print(run(n, out=out))
