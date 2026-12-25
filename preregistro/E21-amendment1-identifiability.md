# E21 amendment 1: identifiability and two-route check (before the test step)

- **Status:** fixed 2026-12-14, before the test step. Applied in the E21 run (null, one-sided p = 0.77): the two-route check passed before the test step, and the per-pair identifiability analysis, conditional on a pass of the primary test, was not run. See [results/E21](../results/E21/README.md).

Fixed 2026-12-14 while the GCP 1 days were downloading and **before** `variance_channel.py test` (the only step that computes the day excesses and the test) was run. Applies method rules 9 and 10 of [docs/02](../docs/02-marco-de-trabajo.md).

## 1. Identifiability (rule 9), Lean-checked
`formal/CFC/Basic.lean` section 7:
- `e21_degenerate`: a shared **physical** modulation of the noise with a flat pair profile is observationally identical to the background-field model on every pair. `e21_mean_only`: the E21 statistic (pair average) cannot separate them.
- `e21_identified`: the degeneracy breaks only through the **pair profile**: if a physical cause depends on a pair feature (distance class, device-type match) with two different values, no flat (field) profile reproduces it.

Consequence, fixed now: a pass of the primary test is a **detection** of shared variance co-modulation, not evidence of a field. A field reading additionally requires a flat profile over pair features (device-type match and, if egg coordinates can be obtained from a public source, distance classes < 1,000 km, 1,000-5,000 km, > 5,000 km), tested as: weighted regression of per-pair zero-lag excess on pair features, field reading allowed only if the feature terms are jointly non-significant (p ≥ 0.05) **and** the primary test passes. Per-pair statistics require re-processing the same 1,000 days; this is done only if the primary test passes. If no public egg metadata exist, the field reading is declared not identifiable and only detection is reported.

## 2. Two independent routes (rule 10)
The day excess is computed by the FFT pipeline (E18 code) and, independently, by a direct O(T·L·k²) loop over egg pairs on a random subsample of 20 day-hours (seed 20261214). The two must agree to relative error < 10⁻⁸ on c_0 and on the mean over lags; otherwise the test is not run until the discrepancy is explained.

## 3. Unchanged
Hypothesis, data, primary statistic, α and decision rule of the original preregistration.

