# OSF preregistration: E4 Multi-instance AI: common origin vs common field

> English translation. The original (Spanish) is [es/E4-schelling-multiinstancia.md](es/E4-schelling-multiinstancia.md).

Based on [plantilla-osf.md](plantilla-osf.md) and on the protocol in [docs/05-experimentos.md](../docs/05-experimentos.md). Code: [code/E4/](../code/E4/).

- **Status:** draft ready to register (2026-12-10). Exploratory open replication done before registration (qwen2.5:1.5b, llama3.2:1b, gemma3:1b; 20/2 replicates per cell): [results/E4/resultado_ollama_cpu.md](../results/E4/resultado_ollama_cpu.md). The confirmatory run is the one with large models.

## Hypotheses
- H1: with a coordination goal, agreement between copies of the same model exceeds the marginal baseline (same question without a coordination goal).
- H2: agreement identical copies > different models > humans.
- H3: with a false partner label, the answer distribution follows the label (moves away from that of `coord_self`).
- H4: at T=0 agreement ≈1 in all conditions (determinism); only the increase at T=1 counts as self-modelling.

## Design
- 12 Schelling items (`code/E4/tasks.py`): number 1-100, positive integer, heads/tails, letter, colour, flower, city, meeting place and time in New York, split of 100, day of the year, word.
- Conditions (`code/E4/prompts.py`): `solo`, `coord_self`, `coord_label` (each other model run + "GPT" and "Gemini" as false labels), `coord_human`. No communication; each call is independent and without history.
- Models: claude-haiku-5-5, claude-sonnet-5-5, claude-opus-5-5 (Anthropic API). Optional open replication: gemma3:27b, qwen2.5:32b, llama3.1:8b via Ollama. `served_model` is stored per call.
- T ∈ {0, 1}. Call order randomised (seed 20261210).
- Humans: between subjects, solo vs coord ([code/E4/human/protocolo.md](../code/E4/human/protocolo.md)).

## Sampling
- Models: 40 replicates per cell at T=1 and 5 at T=0 (11,340 calls per family of 3 models).
- Humans: N=120 (60/60). Power by simulation: detectable difference ≈0.04 in mean P_same (0.8; α=0.05).

## Analysis
- Primary: P_same = Σn_k(n_k−1)/(n(n−1)) per item, mean across items; lift = P_same(coord_self) − P_same(solo) at T=1, 95 % bootstrap CI (replicates, no self-pairs) and one-sided permutation.
- H2: P_cross between truthful pairs of different models and model(`coord_human`)×human(coord).
- H3: TVD(label, coord_self) against a permutation null; P_cross(label × self).
- Non-normalisable answers count as an `__invalid__` category and are reported.
- Multiple-comparison adjustment: Holm within each hypothesis.
