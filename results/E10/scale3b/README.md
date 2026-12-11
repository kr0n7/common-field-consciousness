# E10 · Scale extension: 3-4 B models

Run 2026-12-10/11, CPU (4 cores), bfloat16. Same code, prompts, k = 2, R = 4, N = 4/8/16 and 10 levels as the base run ([../README.md](../README.md)); 5 replicates per cell (the preregistration allows 5-10). 1,350 trials (450 per model).

Models: Qwen2.5-3B-Instruct, Llama-3.2-3B-Instruct (`unsloth/` mirror, identical weights without registration), Gemma-3-4B-IT (`unsloth/` mirror).

## Result (preregistered criterion: ΔAIC ≥ 10 and amplitude ≥ 0.3)

| Model | `limited` (adopt) | Controls (adopt) | H10a | H10b |
|---|---|---|---|---|
| Qwen2.5-3B | N = 8 (ΔAIC 40, x0 = 95.4 [94.2-99.8]) and N = 16 (ΔAIC 24, x0 = 100.4) | 0/6 | **met** | no: x0 rises with N (+5.0 per log2 N) |
| Llama-3.2-3B | 0/3 | 0/6 | no | not evaluable |
| Gemma-3-4B | N = 8 and 16 (x0 ≈ 100.1-100.4) | 1/6 (`unlimited` N = 16, x0 = 101.2) | no (fails control) | no |

Secondary (`mean_pb`) agrees: Qwen `limited` N = 8/16 with a threshold and clean controls; Llama only `limited` N = 16 (ΔAIC 23, amplitude 0.31, x0 = 90.5); Gemma also flags `unlimited` (N = 4 and 16).

**With the interior-x0 rule** (x0 within the range of levels 55-100, the same rule applied in the base run), only **Qwen2.5-3B `limited` N = 8** remains in the primary. The Gemma and Qwen N = 16 thresholds are a step at level 100: the signal only gets in when it ties with maximum confidence.

## Reading
- At 3 B the agents do respond to others' confidence (Qwen: adoption 0.00-0.03 at 55 % and 0.93/0.83/0.25 at 100 % in `limited` N = 4/8/16). Scale removes the insensitivity null of the base run.
- The threshold that appears is set by the board rule, not by collective dynamics: agents post A with 95-100 % confidence, so the signal only gets onto the board when it matches that value; once it gets in, it spreads to everyone (ignition by access competition). That is why x0 is at 95-100 and **rises** with N (more competitors at 100 % that displace the signal on ties). H10b (the threshold drops with N) is contradicted in this implementation.
- Controls: `unlimited` with N ≥ 8 barely adopts (the A majority drowns the signal); `neighbors` is flat and model-dependent (Qwen adopts B ~0.8 at all levels, independent of the signal; Llama ~0.4; Gemma ~0.1). Llama responds in a graded (linear) way, without a threshold.
- Balance: 1 of 3 families meets H10a literally, 1 robust cell. Weak evidence with a trivial mechanism. H10 → 40-50 % (no change).

## Declared deviations
- 5 replicates per cell (compute: ~2 h per model on CPU).
- `unsloth/` mirrors for Llama and Gemma (the official repos require registration).
- Gemma-3-4B is loaded as `Gemma3ForConditionalGeneration` and used with text only.
- The interior-x0 rule was not in the preregistration; it was applied as in the base run and both results are reported.
- `swarm.py` now deduplicates prompts and sorts them by length within each batch (less padding). It does not change the design.
- Gemma was resumed halfway through the run after a container restart; seeds are deterministic per trial.

## Files
`raw_*.csv`, `fits_{adopt,mean_pb}.csv`, `curves_*.png/csv`, `h10b_*.json`. Run: `bash code/E10/run_scale3b.sh 5`.
