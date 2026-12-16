# E26 results: replication of the E21 variance-channel test on disjoint GCP 1 days (H28)

Preregistration: [preregistro/E26-variance-channel-replication.md](../../preregistro/E26-variance-channel-replication.md) (PR #79, before any download). Code: [code/E26/replicate.py](../../code/E26/replicate.py) (frozen E21 pipeline; only the day sampler and seed change). Data option 2 (disjoint GCP 1 days); [search.md](search.md).

## Verdict
**Null.** 1,000 GCP 1 days drawn with seed 20261215, excluding the 1,000 E21 days and the 33 E1 event days (overlap with E21: 0 days); 93 skipped (25 missing files, 10 transient connection resets handled as in E21, 58 with < 10 valid eggs). Zero-lag minus lagged (1-300 s) cross-egg covariance of u = z² − 1: mean day excess 2.5 × 10⁻⁶ (95 % CI −2.1 × 10⁻⁵ to 2.6 × 10⁻⁵), t = 0.21, one-sided p = 0.42; sign-flip p = 0.41. [resultado.json](resultado.json); per day-hour values in `gcp1_u_day_hour_summary.csv.gz`.

## Bound
One-sided 95 % upper bound on 16·Var(e²): 2.2 × 10⁻⁵ → rms shared raw-bit bias **e ≤ 0.034** (same three assumptions as E21: CV(e²) = 1, equal coupling, normal approximation; fast < 300 s component only).
Exploratory, not preregistered: E21 + E26 pooled (2,000 disjoint days) give e ≤ 0.029.

## Checks
- Two routes (E21 amendment 1) on 20 random E26 day-hours, before the test step: max relative error 1.6 × 10⁻¹². Pass ([check_routes.json](check_routes.json)).
- By year: largest |excess| 2.3 × 10⁻⁴ (2024, few eggs left), within its own noise.
- The pair-profile analysis was conditional on a pass and was not run.

## Deviations
- Option 3 search not run before download (see [search.md](search.md)).
- E21 excluded E18 days; the E26 preregistration lists only E21 and E1 event days, so E18 days were eligible. E18 used the mean channel (z), not u.
- Sampling: seeded permutation of the full eligible pool, first 1,000 usable days (E21 drew 1,200 candidates); same rule, no cap.

## Consequence (preregistered decision rule)
E21 null + E26 null on option 2: the variance-channel route is **closed for GCP 1**. H23/H28 → ≤ 0.5 %. Reopens if GCP 2 per-device raw data or pre-XOR raw bits become public. What no GCP-type experiment can reach is listed in the F7 map ([docs/12 §9](../../docs/12-mathematical-foundations.md)).
