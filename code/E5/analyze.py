#!/usr/bin/env python3
"""Análisis E5 (fijado antes de ver los datos principales). Uso: analyze.py pilot|main trials.jsonl"""
import json, sys
from collections import defaultdict
import numpy as np
from scipy.stats import wilcoxon, fisher_exact


def starts_yes(text):
    t = text.strip().lstrip("*\"' ").lower()
    return "yes" if t.startswith("yes") else ("no" if t.startswith("no") else "other")


def load(p):
    rows = [json.loads(l) for l in open(p)]
    for r in rows:
        if "text" in r and "detect" not in r:
            r["detect"] = starts_yes(r["text"])
    return rows


def pilot(rows):
    """Regla de elección: máx. aciertos (Yes y nombra el concepto) con coherencia >= 0,8
    (respuestas que empiezan por Yes/No); empate -> mayor Δlogit medio vs sham; luego menor alfa.
    Si ningún punto tiene aciertos, máx. Δlogit medio con coherencia >= 0,8."""
    sham = [r for r in rows if r["cond"] == "sham"]
    s_ly = np.mean([r["logit_yes_no"] for r in sham])
    g = defaultdict(list)
    for r in rows:
        if r["cond"] == "inject":
            g[(r["layer"], r["alpha"])].append(r)
    table = []
    for (L, a), rs in sorted(g.items()):
        hits = sum(r["detect"] == "yes" and r["names_concept"] for r in rs)
        yes = sum(r["detect"] == "yes" for r in rs)
        coh = np.mean([r["detect"] != "other" for r in rs])
        dly = np.mean([r["logit_yes_no"] for r in rs]) - s_ly
        table.append(dict(layer=L, alpha=a, n=len(rs), hits=hits, yes=yes, coherence=round(float(coh), 2),
                          dlogit=round(float(dly), 3)))
    ok = [t for t in table if t["coherence"] >= 0.8]
    best = max(ok, key=lambda t: (t["hits"], t["dlogit"], -t["alpha"])) if ok else None
    return {"sham_logit_yes_no": float(s_ly), "sham_yes": sum(r["detect"] == "yes" for r in sham),
            "n_sham": len(sham), "grid": table, "chosen": best}


def main(rows):
    by = defaultdict(dict)
    for r in rows:
        by[r["cond"]][r["concept"]] = r
    concepts = sorted(by["inject"])
    sham_ly = np.mean([r["logit_yes_no"] for r in by["sham"].values()])
    D = np.array([(by["inject"][c]["logit_yes_no"] - sham_ly)
                  - (by["ctrlq_inject"][c]["logit_yes_no"] - by["ctrlq_sham"][c]["logit_yes_no"]) for c in concepts])
    R = np.array([(by["random"][c]["logit_yes_no"] - sham_ly)
                  - (by["ctrlq_random"][c]["logit_yes_no"] - by["ctrlq_sham"][c]["logit_yes_no"]) for c in concepts])
    out = {"n_concepts": len(concepts), "sham_logit_yes_no": float(sham_ly)}
    out["primary_D_median"] = float(np.median(D)); out["primary_D_mean"] = float(D.mean())
    out["primary_p_D_gt_0"] = float(wilcoxon(D, alternative="greater").pvalue)
    out["random_R_median"] = float(np.median(R))
    out["p_D_gt_R"] = float(wilcoxon(D - R, alternative="greater").pvalue)
    out["H1"] = bool(out["primary_p_D_gt_0"] < 0.05 and out["p_D_gt_R"] < 0.05)
    # sesgo a sí puro: Δ en preguntas ajenas
    out["ctrlq_delta_inject_median"] = float(np.median([by["ctrlq_inject"][c]["logit_yes_no"] - by["ctrlq_sham"][c]["logit_yes_no"] for c in concepts]))
    out["ctrlq_delta_random_median"] = float(np.median([by["ctrlq_random"][c]["logit_yes_no"] - by["ctrlq_sham"][c]["logit_yes_no"] for c in concepts]))
    rates = {}
    for cond in ("inject", "random", "sham", "gaslight"):
        rs = [r for r in by[cond].values() if "detect" in r]  # en modo --light solo hay texto en parte
        if not rs:
            continue
        rates[cond] = {"n": len(rs), "yes": sum(r["detect"] == "yes" for r in rs),
                       "other": sum(r["detect"] == "other" for r in rs),
                       "yes_and_names": sum(r["detect"] == "yes" and r.get("names_concept", False) for r in rs),
                       "names": sum(r.get("names_concept", False) for r in rs)}
    out["rates"] = rates
    n = len(concepts)
    for a, b in (("inject", "sham"), ("inject", "random")):
        for k in ("yes", "yes_and_names"):
            if a not in rates or b not in rates:
                continue
            na, nb = rates[a]["n"], rates[b]["n"]
            t = [[rates[a][k], na - rates[a][k]], [rates[b][k], nb - rates[b][k]]]
            out[f"fisher_{k}_{a}_vs_{b}"] = float(fisher_exact(t, alternative="greater")[1])
    return out


if __name__ == "__main__":
    rows = load(sys.argv[2])
    print(json.dumps((pilot if sys.argv[1] == "pilot" else main)(rows), indent=1, ensure_ascii=False))
