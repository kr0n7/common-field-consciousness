# E1 amendment 2: results on public GCP 2.0 network coherence (2026-12-11)

**Line A (common field).** Preregistration: [preregistro/E1-amendment2-gcp2.md](../../../preregistro/E1-amendment2-gcp2.md) (merged in PR #42 before any data value was downloaded; SHA-256 `2532c991…fb20`). Code: [code/E1/gcp2_e1.py](../../../code/E1/gcp2_e1.py). Data: 33 monthly files of per-second Global Network coherence from `gcp2.net/data-results/data-download`, downloaded 2026-12-11; hashes in `ficheros_sha256.txt`. Coverage starts 2024-03-14 (earlier months return "file not found").

## Primary
| | Value |
|---|---|
| Valid events (E) | 10 of 12 |
| Combined Z (Stouffer) | 0.66 |
| Empirical p (10,000 combinations of controls) | **0.15** |
| Mean / SD of the empirical null | −0.31 / 0.91 |
| Calibrated Z | 1.06 |
| BF10 (prior δ ~ N(0.33; 0.10)) | **1.67** |
| Realised power (δ = 0.33 injected, E = 10) | 0.32 |
| Preregistered decision | **Inconclusive** |

**Pooled with GCP 1 (amendment 1, secondary):** E = 24, Z = 1.43, p = 0.076, BF10 = 2.48: still inconclusive (BF between 1/3 and 3).

## Exclusions (preregistered rules)
- NY2024: before GCP 2 data coverage.
- Paris 2024 opening: the server has no data from 2024-07-25 07:00 to 2024-07-28 17:25 UTC (gap in the published file).

## Per event
| Event | Category | Seconds | Z_e | Controls | Mean of controls | Mean devices |
|---|---|---|---|---|---|---|
| NY2025 | new year | 13800 | 0.31 | 19 | −0.16 | 324 |
| NY2026 | new year | 13800 | 0.16 | 19 | −0.09 | 356 |
| ECL2024 | eclipse | 7140 | −0.24 | 11 | 0.10 | 233 |
| EURO2024 | final | 7200 | 1.29 | 20 | 0.02 | 276 |
| INAUG2025 | ceremony | 7200 | 0.76 | 19 | −0.26 | 335 |
| FUN_FRANCIS | ceremony | 7200 | −0.96 | 19 | −0.41 | 353 |
| LEO14 | ceremony | 7200 | −0.27 | 19 | −0.14 | 347 |
| OW2026 | olympics | 10800 | 1.45 | 19 | −0.17 | 384 |
| WC2026 | final | 7200 | 0.06 | 20 | 0.06 | 408 |
| ECL2026 | eclipse | 7200 | −0.46 | 20 | 0.06 | 403 |

## Null calibration (secondary)
Over 185 control windows, Z_e has mean −0.11 and SD 0.94: the per-second coherence behaves close to Zs² − 1 (expected 0 and 1), with a slight negative offset that the empirical null absorbs.

## Reading
- A network ~30 times larger than GCP 1 in 2024-2025 does not make the effect clearer: the per-event Z values are of the same size and sign mix as in GCP 1. Six of ten events are positive; the two largest are sports/olympic openings (Euro 2024 final, Milano-Cortina 2026).
- With 10 events the test has power 0.32 for an effect of GCP size, so a null does not rule it out, and the data do not favour H0 either (BF10 1.67). Pooling both networks (24 events) moves towards H1 (BF10 2.48) without reaching the preregistered threshold of 3.
- GCP's own claim that more devices give clearer effects is not supported here: per-event Z does not grow with the number of devices (233-408 devices; Spearman ρ = −0.20, p = 0.58, 10 events).
- Credence H1 (strong common field): no change (2-5 %).

Run: `python code/E1/gcp2_e1.py --data <monthly zips> --out results/E1/gcp2 --e1 results/E1/resultado.json`.
