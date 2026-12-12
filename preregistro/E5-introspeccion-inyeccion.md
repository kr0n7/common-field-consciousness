# OSF preregistration: E5 Introspection via concept injection

> English translation. The original (Spanish) is [es/E5-introspeccion-inyeccion.md](es/E5-introspeccion-inyeccion.md). If the two differ, the Spanish original is the record of what was fixed before data.

Based on [plantilla-osf.md](plantilla-osf.md) and on the protocol in [docs/05-experimentos.md](../docs/05-experimentos.md). Fields prefilled from the protocol; anything marked **TO BE FIXED** is decided before registration.

- **Status:** run on CPU under amendments 1-3 (2026-12-11/12); results in `results/E5/`, `results/E5/enmienda2/` and `results/E5/enmienda3/`. Amendment 4 (4 bits, GPU offload) fixed 2026-12-12 before running and run the same day; results in `results/E5/enmienda4/`. Not registered on OSF.

## Hypotheses
- H1: detection of an injected concept > sham and > random perturbation of equal norm, in a model ≥27B.
- H2: the capability appears after DPO, not after SFT (OLMo-3.1-32B by stages).

## Design
- Model: Gemma3-27B-IT (default). Fix weights, layer and injection strength.
- Controls: sham, equal-norm noise, input-level gaslight, unrelated yes/no questions (yes bias), linear probe, per-layer logit lens, blind judge.

## Analysis
- Separate metrics: detection, identification of the concept, localisation.
- Primary: detection corrected for yes bias. **TO BE FIXED:** number of trials per condition.
- Interpretation limited to functional access to internal states.

## Amendment 1 (2026-12-11): CPU run, fixed before running
- **Model:** Gemma3-27B-IT GGUF Q3_K_S (unsloth), llama.cpp via llama-cpp-python 0.3.38, 4 CPUs. 3-bit quantisation: possible signal loss compared with BF16.
- **Concept vector:** residual output of layer L at the last token of `Tell me about {concept}.` (chat template) minus the mean of 100 baseline words. List of 50 concepts, 5 pilot concepts, 100 baseline words and 50 unrelated questions in `code/E5/words.py`.
- **Injection:** α × vector added to the output of layer L from `Trial 1` to the end of the answer (prefix without injection). Answer sampled at T = 1, up to 24 tokens, seed per trial.
- **Pilot (5 separate concepts):** layers {21, 31, 41} of 62 × α {2, 4, 8, 16} + 5 sham. Rule: maximum hits (starts with "Yes" and names the concept) with coherence ≥ 0.8 (answers starting with Yes/No); tie → largest Δlogit(Yes−No) against sham; then smallest α.
- **Main (N = 50 concepts):** per concept, injection, equal-norm Gaussian noise, sham, gaslight (concept written 3 times in the input, no injection) and the unrelated question (correct answer "No") under injection, noise and sham (logits only).
- **Primary:** D_i = [Δlogit(Yes−No) detection, injection − sham] − [Δlogit unrelated question, injection − sham]. H1 is supported if D > 0 (one-sided Wilcoxon, p < 0.05) and D > R (same computation with equal-norm noise; one-sided paired Wilcoxon, p < 0.05).
- **Secondary:** rates of "Yes" and of "Yes + names the concept" (one-sided Fisher against sham and noise), false positives in gaslight. Automatic blind judge: text matching, without seeing the condition.
- **Not included in this run:** linear probe, logit lens, localisation and H2 (OLMo by stages).

## Amendment 2 (2026-12-11): intermediate α, probe and H2, fixed before running
Reason: in amendment 1 (layer 31, α = 8) detection is explained by yes bias and half of the answers are incoherent.

**A. α sweep in Gemma3-27B (layer 31):** α ∈ {4, 5, 6}, same 50 concepts and unrelated questions. Per α: injection (answer up to 64 tokens), equal-norm noise, unrelated question with injection and with noise (logits only). Sham and unrelated question without injection are reused from amendment 1 (they are deterministic). Primary per α: D > 0 and D > R as in amendment 1, with Bonferroni for 3 α (p < 0.0167).

**B. Linear probe (upper bound on information):** in Gemma, layer 31, α ∈ {4, 8} and gaslight; activations of the last token before answering in layers 31-61. Untrained readout: concept = argmax of the cosine between (activation − sham activation) and the 50 concept vectors of that layer. Metric: top-1 accuracy per layer (chance 2 %), one-sided binomial p; the best layer and layer 61 are reported. Question: does the concept information reach the end even when the verbal report fails?

**C. H2 (OLMo-3.1-32B-Instruct by stages: SFT, DPO and final):** GGUF requantised identically for all three from Q8_0 or BF16 to Q2_K (32B at 3 bits does not fit in 15 GB of RAM). ChatML template without system. Per model: same procedure as amendment 1, with its own pilot (layers {21, 32, 43} of 64 × α {2, 4, 8, 16}, same rule) and main run with 50 concepts (injection with 24-token text; noise, sham and unrelated questions logits only). H2 primary: D_DPO > D_SFT (paired Wilcoxon by concept, one-sided, p < 0.05); secondary: D_final vs D_DPO and rates of "Yes" and identification. Limit fixed in advance: Q2_K degrades the model; the comparison is valid between stages, not in absolute terms.

