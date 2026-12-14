# formal/ · Lean 4 formalisation of the background-field model

Machine-checked core of [docs/12](../docs/12-mathematical-foundations.md) (tasks F1, F3, N1). Lean `v4.37.0-rc2`, Mathlib pinned in `lake-manifest.json`. No `sorry`; `CFC/Check.lean` prints the axioms of every main theorem (only `propext`, `Classical.choice`, `Quot.sound`).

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
| `N1_consistent_model` | An explicit model satisfies N-invariance, BG1 = 0 (compatible with E18) and a strictly positive variance channel: the axiom set is consistent and makes a new prediction | N1 |

Scope: finite state spaces, laws as weight functions; conditional independence of receivers given the field is part of the model definition, not derived from measure theory.
