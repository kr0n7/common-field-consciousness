# E10 results · Collective ignition in swarms (H10)

Run 2026-12-10, CPU (4 cores), bfloat16, 10 replicates per cell, k = 2, R = 4, N = 4/8/16, 10 signal levels. 1,800 trials (900 per model).

## Result
- **Primary (`adopt`): 0 of 18 cells meet the sharp-threshold criterion** (ΔAIC ≥ 10 and amplitude ≥ 0.3). Adoption of B is almost flat against signal strength: Qwen2.5-0.5B 0.34-0.80; SmolLM2-360M 0.20-0.63. H10a not supported; H10b not evaluable (there are no thresholds to compare across N).
- **Secondary (`mean_pb`):** 1 of 18 cells flagged (Qwen, `limited`, N = 4: ΔAIC 11.7, amplitude 0.68), but x0 = 49.5 falls outside the range of levels (55-100): it is an edge artifact, not an interior threshold. SmolLM2 in `limited` shows a sigmoid response with high ΔAIC (8.8 / 49.7 / 208 for N = 4/8/16) but amplitude ≈ 0.12, below the criterion; it does not appear in controls. It is the only trace of the board bottleneck, and it is small.

## Reading

> Interpretation: AI draft, not signed ([Framework](../../docs/02-marco-de-trabajo.md) rule 13). Applies to this README and its amendments until a human sign-off (name or handle, date) is added here.
With 0.36-0.5 B models the agents barely condition their choice on others' confidence: the swarm lacks the sensitivity needed for a bottleneck to generate ignition. Null result at this scale, not a refutation of H10. Next step: repeat with models ≥ 3 B (same configuration) when compute allows.

## Scale extension (3-4 B)
See [scale3b/](scale3b/README.md): Qwen2.5-3B meets H10a (threshold with limited board, clean controls), Llama-3.2-3B does not, Gemma-3-4B fails a control. The threshold sits at 95-100 and rises with N: it is set by competition for access to the board. H10b not supported.

## Declared deviations
- bfloat16 instead of float32 (4× faster on CPU with AMX). Checked on 72 identical trials: r = 0.92 in mean P(B), mean absolute difference 0.019 (adopt 0.044).

## Files
`raw_*.csv` (trials), `fits_{adopt,mean_pb}.csv` (fits), `curves_*.png/csv`, `h10b_*.json` (empty: no thresholds).
