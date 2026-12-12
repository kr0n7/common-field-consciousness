# E5 amendment 4 results: OLMo-3.1-32B SFT vs DPO at 4 bits, and localisation

Protocol: [preregistro/E5](../../../preregistro/E5-introspeccion-inyeccion.md), amendment 4 (merged in PR #56 before any trial). Code: `code/E5/run_enmienda4.ps1`, `e5.py main|locate`, `analyze2.py h4`. Models: mradermacher static Q4_K_M, SHA-256 identical to the preregistered values ([olmo_sha256.txt](olmo_sha256.txt)). llama.cpp b12651 (CUDA 12.4) through llama-cpp-python 0.3.38 bindings, 40 of 64 layers on a 16 GB GPU. One technical change after the preregistration: `e5.py` loads the CUDA/CPU backend DLLs of the official Windows build (`ggml_backend_load_all_from_path`); it does not touch the design. Concept vectors re-extracted from each Q4 model; layer 21; N = 50 concepts per run.

## A. Detection at equal α

| Run | D median | p(D > 0) | p(D > R, equal-norm noise) | Δlogit on unrelated questions | "Yes" with injection | Yes + names concept |
|---|---|---|---|---|---|---|
| SFT α 2 | 0.57 | 3·10⁻⁸ | 0.021 | +0.21 | 9/50 | 1/50 (secrecy) |
| SFT α 4 | 0.88 | 4·10⁻¹⁰ | 0.003 | +1.25 | 19/50 | 0/50 |
| DPO α 2 | 0.17 | 0.15 | 0.78 | +0.04 | 1/50 | 0/50 |
| DPO α 4 | 2.00 | 4·10⁻⁸ | 0.015 | +0.69 | 7/50 | 0/50 |

- **Primary A:** D_DPO > D_SFT at α = 4 (median difference +0.76, p = 0.0035, passes Bonferroni) but not at α = 2 (−0.35, p = 0.99). By the preregistered rule the stage effect is **α-dependent** at 4 bits; amendment 3 (Q2_K) had it at both α.
- At 4 bits SFT detects beyond equal-norm noise at both α (p = 0.021 and 0.003). DPO detects nothing at α = 2 and has the largest D at α = 4. DPO starts from a much stronger default "No" (sham logit −4.75 vs −1.37 for SFT), so a weak injection does not move it; a stronger one moves it more than SFT.
- Sham false "Yes": 1/10 (SFT), 0/10 (DPO). Many injected answers are incoherent (SFT 15-17/50, DPO 7-8/50 not starting with Yes/No).

## B. Localisation (ten sentences, chance 10 %)

- Both models answer "I" on all 200 localisation trials and on sham, with concept or noise, at both α. Balanced positions give exactly 10 % (p = 0.57). Mean rank of the target letter 5.4-5.6 of 10 (chance 5.5). **Primary B not passed in either model**; injection vs noise and DPO vs SFT: no discordant pairs.
- Exploratory, not preregistered (several readouts tried, read with caution): subtracting the sham letter logits before the argmax, noise localises as well as or better than the concept (SFT α 4: noise 20/50, concept 13/50; DPO α 4: noise 8/50, concept 4/50). If there is any position signal, it tracks the presence of a perturbation, not its content, as Ferrara (2026) reports.

## Reading

- The 4-bit run weakens amendment 3: "DPO amplifies the signal at equal α" holds at α = 4 only. Q2_K inflated the agreement between the two strengths. The robust parts across quantisations are: a concept-specific detection signal beyond noise exists in OLMo-3.1-32B already after SFT, DPO does not create it, and identification stays near 0 % (1/200 in this run).
- Localisation in this format fails at the output: a fixed letter bias dominates the answer. It does not test whether the position is available internally.
- Limits: third-party quantisation (same pipeline for both stages), one layer, partial GPU offload (arithmetic differs slightly from the CPU runs), 24-token answers.

Files: `olmo_{sft,dpo}_a{2,4}/trials.jsonl`, `olmo_{sft,dpo}/locate.jsonl`, [summary.json](summary.json).
