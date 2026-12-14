# E21 results: variance channel of a shared background field in GCP 1 (H23)

Preregistration: [preregistro/E21-variance-channel-gcp.md](../../preregistro/E21-variance-channel-gcp.md) (PR #63) and [amendment 1](../../preregistro/E21-amendment1-identifiability.md) (PR #66, before the test step). Code: [code/E21](../../code/E21/). Formal basis: [formal/](../../formal/README.md) sections 3-4 and 7.

## Verdict
**Null.** 1,000 fresh GCP 1 days (118 skipped: missing files or < 10 valid eggs), E18 days excluded. Zero-lag minus lagged (1-300 s) cross-egg covariance of u = z² − 1: mean day excess −9.1 × 10⁻⁶ (95 % CI −3.3 × 10⁻⁵ to 1.5 × 10⁻⁵), t = −0.73, one-sided p = 0.77; sign-flip p = 0.77. Exact numbers in [resultado.json](resultado.json); per day-hour values in `gcp1_u_day_hour_summary.csv.gz`.

## Bound
One-sided 95 % upper bound on 16·Var(e²): 1.14 × 10⁻⁵. Under three stated assumptions (e² with coefficient of variation 1, equal coupling for all eggs, normal approximation), a shared raw-bit bias field has rms amplitude **e ≤ 0.029**. Second route: analytic (1.14 × 10⁻⁵ / 16)^(1/4) = 0.0290. Scope: the statistic subtracts lags 1-300 s, so the bound covers only the part of e² that varies faster than ~300 s; slower variation cancels and is not bounded here. With a different coefficient of variation the bound on e changes and is not defined when e² is constant.

## Checks
- Two routes (amendment 1): FFT pipeline vs direct lagged matrix products (the amendment says "direct loop over pairs"; implemented as per-lag matrix products over all egg pairs, which is the same sum without FFT; declared deviation) on 20 random day-hours, max relative error 5.6 × 10⁻¹¹. Pass ([check_routes.json](check_routes.json)). Run before the test step; result reported here, not in the amendment.
- `n_days` in the JSON counts processed days; all 1,000 gave finite excesses.
- By year: no year stands out beyond its own noise (largest |excess| 2.4 × 10⁻⁴ in 2023, few days in recent years as the network shrank).
- The per-pair (identifiability) analysis was conditional on a pass and was not run.

## What it means
- For eggs with an exactly alternating mask (PEAR, Orion) a constant bias cancels in each bit pair, so E18's mean channel cannot see a bias field there; this is an arithmetic identity (`bit_mean_pair`, `trial_mean`) under independent bits. Mindsong eggs use a balanced 560-bit mask that is not balanced within a 200-bit trial, so their mean channel is not blind; E18 was null there too. A by-device analysis was not run (device metadata not obtained).
- Within those limits, the fast (< 300 s) variance channel is null with the bound above. Slow variance modulation and Mindsong-specific mean effects remain only bounded by E18 as it stands.
- Remaining REG route: data before the XOR mask (raw bits), which GCP does not publish. With them the mean channel would reach biases near 10⁻⁴.
- H23: 1-3 % → 0.5-2 % (scope: fast-varying shared bias, PEAR/Orion-dominated network).
