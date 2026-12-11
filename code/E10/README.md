# E10 · Collective ignition in agent swarms (H10)

Protocol: [docs/05-experimentos.md](../../docs/05-experimentos.md) · Preregistration: [preregistro/E10-ignicion-enjambres.md](../../preregistro/E10-ignicion-enjambres.md)

## Implemented design
- Task: the team decides whether a file is in vault A or B. Each agent has a weak private clue in favour of A.
- Agent 0 = injected signal: it posts "B" with fixed confidence; 10 levels (55-100 %).
- Agents 1..N-1 = LLM. Each round they read their clue and the visible messages from the previous round; P(B) is read from the next-token logits (no generation). Choice sampled from P(B); posted confidence = P of the choice rounded to 5 %.
- Conditions: `limited` (global board, only the k=2 messages with the highest confidence get in: competition for access), `unlimited` (all messages), `neighbors` (ring, no board).
- N = 4, 8, 16; R = 4 rounds after the initial round; primary metric: proportion of agents choosing B at the end (`adopt`); secondary: mean P(B) (`mean_pb`).
- Models: Qwen2.5-0.5B-Instruct and SmolLM2-360M-Instruct (two families, CPU).

## Analysis (fixed before seeing data)
- Per model × condition × N: 4-parameter sigmoid vs linear, Gaussian AIC. "Sharp threshold" = ΔAIC ≥ 10 and amplitude ≥ 0.3.
- H10a: sharp threshold in `limited` and not in controls. H10b: slope of x0 against log2 N < 0 in `limited`.
- 95 % CI of x0 by bootstrap (200).

## Run
`bash code/E10/run.sh 10`

Scale extension (Qwen2.5-3B, Llama-3.2-3B, Gemma-3-4B): `bash code/E10/run_scale3b.sh 5` → [results/E10/scale3b](../../results/E10/scale3b/README.md)
