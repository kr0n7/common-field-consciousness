# Preregistration E29: information geometry of the introspection channel, predictions before E5 amendment 5 (H31)

- **Status:** preregistered 2026-12-15, **before** E5 amendment 5 (localisation read from activations) is fixed or run. Predictions are scored after it.
- **Line:** B (AI vs human minds), formal companion of E5 (issue #70 item 3). Separate from Line A.

## 1. Model
Treat an E5 trial as a channel: injected concept C (uniform over K = 50) → internal state at layer ℓ (H_ℓ) → final residual stream (H_L) → verbal report R. By the data-processing inequality, I(C; R) ≤ I(C; H_L) ≤ I(C; H_ℓ) for ℓ < L along the forward path, and by Fano's inequality the identification accuracy of any reader of X is bounded by I(C; X): P_correct ≤ (I(C; X) + 1) / log₂ K.

## 2. Hypothesis
- **H31:** the E5 introspection profile is the profile of a lossy channel whose bottleneck is the last layers: (P1) verbal identification accuracy never exceeds the accuracy of the best linear probe for C at the last layer read on the same trials (bound from the DPI applied to accuracies of the optimal readers, within CI); (P2) probe accuracy for the injected **position** (localisation, 10 sentences) is above chance in middle layers and falls toward chance at the last layer, in both Gemma3-27B and OLMo-3.1-32B; (P3) at equal α, a lower-bit quantisation (Q2_K vs Q4_K_M, OLMo) lowers mid-layer probe accuracy for C by ≥ 5 points; (P4) detection (yes/no) survives where identification fails because a 1-bit report needs I(C; H_L) far below log₂ K: detection signal persists when last-layer probe accuracy for C is ≤ 15 %.
- Prior credence (AI): 50-65 % that at least three of the four predictions hold.

## 3. Scoring (fixed now)
Each prediction is scored true/false on E5 amendment 5 data with the probes and splits that amendment preregisters (5-fold over concepts, chance 1/K and 1/10). P1 uses the existing amendment 4 trials too: identification 1/200 vs last-layer probe accuracy. P3 needs the Q2_K and Q4_K_M OLMo runs at α = 4 (both exist for detection; probes are re-run). A prediction that cannot be scored because amendment 5 lacks the data is reported as "not scored", not as false.

## 4. Decision rules
- **H31 supported:** ≥ 3 of P1-P4 true and none false (unscored allowed).
- **H31 refuted:** P1 false (identification beats the last-layer probe: the report would use information the probe misses, so the linear-bottleneck model is wrong) or ≥ 2 predictions false.

## 5. Identifiability (rule 9)
A low last-layer probe accuracy can mean the information is absent or non-linearly coded. An MLP probe (1 hidden layer, 256 units) is run as the second route at the last layer; P1 is scored against the better of the two probes.

## 6. Stopping rule
- **Closes:** H31 refuted.
- **Reopens:** n/a (scored once per E5 amendment; predictions for later amendments are registered before each).

## 7. Cost
Formal part: none. Scoring: probe runs on activations already extracted by E5 amendment 5.
