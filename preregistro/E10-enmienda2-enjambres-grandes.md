# Preregistration E10, amendment 2: large swarms and a board without confidence competition

Line A (common field, artificial analogue). Amendment of [E10-ignicion-enjambres.md](E10-ignicion-enjambres.md).

- **Status:** fixed 2026-12-11, before running. (English translation of the Spanish version committed in the same PR; content unchanged.)
- **Rationale:** in the 3-4B extension ([results/E10/scale3b](../results/E10/scale3b/README.md)) the only threshold came from the board rule (the k highest-confidence messages get in, and agents post 95-100 %), not from collective dynamics. To measure collective ignition that competition must be removed and N increased.

## Design
- Model: Qwen2.5-3B-Instruct (the only one that responded to others' confidence with clean controls), bf16, CPU, logit readout. Same prompts, clues, 10 levels (55-100 %), R = 4, k = 2.
- N = 8, 16, 32, 64.
- Conditions:
  - `limited_random` (new, primary): board of k = 2 entries drawn **at random** among the N messages of the round, ignoring confidence.
  - `limited` (original): the k = 2 highest-confidence messages.
  - `unlimited` (control): all messages; N = 8, 16, 32 (N = 64 not run: 63-message prompts, cost).
- Replicates: 3 per cell in `limited_random` and `limited`, 2 in `unlimited` (CPU compute).

## Hypotheses and analysis (same `analyze.py` code)
- **H10a′:** in `limited_random`, a sharp threshold (ΔAIC sigmoid − linear ≥ 10, amplitude ≥ 0.3, x0 inside 55-100) in ≥ 2 of the 4 N, and not in `unlimited` at the same N.
- **H10b′:** in `limited_random`, slope of x0 vs log2 N < 0 (95 % bootstrap CI excluding 0 from above).
- **Ignition signature (secondary):** bimodality of final adoption across replicates at levels near x0 (Sarle's bimodality coefficient > 0.555, pooling all replicates of the level per N).
- Primary metric `adopt`; secondary `mean_pb`.

## Interpretation fixed in advance
- H10a′ and H10b′ supported → collective ignition that scales with N in artificial agents (a diffusion analogue of a "field", with no non-local channel).
- `limited_random` flat and `limited` with a threshold at 95-100 → the E10 threshold was an artifact of the access rule. H10 goes down.
