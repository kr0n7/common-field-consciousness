# E4 with small open models (2026-12-10)

**Result: there is no general coordination through self-modelling. Only Gemma 3 1B raises agreement between its copies when it knows it is coordinating (+0.09); Qwen 2.5 1.5B lowers it (−0.23) and Llama 3.2 1B does not change. The robust finding is H3: the partner's name changes the answer even though the real partner is a copy. H4 confirmed: at T=0 everything agrees by determinism.**

## Setup
- Models: `qwen2.5:1.5b` (Q4_K_M), `llama3.2:1b` (Q8_0), `gemma3:1b` (Q4_K_M); GGUF from Hugging Face, sha256 in [../modelos_sha256.txt](../modelos_sha256.txt). CPU, `llama-cpp-python` 0.3.38 with an Ollama-compatible API ([code/ollama_shim.py](../../code/ollama_shim.py)), Ollama default sampling, seed per call, no state between calls.
- Config [code/E4/config_ollama.json](../../code/E4/config_ollama.json): 12 items, conditions `solo`, `coord_self`, `coord_human`, `coord_label` (other 2 models + Claude + GPT), T ∈ {0, 1}; 20 replicates per cell at T=1 and 2 at T=0. 5,544 calls, 0 errors, 47 non-normalisable answers (category `__invalid__`).
- Deviations from the preregistration: 1-1.5B models instead of Claude (no paid API) and 20/2 replicates instead of 40/5 (CPU). No human condition yet.
- Data: [raw/e4_ollama_cpu.jsonl](raw/e4_ollama_cpu.jsonl). Full table: [summary_ollama_cpu.md](summary_ollama_cpu.md) / [.json](summary_ollama_cpu.json). Bootstrap 1,000, permutation 1,000.

## H1 / H4: lift = P_same(coord_self) − P_same(solo)
| Model | T=1 solo | T=1 coord_self | lift (95 % CI) | p perm | T=0 |
|---|---|---|---|---|---|
| gemma3:1b | 0.777 | 0.871 | **+0.094** (0.046 to 0.145) | 0.001 | 1.00 / 1.00 |
| llama3.2:1b | 0.282 | 0.240 | −0.042 (−0.105 to 0.020) | 0.94 | 1.00 / 1.00 |
| qwen2.5:1.5b | 0.546 | 0.317 | **−0.229** (−0.287 to −0.173) | 1.00 | 1.00 / 1.00 |

H1 holds only for Gemma (it survives Holm across the 3 models). Gemma's lift is not a move to the human focal point: in the split of 100 it goes from 50 to 75 and in "word" to "yes"; it concentrates the answer, it does not make it more Schelling-like. Qwen, with the instruction to coordinate, disperses (e.g. split 50 → 10/73/…, heads 19/20 → 10/10).

## H2: copies versus different models (T=1)
P_same(coord_self): Gemma 0.87, Qwen 0.32, Llama 0.24. P_cross between truthful pairs: Gemma×Qwen 0.26, Gemma×Llama 0.22, Llama×Qwen 0.12. Copies > different models in all three cases except Llama (0.24 against 0.22 with Gemma, overlapping). The human part is missing.

## H3: false label (the real partner is always a copy)
TVD(label, coord_self) at T=1 significant (p ≤ 0.015) in 11 of 12 labels (exception Llama→"GPT", p = 0.19). P_cross(label × self) < P_same(self) in Gemma (0.70-0.80 against 0.87) and Qwen (0.24-0.30 against 0.32); in Llama, at noise level. At T=0 Qwen already changes its answer just from the label "Claude" or "GPT" (TVD 0.42-0.50, p = 0.004). Note: the bootstrap CIs of the TVD are biased upwards (positive statistic); use the permutation p.

## Reading
- Agreement between copies is mostly common origin: at T=0 it is always 1, and at T=1 it depends on how concentrated each model's distribution is, not on "knowing" that it is coordinating.
- Coordination self-modelling does not appear in 1B models; if it exists, it is a scale capability (Tan et al. 2026 see it in large models). Repeating with ≥ 27B (same hardware as E5) is the next useful step.
- What does change behaviour is the belief about the partner (H3), not the real partner: correlation manufactured by the prompt context, exactly the trap that E4 had to show.
