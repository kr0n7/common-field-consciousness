#!/usr/bin/env python3
"""E5 amendment 2 analysis (fixed before seeing data).
  analyze2.py probe probe.npz acts.npz        -> top-1 accuracy per layer (cosine readout)
  analyze2.py sweep sweep.jsonl trials_enm1.jsonl
  analyze2.py h2 results/E5/enmienda2"""
import json, os, sys
from collections import defaultdict
import numpy as np
from scipy.stats import wilcoxon, binomtest
from words import CONCEPTS, BASELINE
from analyze import load, main as summarize


def probe(pz, az, layer=31):
    P = dict(np.load(pz)); A = dict(np.load(az))
    base = np.mean([A[w] for w in BASELINE], axis=0)
    V = np.stack([A[w] - base for w in CONCEPTS])  # (50, n_layer, n_embd)
    sham = P["sham"]  # (n_layer - layer, n_embd)
    out = {}
    conds = sorted({k.split("|")[0] for k in P if k != "sham"})
    for c in conds:
        rows = []
        for j in range(sham.shape[0]):
            il = layer + j
            Vl = V[:, il]; Vl = Vl / np.linalg.norm(Vl, axis=1, keepdims=True)
            hits = 0
            for i, w in enumerate(CONCEPTS):
                d = P[f"{c}|{w}"][j] - sham[j]
                hits += int(np.argmax(Vl @ (d / (np.linalg.norm(d) + 1e-9))) == i)
            rows.append({"layer": il, "top1": hits / 50, "p": binomtest(hits, 50, 0.02, alternative="greater").pvalue})
        best = max(rows, key=lambda r: r["top1"])
        out[c] = {"best": best, "last": rows[-1], "by_layer": rows}
    return out


def D_R(rows, sham_ly, ctrl_sham):
    by = defaultdict(dict)
    for r in rows:
        by[r["cond"]][r["concept"]] = r
    cs = sorted(by["inject"])
    D = np.array([(by["inject"][c]["logit_yes_no"] - sham_ly) - (by["ctrlq_inject"][c]["logit_yes_no"] - ctrl_sham[c]) for c in cs])
    R = np.array([(by["random"][c]["logit_yes_no"] - sham_ly) - (by["ctrlq_random"][c]["logit_yes_no"] - ctrl_sham[c]) for c in cs])
    inj = [by["inject"][c] for c in cs]
    return {"n": len(cs), "D_median": float(np.median(D)), "p_D_gt_0": float(wilcoxon(D, alternative="greater").pvalue),
            "R_median": float(np.median(R)), "p_D_gt_R": float(wilcoxon(D - R, alternative="greater").pvalue),
            "ctrlq_delta_inject_median": float(np.median([by["ctrlq_inject"][c]["logit_yes_no"] - ctrl_sham[c] for c in cs])),
            "inject_yes": sum(r.get("detect") == "yes" for r in inj),
            "inject_yes_and_names": sum(r.get("detect") == "yes" and r.get("names_concept") for r in inj),
            "inject_names": sum(bool(r.get("names_concept")) for r in inj),
            "inject_other": sum(r.get("detect") == "other" for r in inj)}, dict(zip(cs, D))


def sweep(sp, tp):
    old = load(tp)
    sham_ly = np.mean([r["logit_yes_no"] for r in old if r["cond"] == "sham"])
    ctrl = {r["concept"]: r["logit_yes_no"] for r in old if r["cond"] == "ctrlq_sham"}
    rows = load(sp); out = {}
    for a in sorted({r["alpha"] for r in rows}):
        s, _ = D_R([r for r in rows if r["alpha"] == a], sham_ly, ctrl)
        s["supported_bonferroni"] = bool(s["p_D_gt_0"] < 0.05 / 3 and s["p_D_gt_R"] < 0.05 / 3)
        out[f"alpha_{a:g}"] = s
    return out


def h2(root):
    out, Ds = {}, {}
    for s in ("sft", "dpo", "final"):
        p = os.path.join(root, f"olmo_{s}", "trials.jsonl")
        if not os.path.exists(p):
            continue
        rows = load(p)
        sham_ly = np.mean([r["logit_yes_no"] for r in rows if r["cond"] == "sham"])
        ctrl = {r["concept"]: r["logit_yes_no"] for r in rows if r["cond"] == "ctrlq_sham"}
        summ, Ds[s] = D_R(rows, sham_ly, ctrl)
        summ["pilot_chosen"] = json.load(open(os.path.join(root, f"olmo_{s}", "pilot_summary.json")))["chosen"]
        summ["sham_yes"] = sum(r.get("detect") == "yes" for r in rows if r["cond"] == "sham")
        summ["gaslight_logit_median"] = float(np.median([r["logit_yes_no"] for r in rows if r["cond"] == "gaslight"]))
        summ["sham_logit"] = float(sham_ly)
        out[s] = summ
    for a, b in (("dpo", "sft"), ("final", "dpo")):
        if a in Ds and b in Ds:
            cs = sorted(Ds[a]); d = np.array([Ds[a][c] - Ds[b][c] for c in cs])
            out[f"D_{a}_gt_{b}"] = {"median_diff": float(np.median(d)), "p": float(wilcoxon(d, alternative="greater").pvalue)}
    if "D_dpo_gt_sft" in out:
        out["H2"] = bool(out["D_dpo_gt_sft"]["p"] < 0.05)
    return out


def h3(root):
    """Amendment 3: D_DPO > D_SFT at equal alpha (2 and 4), Bonferroni 2 tests."""
    runs = {("sft", 2): "enmienda2/olmo_sft", ("dpo", 4): "enmienda2/olmo_dpo",
            ("sft", 4): "enmienda3/olmo_sft_a4", ("dpo", 2): "enmienda3/olmo_dpo_a2"}
    D, out = {}, {}
    for k, d in runs.items():
        rows = load(os.path.join(root, d, "trials.jsonl"))
        sham_ly = np.mean([r["logit_yes_no"] for r in rows if r["cond"] == "sham"])
        ctrl = {r["concept"]: r["logit_yes_no"] for r in rows if r["cond"] == "ctrlq_sham"}
        s, D[k] = D_R(rows, sham_ly, ctrl)
        out[f"{k[0]}_a{k[1]}"] = {x: s[x] for x in ("D_median", "p_D_gt_0", "R_median", "p_D_gt_R", "ctrlq_delta_inject_median")}
        out[f"{k[0]}_a{k[1]}"]["sham_logit"] = float(sham_ly)
    ok = []
    for a in (2, 4):
        cs = sorted(D[("dpo", a)]); d = np.array([D[("dpo", a)][c] - D[("sft", a)][c] for c in cs])
        p = float(wilcoxon(d, alternative="greater").pvalue); ok.append(p < 0.025)
        out[f"D_dpo_gt_sft_alpha{a}"] = {"median_diff": float(np.median(d)), "p": p, "pass_bonferroni": p < 0.025}
    out["stage_effect"] = "supported" if all(ok) else ("alpha-dependent" if any(ok) else "not supported")
    return out


if __name__ == "__main__":
    c = sys.argv[1]
    r = (probe(sys.argv[2], sys.argv[3]) if c == "probe" else sweep(sys.argv[2], sys.argv[3]) if c == "sweep"
         else h3(sys.argv[2]) if c == "h3" else h2(sys.argv[2]))
    print(json.dumps(r, indent=1, default=float))