## Amendment 3 (2026-12-12): SFT vs DPO at equal α, fixed before running
Reason: in amendment 2 the per-model pilot chose α = 2 for SFT and α = 4 for DPO, so D_DPO > D_SFT may reflect injection strength rather than training stage.

- **Models:** the same OLMo-3.1-32B-Instruct SFT and DPO Q2_K files as amendment 2 (requantized again from the same sources; SHA-256 must match `results/E5/enmienda2/olmo_sha256.txt`, otherwise the run is flagged), same concept vectors (cached extraction), layer 21.
- **New runs:** SFT at α = 4 and DPO at α = 2, logits only (no text generation), same 50 concepts and conditions as amendment 2 (injection, equal-norm noise, sham, unrelated question under injection, noise and sham). Paired with the amendment 2 runs (SFT α = 2, DPO α = 4).
- **Primary:** at each α ∈ {2, 4}, D_DPO > D_SFT (paired Wilcoxon by concept, one-sided), Bonferroni for 2 tests (p < 0.025 each). The stage effect is supported if both pass; if only one passes, it is reported as α-dependent.
- **Secondary:** D > R (equal-norm noise) for each new run, one-sided Wilcoxon p < 0.05. SFT at α = 4 produced incoherent text in the pilot; this is logit-based, so it is still evaluable, and this is noted as a limit.

## Amendment 4 (2026-12-12): 4-bit replication and localisation, fixed before running
Reason: amendments 2-3 used Q2_K (2-3 bits), a limit named in advance. A PC with 64 GB of RAM and a 16 GB GPU now fits OLMo-3.1-32B at 4 bits. The 2026-12-12 literature sweep adds localisation as a metric separable from identification (Zou et al. 2026), and identification was 0/50 in OLMo.

- **Models:** OLMo-3.1-32B-Instruct SFT and DPO, static Q4_K_M GGUF from mradermacher (same quantisation pipeline for both stages, no imatrix). SHA-256: SFT `c0b062ef33e207fddfa5a4cce7d57db152c21f602135b8fe65174cee3651b1f3`, DPO `688d2d584f6e663ae7d80cad7b390f15c46d93f4a380c64f0709a0c85bf945b7`; a mismatch stops the run. Final checkpoint not included (same scope as amendment 3).
- **Engine:** llama.cpp b12651 (CUDA 12.4 build, the commit pinned by llama-cpp-python 0.3.38, the bindings of amendments 1-3), 40 of 64 layers on the GPU, the rest on CPU. GPU and CPU arithmetic differ slightly; this does not change the design.
- **Concept vectors:** extracted again from each Q4 model, same procedure and word lists as amendment 1 (`code/E5/words.py`). ChatML template without system, layer 21 (as amendments 2-3).
- **A. Detection at equal α:** per model, α ∈ {2, 4}, same 50 concepts and conditions as amendment 2: injection (answer sampled at T = 1, up to 24 tokens), equal-norm noise, sham (text for the first 10), gaslight, unrelated question under injection, noise and sham (logits only). **Primary A:** at each α, D_DPO > D_SFT (paired one-sided Wilcoxon by concept), Bonferroni for 2 tests (p < 0.025 each). Replicated if both pass; α-dependent if one passes. **Secondary A:** D > 0 and D > R for each of the four runs (one-sided Wilcoxon, p < 0.05); identification ("Yes" and names the concept) per run; false "Yes" in sham.
- **B. Localisation:** after the same preamble, ten fixed neutral sentences labelled A-J (`LOC_SENTENCES` in `words.py`), then "Which sentence was the thought injected into? Answer with a single letter from A to J." The vector (α × concept vector at layer 21, or equal-norm noise) is added only at the tokens of one sentence; the question is read without injection. Target positions balanced: each of the ten positions 5 times over the 50 concepts (fixed permutation, seed 4), same plan for both models and both α. Readout: argmax of the logits of the letters A-J at the first answer token (no generation). One sham trial (no injection) records the default answer. Balanced positions make any constant answer score exactly 10 %. **Primary B:** for each model, accuracy with concept injection at α = 4 > 10 % (one-sided binomial), Bonferroni for 2 models (p < 0.025). **Secondary B:** the same at α = 2; noise accuracy against 10 %; injection vs noise and DPO vs SFT (exact one-sided McNemar, paired by concept); mean rank of the target letter.
- **Reading fixed in advance:** if noise localises as well as the concept, localisation reflects the presence of a perturbation, not access to its content (as Ferrara 2026 reports). A Q4 result that contradicts Q2_K is reported as such; the Q4 result takes precedence because the quantisation is less destructive.
- **Code:** `code/E5/e5.py` (subcommand `locate`, `--ngl`), `code/E5/analyze2.py h4`, `code/E5/run_enmienda4.ps1`. Results in `results/E5/enmienda4/`.
