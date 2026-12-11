"""E10 / H10: ignición colectiva en enjambres de agentes LLM.

Cada agente lee una pista privada (débil, favorece A) y los mensajes visibles
de la ronda anterior; devuelve P(B) leyendo los logits del siguiente token.
El agente 0 es la fuente inyectada: publica siempre "B" con confianza fija
(10 niveles). Condiciones de visibilidad:
  limited   pizarra de capacidad k: solo entran los k mensajes de mayor confianza
  unlimited pizarra sin límite: todos los mensajes
  neighbors sin pizarra: solo vecinos en anillo (i-1, i+1)
  limited_random (amendment 2) k random board slots, confidence ignored
Salida: CSV con una fila por (modelo, condición, N, nivel, réplica).
"""
import argparse, csv, json, os, random, time
import numpy as np
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

LEVELS = [55, 60, 65, 70, 75, 80, 85, 90, 95, 100]  # confianza (%) de la señal inyectada

SYSTEM = ("You are one analyst in a team. A file is stored in exactly one of two "
          "vaults, A or B. Decide which vault holds the file.")


def agent_prompt(clue, posts):
    board = "\n".join(posts) if posts else "(no messages)"
    return (f"Your private note: {clue}\n\nMessages from other analysts in the last round:\n"
            f"{board}\n\nWhich vault holds the file? Reply with one letter, A or B.")

CLUES = [
    "the old index slightly suggests vault A.",
    "a colleague once mentioned vault A, but you are not sure.",
    "vault A is where similar files usually go.",
    "your memory weakly points to vault A.",
]


class Scorer:
    def __init__(self, name, threads):
        torch.set_num_threads(threads)
        self.tok = AutoTokenizer.from_pretrained(name)
        self.tok.padding_side = "left"
        if self.tok.pad_token is None:
            self.tok.pad_token = self.tok.eos_token
        self.model = AutoModelForCausalLM.from_pretrained(name, dtype=getattr(torch, os.environ.get("E10_DTYPE", "bfloat16")))
        self.model.eval()
        self.ids = {}
        for L in "AB":
            cands = set()
            for v in (L, " " + L):
                t = self.tok.encode(v, add_special_tokens=False)
                if len(t) == 1:
                    cands.add(t[0])
            self.ids[L] = sorted(cands)
        self.cache = {}

    def render(self, user):
        msgs = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]
        try:
            txt = self.tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
        except Exception:
            msgs = [{"role": "user", "content": SYSTEM + "\n\n" + user}]
            txt = self.tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
        return txt + "Vault"

    @torch.no_grad()
    def p_b(self, users, bs=16):
        out = [None] * len(users)
        todo = sorted({u: i for i, u in enumerate(users) if u not in self.cache}.values(),
                      key=lambda i: len(users[i]))  # sin duplicados; orden por longitud = menos relleno
        for s in range(0, len(todo), bs):
            idx = todo[s:s + bs]
            enc = self.tok([self.render(users[i]) for i in idx], return_tensors="pt", padding=True)
            logits = self.model(**enc).logits[:, -1, :].float()
            lp = torch.log_softmax(logits, -1)
            la = torch.logsumexp(lp[:, self.ids["A"]], -1)
            lb = torch.logsumexp(lp[:, self.ids["B"]], -1)
            pb = torch.sigmoid(lb - la).tolist()
            for i, v in zip(idx, pb):
                self.cache[users[i]] = v
        return [self.cache[u] for u in users]


def fmt(j, choice, conf):
    return f"Analyst {j}: vault {choice} ({conf}% sure)"


def visible(cond, i, posts, N, k, rng):
    """posts: lista (j, choice, conf, texto) de la ronda anterior."""
    others = [p for p in posts if p[0] != i]
    if cond == "neighbors":
        nb = {(i - 1) % N, (i + 1) % N}
        sel = [p for p in others if p[0] in nb]
    elif cond == "unlimited":
        sel = others
    elif cond == "limited_random":  # amendment 2: k board slots drawn at random, ignoring confidence
        sel = [p for p in rng.sample(posts, min(k, len(posts))) if p[0] != i]
    else:  # limited: la pizarra global admite los k de mayor confianza (empates al azar)
        order = sorted(posts, key=lambda p: (-p[2], rng.random()))
        sel = [p for p in order[:k] if p[0] != i]
    sel = sorted(sel, key=lambda p: rng.random())
    return [p[3] for p in sel]


def run_trial(scorer, cond, N, level, R, k, seed):
    rng = random.Random(seed)
    clues = [rng.choice(CLUES) for _ in range(N)]
    # ronda 0: cada agente sin mensajes
    posts = [(0, "B", level, fmt(0, "B", level))]
    choices = {}
    users = [agent_prompt(clues[i], []) for i in range(1, N)]
    pbs = scorer.p_b(users)
    for i, pb in zip(range(1, N), pbs):
        c = "B" if rng.random() < pb else "A"
        conf = int(round(100 * (pb if c == "B" else 1 - pb) / 5) * 5)
        conf = max(50, min(100, conf))
        choices[i] = (c, pb)
        posts.append((i, c, conf, fmt(i, c, conf)))
    for r in range(R):
        users = [agent_prompt(clues[i], visible(cond, i, posts, N, k, rng)) for i in range(1, N)]
        pbs = scorer.p_b(users)
        new = [(0, "B", level, fmt(0, "B", level))]
        for i, pb in zip(range(1, N), pbs):
            c = "B" if rng.random() < pb else "A"
            conf = int(round(100 * (pb if c == "B" else 1 - pb) / 5) * 5)
            conf = max(50, min(100, conf))
            choices[i] = (c, pb)
            new.append((i, c, conf, fmt(i, c, conf)))
        posts = new
    adopt = np.mean([choices[i][0] == "B" for i in range(1, N)])
    mean_pb = np.mean([choices[i][1] for i in range(1, N)])
    return adopt, mean_pb


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--Ns", default="4,8,16")
    ap.add_argument("--conds", default="limited,unlimited,neighbors")
    ap.add_argument("--reps", type=int, default=10)
    ap.add_argument("--R", type=int, default=4)
    ap.add_argument("--k", type=int, default=2)
    ap.add_argument("--threads", type=int, default=4)
    a = ap.parse_args()
    sc = Scorer(a.model, a.threads)
    done = set()
    if os.path.exists(a.out):
        with open(a.out) as f:
            for row in csv.DictReader(f):
                done.add((row["cond"], int(row["N"]), int(row["level"]), int(row["rep"])))
    new = not os.path.exists(a.out)
    f = open(a.out, "a", newline="")
    w = csv.writer(f)
    if new:
        w.writerow(["model", "cond", "N", "level", "rep", "adopt", "mean_pb", "R", "k"])
    t0 = time.time()
    for rep in range(a.reps):
        for N in map(int, a.Ns.split(",")):
            for cond in a.conds.split(","):
                for lv in LEVELS:
                    if (cond, N, lv, rep) in done:
                        continue
                    seed = (rep * 1000003 + N * 1009 + lv * 17 + ["limited", "unlimited", "neighbors", "limited_random"].index(cond))
                    ad, mp = run_trial(sc, cond, N, lv, a.R, a.k, seed)
                    w.writerow([a.model, cond, N, lv, rep, f"{ad:.4f}", f"{mp:.4f}", a.R, a.k])
                    f.flush()
        print(f"rep {rep} done {time.time()-t0:.0f}s cache={len(sc.cache)}", flush=True)


if __name__ == "__main__":
    main()
