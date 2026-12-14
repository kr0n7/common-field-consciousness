# E21 results: variance channel of a shared background field in GCP 1 (H23)

Preregistration: [preregistro/E21-variance-channel-gcp.md](../../preregistro/E21-variance-channel-gcp.md) (PR #63) and [amendment 1](../../preregistro/E21-amendment1-identifiability.md) (PR #66, before the test step). Code: [code/E21](../../code/E21/). Formal basis: [formal/](../../formal/README.md) sections 3-4 and 7.

## Verdict
**Null.** 1,000 fresh GCP 1 days (118 skipped: missing files or < 10 valid eggs), E18 days excluded. Zero-lag minus lagged (1-300 s) cross-egg covariance of u = z² − 1: mean day excess −1.0 × 10⁻⁵ (95 % CI −3.5 × 10⁻⁵ to 1.5 × 10⁻⁵), t = −0.73, one-sided p = 0.77; sign-flip p = 0.77. Exact numbers in [resultado.json](resultado.json); per day-hour values in `gcp1_u_day_hour_summary.csv.gz`.

## Bound
One-sided 95 % upper bound on 16·Var(e²): 1.14 × 10⁻⁵. If e² has coefficient of variation 1, a shared raw-bit bias field has rms amplitude **e ≤ 0.029** (2.9 % of the bit probability). Second route: analytic (1.14 × 10⁻⁵ / 16)^(1/4) = 0.0290, same value.

## Checks
- Two routes (amendment 1): FFT pipeline vs direct lagged matrix products on 20 random day-hours, max relative error 5.6 × 10⁻¹¹. Pass ([check_routes.json](check_routes.json)).
- By year: no year stands out beyond its own noise (largest |excess| 2.4 × 10⁻⁴ in 2023, few days in recent years as the network shrank).
- The per-pair (identifiability) analysis was conditional on a pass and was not run.

## What it means
- Together with E18 (mean channel), both channels of GCP 1 are now closed for a shared bias-type field acting on the noise source: the mean channel is blind to it by construction (Lean `bg1_blind`), and the variance channel, the only one left, is null with the bound above.
- Remaining REG route: data before the XOR mask (raw bits), which GCP does not publish. With them the mean channel would reach biases near 10⁻⁴.
- H23: 1-3 % → 0.5-2 %.
