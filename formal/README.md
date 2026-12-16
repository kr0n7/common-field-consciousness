# formal/ · Lean 4 formalisation of the background-field model

Machine-checked core of [docs/12](../docs/12-mathematical-foundations.md) (tasks F1, F3, F4, F6, F7, F8, N1). Lean `v4.37.0-rc2`, Mathlib pinned in `lake-manifest.json`. No `sorry`; `CFC/Check.lean` prints the axioms of every main theorem (only `propext`, `Classical.choice`, `Quot.sound`).

```bash
lake exe cache get      # or build the needed part of Mathlib (~2,600 jobs, ~40 min on 4 CPUs)
lake build CFC.Basic
lake env lean CFC/Check.lean
```

| Theorem | Statement (informal) | Task |
|---|---|---|
| `F1_closure_invisible` | If the filter depends only on the physical state (closure, A1+A2), the output law does not depend on the field's law at all | F1 |
| `F1_constant_field_is_physics` | A constant field (A3+A4) is observationally identical to a field-free model with re-parameterised physics | F1 |
| `mask_count`, `mask_two_receivers` | A field added to uniform noise (one-time pad) leaves each output uniform and two receivers sharing it jointly uniform, for any field law and coupling | F2 (masking route) |
| `bit_mean_pair`, `trial_mean`, `bit_var`, `bit_var_masked`, `trial_var` | Alternating XOR mask: a bias e cancels exactly in the mean of every bit pair; each bit's variance becomes 1/4 − e² | GCP mechanics |
| `bg1_blind` | If an egg's conditional mean does not depend on the field state, the cross-egg covariance (E18's BG1) is exactly zero | E18 re-reading |
| `variance_channel`, `var_pos_of_two_values` | The cross-egg covariance of squared deviations equals (2m)²·Var(e²), strictly positive when e² takes two values | E21 prediction |
| `F3_nogo` | A model that is both N-invariant (background, 1 = 10) and additive (local) has all cross-couplings zero | F3 |
| `F3_additive_grows` | In the additive model with positive coupling, adding a receiver strictly raises the signal | F3 |
| `e21_degenerate`, `e21_identified`, `e21_mean_only` | E21's statistic cannot tell a field from a flat shared physical modulation; only a non-flat pair profile (distance, device type) breaks the degeneracy | Rule 9, E21 amendment 1 |
| `F4_consistent_iff`, `F4_monotone_nogo` | Φ-indexed collapse: an admissible coupling exists iff Γ·Φs ≤ B·Φb (exact, no rounding); with any monotone rate, a tested system with Φs ≥ Φb and bound B < Γ refutes dynamical relevance | F4 |
| `F6_support_invariance`, `F6_example` | Hoffman et al.'s Markov → decorated-permutation map depends only on the support graph; two kernels with the same support and different stationary laws get the same permutation | F6 |
| `F8_fh_upper`, `F8_fh_lower`, `F8_fh_upper_attained` | Any classical common-cause model with ±1 outcomes: −1 + \|α+β\| ≤ E[AB] ≤ 1 − \|α−β\| (Fréchet-Hoeffding with fixed marginals); the upper bound is attained | F8 |
| `chsh_det`, `F8_chsh_fixed_marginals` | CHSH of a common-cause model lies in [−2, 2] and inside the sum of the four Fréchet-Hoeffding bounds for its own marginals | F8 |
| `F7_obs_equiv`, `F7_masked_unidentifiable` | Equal output laws give equal values of every observable; a field added to uniform noise is indistinguishable from no field by any observable of the joint law | F7 |
| `F7_pair_law`, `F7_sign_blind` | Behind an alternating XOR mask the law of each bit pair depends on the bias only through e²: the sign of a bias field is unidentifiable at every moment order | F7 |
| `F7_slow_blind` | A zero-lag minus lagged statistic is exactly zero for field variation slower than its lag window | F7 |
| `N1_consistent_model` | An explicit model satisfies N-invariance, BG1 = 0 (compatible with E18) and a strictly positive variance channel: the axiom set is consistent and makes a new prediction | N1 |

Scope and limits (after adversarial review, 2026-12-14). Most theorems are short algebraic or definitional facts; their value is in fixing the model exactly, not in depth. In particular:
- `F1_closure_invisible` assumes the output does not depend on the field (A2 as stated) and concludes the law does not either: it formalises the definition of the "honest limit", it does not discover it.
- `bg1_blind` and `variance_channel` are identities about conditional moments that the user supplies; the link from the XOR mask to "conditional mean constant" uses `bit_mean_pair`/`trial_mean` (exact alternating mask, independent bits), and conditional independence of eggs given the field is a modelling assumption. The factor 16 = (2m/50)² with m = 100 pairs is in the prose, not in Lean.
- `N1_consistent_model` proves only the two covariance facts (zero mean-channel covariance, positive variance-channel covariance); Ax2, Ax4 and Ax6 are not instantiated as Lean statements. The model has no fixed scale: E21 bounds its parameter, it cannot refute it.
- `e21_degenerate` / `e21_identified` hold by construction of the profile models; they state the identifiability logic, nothing deeper.
- `dpOfRel` is our reconstruction of Hoffman et al.'s Definition 3 from the text; `F6_support_invariance` is proved for that reconstruction.
- `F3_nogo` shows background (N-invariant) and additive models are incompatible except with zero coupling; it does not by itself classify experiments.
- Finite state spaces, laws as weight functions; weights are required to sum to 1 (non-negativity where stated).
- F7 and F8 (2026-12-16): `F7_*` are one-line consequences of the earlier identities plus the remark that any observable is a function of the output law; their value is the classification they support (docs/12 §9), not depth. `F8_*` are the textbook Fréchet-Hoeffding and CHSH bounds, proved for finite common-cause models; that the exact linear-programme bound equals the capped Fréchet-Hoeffding sum is checked numerically (code/F8), not proved.
