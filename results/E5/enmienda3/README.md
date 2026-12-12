# E5 amendment 3 results: OLMo-3.1-32B SFT vs DPO at equal α

Protocol: [preregistro/E5](../../../preregistro/E5-introspeccion-inyeccion.md), amendment 3 (merged in PR #52 before running). Code: `code/E5/run_enmienda3.sh`, `analyze2.py h3`. Same Q2_K files as amendment 2 (SHA-256 identical, [olmo_sha256.txt](olmo_sha256.txt)), layer 21, logits only, N = 50 concepts. New runs: SFT α = 4 and DPO α = 2; paired with the amendment 2 runs (SFT α = 2, DPO α = 4).

| Run | D median | p(D > 0) | p(D > R, equal-norm noise) | Δlogit on unrelated questions |
|---|---|---|---|---|
| SFT α 2 (amend. 2) | 0.71 | 5·10⁻⁷ | 0.28 | +0.35 |
| SFT α 4 (new) | 1.20 | 8·10⁻¹⁰ | 0.015 | +1.24 |
| DPO α 2 (new) | 1.10 | 8·10⁻⁶ | 0.025 | −0.02 |
| DPO α 4 (amend. 2) | 2.20 | 3·10⁻⁹ | 0.003 | +0.81 |

- **Primary:** D_DPO > D_SFT at α = 2 (median difference +0.36, p = 0.0098) and at α = 4 (+1.20, p = 0.0001); both pass Bonferroni (p < 0.025). **The stage effect is supported at equal strength.**
- **Correction to the amendment 2 reading:** at α = 4, SFT also detects beyond equal-norm noise (p = 0.015), although its text output is incoherent at that strength. DPO does not create the signal from nothing; it makes it larger at the same injection (roughly doubles D) and lets the model tolerate stronger injection while staying coherent. At α = 2, DPO's signal is not explained by yes-bias (Δ on unrelated questions ≈ 0).
- Identification was not measured here (logits only); in amendment 2 it was 0/50 at every stage.

Files: `olmo_sft_a4/trials.jsonl`, `olmo_dpo_a2/trials.jsonl`, [summary.json](summary.json).
