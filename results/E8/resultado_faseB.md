# E8-B without participants (2026-12-11)

**Result: phase B pipeline ready (offline client + ingestion with seals), validated with 9 ground-truth human models. Power depends almost only on lapses: with ≥ 1 % of unanswered trials counted as losses, S = 2.1 is undetectable at any N. Proposed amendment: untimed trials. LLM agents that know the game: 0/20 pacts exceed 75 %; 17/20 play the worst strategy (25 %).**

## 1. Human simulation ([faseB/potencia.md](faseB/potencia.md), `code/E8/fase_b_sim.py`)
Design: 25 pairs × 400 trials = 10,000, 500 replicates per model.
- Local nulls (individual bias, alternation, optimal pact, pact with 5 % errors, feedback with memory): rejection ≤ 5 %. Optimal pact without error = exact boundary S = 2: rejection 3 %.
- Effect S = 2.1 in all pairs, no lapses: power 0.88 (analytical 0.90). S = 2.2: 1.00.
- Leak by phone call between the pair: INVALID by signalling in 99 %.
- PR-box-type leak (B knows a and x in time in 30 % of trials): "clean" S = 2.6 in 99 %. Only design prevents it.

## 2. Power (game test, α 0.05 one-sided)
| Scenario | P(win) | N for 0.8 | N for 0.9 |
|---|---|---|---|
| S = 2.1, all pairs, no lapses | 0.7625 | 7,333 | 10,123 |
| S = 2.1, 1 % lapses per side, loss (current rule) | 0.7473 | ∞ | ∞ |
| S = 2.1, 1 % lapses, local coin | 0.7573 | 21,750 | 30,067 |
| S = 2.1, 2 % lapses, local coin | 0.7521 | 261,117 | 361,487 |
| S = 2.1, only half of the pairs | 0.7562 | 29,507 | 40,802 |
| S = 2.2, all, no lapses | 0.7750 | 1,811 | 2,490 |

The margin over 3/4 with S = 2.1 is 0.0125; each point of lapses counted as losses subtracts ~0.0076 per side. With a local coin (still a local strategy, the 3/4 bound holds) it subtracts ~0.0026. Monte Carlo matches the analytical values (differences ≤ 0.01).

## 3. Pipeline for people (`code/E8/humanos/`)
- `cliente.html`: a single file, works offline. Setting generated on the device (CSPRNG) at the start of each trial, no time limit, no feedback, SHA-256 hash chain per trial and a final seal that each side sends before seeing anything from the other.
- `ingesta.py`: verifies chain, seal, number of trials and order; a pair that fails = INVALID and its trials count as losses (no postselection); merges and runs `chsh.analyse`; heterogeneity between pairs as exploratory.
- Tested: `test_ingesta.py` (6 synthetic pairs, one tampered with after the seal: detected) and the real client in headless Chromium (20 trials, chain verified by Python without errors).

## 4. LLM agents that know the game ([agentes/](agentes/), `code/E8/agentes_b.py`)
Two copies of Qwen2.5 3B / 7B instruct (GGUF Q4_K_M, sha256 in [agentes/modelos_sha256.txt](agentes/modelos_sha256.txt)), explicit standard CHSH game rules. No pact: rules only. Pact: the model drafts a strategy before separating (10 pacts = 10 "pairs"). Answer at T = 1 computed exactly from the logits of "0"/"1"; 10,000 trials per condition with independent RNGs per side.

| Model | Condition | P(win) | S | Verdict |
|---|---|---|---|---|
| Qwen2.5-3B | no pact | 0.404 | −0.77 | local |
| Qwen2.5-3B | pact (10) | 0.351 (max. 0.750) | −1.17 | local |
| Qwen2.5-7B | no pact | 0.258 | −1.97 | local |
| Qwen2.5-7B | pact (10) | 0.295 (max. 0.649) | −1.63 | local |

- 0/20 pacts exceed 0.75. 2/10 3B pacts reach the classical optimum (0.75), but by accident: the text is contradictory and execution resolves it as "always answer 0". 7B never reaches it (max. 0.65).
- 17/20 pacts, and 7B without a pact, play "answer your input", which wins 25 % (the worst strategy). The model states in the text that the strategy satisfies XOR = AND without checking it.
- Reading: with an explicit pact (local hidden variable in text) the copies coordinate execution well, but the ceiling is set by the local strategy, never by a "connection" between copies.

## Proposed amendment to the preregistration
1. Phase B with no time limit per trial and forced response: removes lapses; dropping out still counts as a loss.
2. Sample: 25 pairs × 400 trials (10,000) for S = 2.1 with power 0.90; pairs fixed before starting.
3. No feedback during the session; seals sent before exchanging files.
