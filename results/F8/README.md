# F8 results: correlator and CHSH bounds of a common-cause model with fixed marginals

Task: [docs/12 §8, F8](../../docs/12-mathematical-foundations.md) (issue #70 item 4). Code: [code/F8/fixed_marginals.py](../../code/F8/fixed_marginals.py). Lean: `formal/CFC/Basic.lean` §10.

## Result (reusable)
For any classical common-cause model with outcomes ±1, marginals α_a = E[A_a], β_b = E[B_b]:
- **Correlators (Fréchet-Hoeffding):** −1 + |α_a + β_b| ≤ E_ab ≤ 1 − |α_a − β_b|. Proved in Lean (`F8_fh_upper`, `F8_fh_lower`); the upper bound is attained (`F8_fh_upper_attained`). The linear programme over the local polytope reaches both bounds for every one of 200 random marginal sets (self-test).
- **CHSH** (S = E00 − E01 + E10 + E11, convention of code/E8): S lies in [−2, 2] and inside the sum of the four correlator bounds (`F8_chsh_fixed_marginals`). Numerically, the exact LP bound equals that sum capped at ±2 for 3,000 random marginal sets (max difference 1 × 10⁻¹⁵); this equality is checked, not proved.
- Consequence: with biased marginals the local bound is tighter than 2. A "loophole-free" CHSH test with biased outputs should compare S with the fixed-marginal bound, not with 2.

## Check against E8-A (kill criterion)
Real LLM run (`results/E8/ensayos_llm.csv`, 10,000 trials). Marginals α = (0.226, −0.535), β = (−0.177, 0.509). Exact local bound with these marginals: **S ∈ [−2.00, 1.46]**. Observed **S = −0.38**: inside. Every observed correlator is inside its Fréchet-Hoeffding interval. With marginals conditional on the remote setting (finite-sample signalling, all p > 0.1) the upper bound moves to 1.54. No error in data or bound. Numbers: [bound_E8A.json](bound_E8A.json).

F8 closed (kill criterion met).
