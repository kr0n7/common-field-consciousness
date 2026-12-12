"""Summary table for E3-P / E9-P from resultados.json + matrices (prereg section 7: excess vs C2/C3)."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

out = Path(sys.argv[1])
R = json.load(open(out / "resultados.json"))


def excess_vs_cov(npz_files):
    """Per real pair: alpha excess over its pseudo row/column mean vs waveform and mains excess."""
    rows = []
    for f in npz_files:
        M = np.load(f)
        a, w = M["aec_alpha"], M["wave"]
        l = M["aec_line"] if "aec_line" in M else None
        n = a.shape[0]
        for g in range(n):
            off = [a[g, h] for h in range(n) if h != g] + [a[h, g] for h in range(n) if h != g]
            offw = [w[g, h] for h in range(n) if h != g] + [w[h, g] for h in range(n) if h != g]
            r = [a[g, g] - np.nanmean(off), w[g, g] - np.nanmean(offw)]
            if l is not None:
                offl = [l[g, h] for h in range(n) if h != g] + [l[h, g] for h in range(n) if h != g]
                r.append(l[g, g] - np.nanmean(offl))
            rows.append(r)
    X = np.array(rows)
    res = {"rho_alpha_wave": spearmanr(X[:, 0], X[:, 1], nan_policy="omit")[0]}
    if X.shape[1] > 2:
        res["rho_alpha_line"] = spearmanr(X[:, 0], X[:, 2], nan_policy="omit")[0]
    return {k: float(v) for k, v in res.items()}


R["covariate_correlations"] = {
    "D1_rest": excess_vs_cov([out / "D1_rest_pre_matrices.npz", out / "D1_rest_post_matrices.npz"]),
}
json.dump(R, open(out / "resultados.json", "w"), indent=1, default=float)

lines = ["| Test | Metric | real | pseudo | real − pseudo | p |", "|---|---|---|---|---|---|"]
for key in ["HP1_D1_rest", "D1_rest_pre", "D1_rest_post", "HP3_D2_rest", "HP0_D1_simultaneous", "expl_D1_alternating",
            "expl_D1_free", "HP0_D2_decision"]:
    if key not in R:
        continue
    for m in ["aec_alpha", "aec_orth", "gate_resid", "wave", "aec_line", "aec_theta", "aec_beta", "aec_gamma"]:
        if m in R[key]:
            v = R[key][m]
            lines.append(f"| {key} | {m} | {v['real']:.4f} | {v['pseudo']:.4f} | {v['diff']:+.4f} | {v['p']:.4f} |")
for key in ["HP4_D1_rest_oinfo", "HP4_D2_rest_oinfo"]:
    v = R[key]
    lines.append(f"| {key} | ΔO | {v['real']:.4f} | {v['pseudo']:.4f} | {v['diff']:+.4f} | {v['p']:.4f} |")
(out / "tabla.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
print(json.dumps(R["covariate_correlations"], indent=1))
for k in ["HP1_D1_rest", "HP3_D2_rest"]:
    print(k, "shift excess", R[k]["shift_excess_mean"], R[k]["shift_excess_ci"], "p", R[k]["shift_p_wilcoxon"])
print("HP2", R["HP2_D1_post_minus_pre"]["mean"], R["HP2_D1_post_minus_pre"]["ci"], R["HP2_D1_post_minus_pre"]["p_wilcoxon"])
