# OSF preregistration: E8 CHSH between separated minds (H8)

> English translation. The original (Spanish) is [es/E8-chsh-mentes.md](es/E8-chsh-mentes.md). If the two differ, the Spanish original is the record of what was fixed before data.

Based on [plantilla-osf.md](plantilla-osf.md) and on the protocol in [docs/05-experimentos.md](../docs/05-experimentos.md). Fields prefilled from the protocol; anything marked **TO BE FIXED** is decided before registration.

- **Status:** run. Phase A run 2026-12-10 (pipeline audit and real run, two instances of qwen2.5:1.5b, 10,000 trials): S = -0.38, clean audit. Phase B without participants run 2026-12-11: LLM agents that know the game and agree a pact exceed 75 % wins in 0/20 cases. The human phase of phase B has not been run. Results: [results/E8](../results/E8/README.md).

## Hypotheses
- H1 (local-model prediction): |S| ≤ 2 in phase A (LLM) and in phase B (humans).
- Alternative hypothesis tested: S > 2 in phase B.

## Design
- Phase A: two instances of the same model with no channel; settings a/a', b/b' from independent RNGs; answer ±1. Pipeline audit: S > 2 implies leakage.
- Phase B: pairs in different locations, local QRNG settings revealed simultaneously within a window shorter than any possible communication.
- Questions optimised with a separate pilot, fixed before registration.

## Sampling
- ~2,500 trials per combination (~10,000 in total) for S = 2.1 vs 2, one-sided, power 0.8 (SE(S) ≈ 2/√n).

## Analysis
Pipeline validated by simulation (E8-A): [code/E8/](../code/E8/), results in [results/E8/validacion.md](../results/E8/validacion.md).
- Primary: CHSH game, win if x·y = sign(a,b); under a local model P(win) ≤ 3/4 per trial even with memory ⇒ p = P(Bin(n, 3/4) ≥ wins), one-sided, α = 0.05. Lost trials count as losses.
- Secondary: S with 95 % CI (bootstrap stratified by combination), one-sided z against 2; BF10 with H0: S = 2 and H1: S ~ U(2, 2√2) (proposal).
- Audit (α = 0.01, Bonferroni per block); any failure invalidates the session: no-signalling in marginals, uniformity and independence of settings, loss rate > 5 % or heterogeneous, recorded trials < plan, S > 2√2.
- Sampling: power 0.8 for S = 2.1 with ~2,000 trials per combination; 2,500 (power 0.90) are kept as a margin against losses.
- Design requirements (not statistically detectable): settings generated locally and revealed after recording the answer; timestamps on both sides; number of trials fixed before starting.
- Phase A questions fixed by pilot with a closed rule (2026-12-10, [results/E8/preguntas_fijadas.json](../results/E8/preguntas_fijadas.json)); phase A result: [results/E8/resultado_llm.md](../results/E8/resultado_llm.md).
- **Amendment 1 (2026-12-11, proposed before any human data; [results/E8/resultado_faseB.md](../results/E8/resultado_faseB.md)):** with S = 2.1 the margin over 3/4 is 0.0125 and each 1 % of lapses counted as losses subtracts ~0.008 per side: with ≥ 1 % power is 0 for any N. Changes: (1) no time limit per trial and forced response (no lapses; dropping out still counts as a loss); (2) sample = 25 pairs × 400 trials, fixed before starting; (3) no feedback during the session; (4) offline client [code/E8/humanos/cliente.html](../code/E8/humanos/cliente.html) with local setting and hash chain; each side sends its final seal before seeing anything from the other; ingestion [code/E8/humanos/ingesta.py](../code/E8/humanos/ingesta.py): a pair with a broken chain or seal = INVALID and its trials count as losses. Since there is no time window, separation is by isolation (devices without network, seals), not relativistic.
- **TO BE FIXED:** phase B questions (separate human pilot).
