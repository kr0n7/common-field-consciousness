# E18 · Background-field signatures in global RNG networks (2026-12-11)

**Line A, background-field model** ([docs/11](../../docs/11-background-field.md)). Preregistration: [preregistro/E18-background-field-rng.md](../../preregistro/E18-background-field-rng.md) (merged in PR #45 before download as E15, renumbered E18 after a collision; SHA-256 of the merged original `2d947470…3fef`). Code: [code/E18/bg_field.py](../../code/E18/bg_field.py).

Data: 1,000 random GCP 1 days (1998-2025; 80 drawn dates skipped: file missing on the server or connection reset, listed in `gcp1_days_skipped.txt`), egg cleaning as E1 amendment 1; GCP 2 Global Network per-second coherence, 23,273 hours (2024-03 to 2026-11).

## Results
| Test | Statistic | Result | Preregistered decision |
|---|---|---|---|
| **BG1** simultaneity (GCP 1): mean pairwise product of distant eggs at lag 0 minus lags 1-300 s | −1.4 × 10⁻⁵ (95 % CI −2.6 × 10⁻⁵ to −0.2 × 10⁻⁵), one-sided p 0.99 (t), 0.99 (sign flip) | no positive simultaneous coupling | **null** |
| **BG2** sidereal modulation (GCP 1) | sidereal F p 0.42; solar p 0.51; anti-sidereal p 0.63 | no modulation | **null** |
| **BG2-R** sidereal modulation (GCP 2) | sidereal F p 0.66; solar p 0.15; anti-sidereal p 0.22; k = 1 phase 8.4 h away from GCP 1 | no modulation, no phase agreement | **null** |

## Reading
- **No simultaneity between distant detectors.** The whole 95 % CI lies below zero, so the data exclude any positive simultaneous coupling between eggs at this precision (SE 6 × 10⁻⁶ in correlation units). For scale, the GCP's claimed event effect corresponds to a mean pairwise correlation of ~10⁻⁴ during events; a background field acting at all times would have had to be at least ~50 times weaker than that to escape this test.
- **Unexpected sign.** The zero-lag excess is slightly *negative* (two-sided p ≈ 0.02; not predicted, not preregistered as a test). It is consistent with the negative means of the empirical nulls in E1 (GCP 1 −0.28, GCP 2 −0.31) and with the negative mean of GCP 2 control windows. The sign varies across years, so the most likely cause is technical (egg hardware or how per-second trials are timestamped and aggregated). It is a point for anyone using GCP network variance: its baseline is not exactly zero.
- **No cosmic orientation.** Neither network shows sidereal modulation, solar or anti-sidereal artifacts are also absent, and the two networks do not agree in phase. The exploratory comparison with Spottiswoode's 13.5 h local sidereal time is not meaningful when there is no modulation.
- Together with E3-P (simultaneous brains, null) this constrains a *time-varying* background field from both sides, physical detectors and brains. A constant background field, or one that acts only through a brain's filter (E14, H16), is not reached by these tests.

## Credence
- H20 (background field leaves simultaneity or sidereal signatures in physical detectors): 3-8 % before the test (no prior evidence) → **1-3 %**.

## Files
`resultado.json` (all statistics), `gcp1_day_hour_summary.csv.gz` (c₀, mean of lags 1-300 and pair counts per day-hour), `gcp2_hours.npz` (hourly sums and counts), `gcp1_days_skipped.txt`. Full lag arrays are regenerated with `python code/E18/bg_field.py gcp1 --data <dir> --out <dir>` (downloads ~5 MB per day and deletes it after use; ~25 min), then `gcp2` and `test`.
