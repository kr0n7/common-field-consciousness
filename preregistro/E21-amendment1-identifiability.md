# E21 amendment 1: identifiability and two-route check (before the test step)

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

## 4. Two-route check result (run before the test step)
20 random day-hours from the processed days: maximum relative error FFT vs direct lagged matrix products 1.6 × 10⁻¹³ (c_0) and 5.6 × 10⁻¹¹ (lag mean). Pass. Output: `results/E21/check_routes.json` (published with the results).
