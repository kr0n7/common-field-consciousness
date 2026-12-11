# E1 amendment 1: results on public GCP 1 data

Preregistration: [preregistro/E1-enmienda1-gcp.md](../../preregistro/E1-enmienda1-gcp.md) (English translation). The frozen original is [preregistro/es/E1-enmienda1-gcp.md](../../preregistro/es/E1-enmienda1-gcp.md) (SHA-256 `d3e7aab103dc9ace48e8787d0806fe0df0ed9e71292fad6aedcfcf264b627d74`, merged in PR #19 before downloading data). Code: [code/E1/gcp_e1.py](../../code/E1/gcp_e1.py). Data: `global-mind.org/data/eggsummary/`, downloaded 2026-12-11; hashes in `ficheros_sha256.txt`.

## Primary
| | Value |
|---|---|
| Valid events (E) | 14 of 22 |
| Combined Z (Stouffer) | 0.62 |
| Empirical p (10,000 combinations of controls) | **0.16** |
| Mean / SD of the empirical null | −0.28 / 0.92 |
| Calibrated Z | 0.98 |
| BF10 (prior δ ~ N(0.33; 0.10)) | **1.47** |
| Realised power (δ = 0.33 injected, E = 14) | 0.38 |
| Preregistered decision | **Inconclusive** |

It does not replicate the GCP effect at α = 0.05; nor is there evidence against it (BF10 between 1/3 and 3).

## Exclusions (preregistered rules)
- 6 New Years: the 31 December files (2015, 2018, 2020-2023) are missing on the server → < 50 % of seconds.
- Paris 2024 and 2024 eclipse: the network had 8-9 eggs (< 10 per second).
- Data gaps on the server: 54 days of 644 (mostly Nov-Dec 2018, 2021, 2023).

## Per event
| Event | Category | Seconds | Z_e | Controls | Mean of controls |
|---|---|---|---|---|---|
| NY2017 | new year | 13800 | 0.26 | 20 | 0.14 |
| NY2018 | new year | 13800 | −0.49 | 20 | −0.07 |
| NY2020 | new year | 13800 | −0.19 | 20 | 0.13 |
| NY2025 | new year | 13800 | −0.17 | 19 | −0.27 |
| WC2018 | world cup | 7200 | 0.43 | 19 | −0.45 |
| WC2022 | world cup | 7200 | 1.32 | 19 | −0.26 |
| OG2016 | olympics | 10800 | −1.23 | 20 | 0.22 |
| OW2018 | olympics | 10800 | 0.93 | 20 | −0.16 |
| OG2020 | olympics | 10800 | 0.56 | 20 | 0.12 |
| OW2022 | olympics | 10800 | −0.33 | 14 | −0.26 |
| FUN_ISABEL2 | ceremony | 7200 | 0.60 | 20 | −0.23 |
| CORON_CARLOS3 | ceremony | 7200 | 0.54 | 20 | 0.20 |
| FUN_FRANCISCO | ceremony | 7200 | −0.14 | 16 | −0.06 |
| ECL2017 | eclipse | 7200 | 0.19 | 20 | −0.10 |

Excluded: NY2016, NY2019, NY2021-NY2024, OG2024, ECL2024. Full detail in `resultado.json`.

## Exploratory
- Minimum of 20 eggs per second (`resultado_min20.json`): only 7 valid events; Z = −0.03, p_emp = 0.48, BF10 = 0.72.
- By category (no test): ceremonies and world cups positive, New Years and Olympics mixed. With 2-4 events per category it is not interpretable.
- The GCP 1 network has shrunk (≈ 25 eggs in 2018, ≈ 9-12 in 2024-2025): future analyses on GCP 1 lose power.

## Secondary: GCP 2 (IONS)
Not evaluable. `gcp2.net` only publishes per-minute "coherence" (3,600 s moving window) per device and per network, not raw per-second data (see `gcp2.net/docs/data_download_calculations.pdf`). Contacting IONS for raw data would be the next step.

## Reproduce
```
cd code/E1 && python gcp_e1.py --data data --out ../../results/E1
```
Downloads ~1.2 GB (589 daily files); ~2.5 min on 4 CPUs.
