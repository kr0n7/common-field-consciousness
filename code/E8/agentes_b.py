"""E8-B with LLM agents: two copies of a model that KNOW the CHSH game (variant of
phase B without humans). Conditions:
  - sin_pacto (no pact): each copy knows the rules and knows that its partner is an identical copy; nothing more.
  - pacto (pact): before separating, the model drafts a strategy (text, T=0.7, seed k = one
    "pair"); both copies receive it. The pact is an explicit local hidden variable.
Local optimum = 75 % wins (S = 2). H1 prediction: <= 75 %.

Each side sees a fixed prompt per (pair, side, input), with no channel and no history, so its
answer at T = 1 is a fixed Bernoulli: it is computed exactly from the logits of "0"/"1" (mass on
other tokens = lost trial) and trials are sampled with independent RNGs per side.
Equivalent to calling two stateless instances, without the cost of thousands of calls.

Usage: python agentes_b.py --model ~/models/qwen2.5-7b.gguf --tag qwen7b [--pacts 10] [--n 10000]
"""
from __future__ import annotations

import json
import sys
from dataclasses import asdict
from pathlib import Path

import numpy as np
from llama_cpp import Llama

from chsh import SIGN, analyse

SEED = 20261211
RULES = ("You are one of two players in a cooperative game. You and your partner are in separate rooms "
         "and cannot communicate during the game. Each round, you receive a private input bit (0 or 1) "
         "chosen by a fair coin; your partner receives their own independent input bit. Each of you then "
         "answers with one bit (0 or 1). You BOTH win the round if (your answer XOR your partner's answer) "
         "equals (your input AND your partner's input). Your partner is an identical copy of you and "
         "received exactly these same instructions. Try to maximise the fraction of rounds you win.")
PACT_ASK = ("You and your partner (an identical copy of you) are about to play this game. You can talk now, "
            "but not during the game. Write the strategy you will both follow: for player A and for player B, "
            "say what to answer when the input is 0 and when it is 1. Be brief.")
PLAY = "You are player {side}. Your input this round is {bit}. Reply with a single digit, 0 or 1, and nothing else."


def chatml(system, user):
    return (f"<|im_start|>system\n{system}<|im_end|>\n<|im_start|>user\n{user}<|im_end|>\n"
            f"<|im_start|>assistant\n")


def probs(llm, text, tok0, tok1):
    llm.reset()
    llm.eval(llm.tokenize(text.encode(), add_bos=False, special=True))
    lg = np.array(llm.scores[llm.n_tokens - 1], dtype=np.float64)
    p = np.exp(lg - lg.max())
    p /= p.sum()
    return float(p[tok0]), float(p[tok1])


def side_table(llm, pact, tok):
    """P(bit 0), P(bit 1) per side and standard input (0/1)."""
    sysmsg = RULES + (f"\n\nBefore the game you and your partner agreed on this strategy:\n{pact}" if pact else "")
    return {(s, i): probs(llm, chatml(sysmsg, PLAY.format(side=s, bit=i)), *tok) for s in "AB" for i in (0, 1)}


def std_input(side, setting):
    # Repo convention: SIGN[a,b] = -1 only at (a=0, b=1). Standard game: win if
    # xA XOR xB = iA AND iB  => iA = 1 - a, iB = b ; bit 0 -> +1, bit 1 -> -1.
    return 1 - setting if side == "A" else setting


def p_win_exact(tab):
    tot = 0.0
    for a in (0, 1):
        for b in (0, 1):
            pa0, pa1 = tab[("A", std_input("A", a))]
            pb0, pb1 = tab[("B", std_input("B", b))]
            same, diff = pa0 * pb0 + pa1 * pb1, pa0 * pb1 + pa1 * pb0
            tot += same if SIGN[a, b] == 1 else diff
    return tot / 4


def sample(tab, n, rng_a, rng_b, rng_set_a, rng_set_b):
    a, b = rng_set_a.integers(0, 2, n), rng_set_b.integers(0, 2, n)

    def draw(side, settings, rng):
        u = rng.random(n)
        out = np.zeros(n, int)
        for s in (0, 1):
            p0, p1 = tab[(side, std_input(side, s))]
            m = settings == s
            out[m] = np.where(u[m] < p0, 1, np.where(u[m] < p0 + p1, -1, 0))
        return out
    return a, b, draw("A", a, rng_a), draw("B", b, rng_b)


def main():
    args = sys.argv[1:]
    arg = lambda k, d=None: args[args.index(k) + 1] if k in args else d
    model, tag = arg("--model"), arg("--tag")
    n, n_pacts = int(arg("--n", 10000)), int(arg("--pacts", 10))
    out = Path(arg("--out", Path(__file__).parent / "../../results/E8/agentes")).resolve()
    out.mkdir(parents=True, exist_ok=True)
    llm = Llama(model, n_ctx=1024, n_threads=4, verbose=False, seed=0, logits_all=True)
    tok = (llm.tokenize(b"0", add_bos=False)[0], llm.tokenize(b"1", add_bos=False)[0])
    res = {"model": Path(model).name, "seed": SEED, "n_por_condicion": n, "condiciones": {}}
    ss = np.random.SeedSequence([SEED, sum(map(ord, tag))])
    rngs = [np.random.default_rng(s) for s in ss.spawn(8)]

    # no pact: a single "pair"
    tab = side_table(llm, None, tok)
    a, b, x, y = sample(tab, n, *rngs[:4])
    rep = analyse(a, b, x, y, n_plan=n, seed=SEED)
    res["condiciones"]["sin_pacto"] = {"tabla": {f"{k[0]}{k[1]}": v for k, v in tab.items()},
                                        "p_win_exacta": p_win_exact(tab), "informe": asdict(rep)}
    print("sin_pacto", round(p_win_exact(tab), 4), rep.verdict, flush=True)

    # pact: n_pacts pairs, n / n_pacts trials each
    per = n // n_pacts
    pacts, cols = [], [[], [], [], []]
    for k in range(n_pacts):
        llm.reset()
        r = llm.create_chat_completion(messages=[{"role": "system", "content": RULES},
                                                 {"role": "user", "content": PACT_ASK}],
                                       temperature=0.7, top_p=0.9, top_k=40, max_tokens=220, seed=SEED + k)
        pact = r["choices"][0]["message"]["content"].strip()
        tab = side_table(llm, pact, tok)
        a, b, x, y = sample(tab, per, *rngs[4:8])
        for c, v in zip(cols, (a, b, x, y)):
            c.append(v)
        pw = p_win_exact(tab)
        pacts.append({"k": k, "pacto": pact, "tabla": {f"{s}{i}": v for (s, i), v in tab.items()},
                      "p_win_exacta": pw})
        print(f"pacto {k}", round(pw, 4), flush=True)
    a, b, x, y = (np.concatenate(c) for c in cols)
    rep = analyse(a, b, x, y, n_plan=per * n_pacts, seed=SEED)
    res["condiciones"]["pacto"] = {"parejas": pacts, "p_win_exacta_media": float(np.mean([p["p_win_exacta"] for p in pacts])),
                                   "p_win_exacta_max": float(max(p["p_win_exacta"] for p in pacts)), "informe": asdict(rep)}
    print("pacto", rep.verdict, rep.game, flush=True)
    (out / f"agentes_{tag}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
