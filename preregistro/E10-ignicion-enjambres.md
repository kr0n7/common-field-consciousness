# OSF preregistration: E10 Collective ignition in agent swarms (H10)

> English translation. The original (Spanish) is [es/E10-ignicion-enjambres.md](es/E10-ignicion-enjambres.md).

Based on [plantilla-osf.md](plantilla-osf.md) and on the protocol in [docs/05-experimentos.md](../docs/05-experimentos.md). Fields prefilled from the protocol; anything marked **TO BE FIXED** is decided before registration.

- **Status:** run 2026-12-10 (results in [results/E10](../results/E10/README.md)). Scale extension 2026-12-11 with Qwen2.5-3B, Llama-3.2-3B and Gemma-3-4B, same design and analysis, 5 replicates ([results/E10/scale3b](../results/E10/scale3b/README.md)). An earlier draft of this preregistration, [E10-ignicion-colectiva.md](E10-ignicion-colectiva.md), was superseded by this version before the run.

## Hypotheses
- H1: with a limited-capacity board, adoption of a signal as a function of its strength follows a sigmoid with a sharp threshold (ΔAIC sigmoid vs linear).
- H2: the threshold drops as N increases.
- H3: with no board or with an unlimited board no threshold appears.

## Design
- N = 4, 8, 16 LLM agents; board with k entries per round; signal injected into one agent at 10 strength levels; R rounds.
- Controls: neighbours only; unlimited board.
- Models from different families. **Fixed (2026-12-10, before data):** k = 2, R = 4 (+ initial round), signal confidence levels 55-100 % in steps of 5, models Qwen2.5-0.5B-Instruct and SmolLM2-360M-Instruct (CPU, logit readout), 5-10 replicates per cell depending on compute time. Implementation: [code/E10](../code/E10/README.md).

## Analysis
- 4-parameter sigmoid vs linear fit per model × condition × N (Gaussian AIC). Sharp threshold = ΔAIC ≥ 10 and amplitude ≥ 0.3. H2: slope of x0 against log2 N < 0 with limited board. Primary metric: proportion adopting B; secondary: mean P(B). CI of x0 by bootstrap (200).
