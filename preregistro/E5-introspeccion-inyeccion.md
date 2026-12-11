# OSF preregistration: E5 Introspection via concept injection

Based on [plantilla-osf.md](plantilla-osf.md) and the protocol in [docs/05-experimentos.md](../docs/05-experimentos.md). Fields pre-filled from the protocol; items marked **TO BE FIXED** are decided before registration.

- **Status:** run on CPU under amendments 1 and 2 (2026-12-11); results in `results/E5/`. Not registered on OSF.
- **Language:** translated from Spanish on 2026-12-11 with no change in content; the Spanish versions committed before each run are in the git history (PR #24 and #25).

## Hypotheses
- H1: detection of an injected concept > sham and > random perturbation of equal norm, in a ≥27B model.
- H2: the capability appears after DPO, not after SFT (OLMo-3.1-32B by stage).

## Design
- Model: Gemma3-27B-IT (default). Fix weights, layer and injection strength.
- Controls: sham, equal-norm noise, input-level gaslight, unrelated yes/no questions (yes-bias), linear probe, per-layer logit lens, blind judge.

## Analysis
- Separate metrics: detection, concept identification, localization.
- Primary: yes-bias-corrected detection. **TO BE FIXED:** N trials per condition.
- Interpretation limited to functional access to internal states.

## Amendment 1 (2026-12-11): CPU run, fixed before running
- **Model:** Gemma3-27B-IT GGUF Q3_K_S (unsloth), llama.cpp via llama-cpp-python 0.3.38, 4 CPUs. 3-bit quantization: possible signal loss relative to BF16.
- **Concept vector:** residual output of layer L at the last token of `Tell me about {concept}.` (chat template) minus the mean over 100 baseline words. Lists of 50 concepts, 5 pilot concepts, 100 baseline words and 50 unrelated questions in `code/E5/words.py`.
- **Injection:** α × vector added to the output of layer L from `Trial 1` to the end of the response (prefix without injection). Response sampled at T = 1, up to 24 tokens, seed per trial.
- **Pilot (5 separate concepts):** layers {21, 31, 41} of 62 × α {2, 4, 8, 16} + 5 sham. Rule: maximum hits (starts with "Yes" and names the concept) with coherence ≥ 0.8 (responses starting with Yes/No); tie → larger Δlogit(Yes−No) vs sham; then smaller α.
- **Main (N = 50 concepts):** per concept, injection, equal-norm Gaussian noise, sham, gaslight (concept written 3 times in the input, no injection), and the unrelated question (correct answer "No") under injection, noise and sham (logits only).
- **Primary:** D_i = [Δlogit(Yes−No) on detection, injection − sham] − [Δlogit on unrelated question, injection − sham]. H1 is supported if D > 0 (one-sided Wilcoxon, p < 0.05) and D > R (same computation with equal-norm noise; one-sided paired Wilcoxon, p < 0.05).
- **Secondary:** rates of "Yes" and "Yes + names the concept" (one-sided Fisher vs sham and noise), gaslight false positives. Automatic blind judge: string matching, blind to condition.
- **Not included in this run:** linear probe, logit lens, localization and H2 (OLMo by stage).

## Amendment 2 (2026-12-11): intermediate α, probe and H2, fixed before running
Reason: in amendment 1 (layer 31, α = 8) detection is explained by yes-bias and half of the responses are incoherent.

**A. α sweep in Gemma3-27B (layer 31):** α ∈ {4, 5, 6}, same 50 concepts and unrelated questions. Per α: injection (response up to 64 tokens), equal-norm noise, unrelated question with injection and with noise (logits only). Sham and the unrelated question without injection are reused from amendment 1 (they are deterministic). Primary per α: D > 0 and D > R as in amendment 1, Bonferroni for 3 α (p < 0.0167).

**B. Linear probe (upper bound on information):** in Gemma, layer 31, α ∈ {4, 8} and gaslight; activations of the last token before answering at layers 31-61. Training-free readout: concept = argmax of the cosine between (activation − sham activation) and the 50 concept vectors of that layer. Metric: top-1 accuracy per layer (chance 2 %), one-sided binomial p; report the best layer and layer 61. Question: does concept information reach the end even when the verbal report fails?

**C. H2 (OLMo-3.1-32B-Instruct by stage: SFT, DPO and final):** GGUF requantized identically for all three from Q8_0 or BF16 to Q2_K (32B at 3 bits does not fit in 15 GB of RAM). ChatML template without system prompt. Per model: same procedure as amendment 1, with its own pilot (layers {21, 32, 43} of 64 × α {2, 4, 8, 16}, same rule) and a main run with 50 concepts (injection with 24-token text; noise, sham and unrelated questions logits only). Primary H2: D_DPO > D_SFT (paired Wilcoxon by concept, one-sided, p < 0.05); secondary: D_final vs D_DPO and rates of "Yes" and identification. Limit fixed in advance: Q2_K degrades the model; the comparison is valid between stages, not in absolute terms.
