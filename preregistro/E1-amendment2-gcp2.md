# Preregistration E1, amendment 2: confirmatory test on public GCP 2.0 network coherence

Line A (common field). Amendment of [E1-rng-intencion.md](E1-rng-intencion.md), following [E1-enmienda1-gcp.md](E1-enmienda1-gcp.md) (GCP 1: inconclusive, p 0.16, BF10 1.47). Fixed in full before downloading any data value.

- **Status:** fixed 2026-12-11, before downloading data. The SHA-256 of this file is published with the results.
- **Why an amendment:** amendment 1 declared GCP 2 "not evaluable" because only per-minute device coherence seemed public. The GCP 2 download page also offers **per-second Network Coherence for the Global Network** (`gcp2.net/data-results/data-download`, monthly CSV), with ~350 devices (4 RNGs each) instead of GCP 1's 9-12 eggs. Its documentation describes it as the GCP 1 "Network Variance" (Bancel & Nelson 2008), whose cumulative sum is compared to a χ² envelope with one degree of freedom per second.
- **Seen before fixing:** the download form, the documentation PDF, the exclusion-date list, and HTTP headers/sizes of three monthly files (2024-06, 2025-06, 2026-01; deleted unopened) to check availability. No coherence values.

## 1. Hypothesis
- **H1-GCP2 (confirmatory, one-sided):** during scheduled events of mass attention, the per-second Network Coherence of the GCP 2 Global Network is higher than in matched control windows.
- Reference effect (GCP 1 formal series): δ ≈ 0.33 in Z per event.

## 2. Events (fixed now, objective rule: scheduled start, mass live worldwide audience, inside GCP 2 coverage, Dec 2023 - Nov 2026)
| # | Event | Window UTC |
|---|---|---|
| 1-3 | New Year 2024, 2025, 2026 | for each whole time zone UTC−10 … UTC+12 (23 zones): local midnight ± 5 min (600 s); 13,800 s per year |
| 4 | Total solar eclipse North America | 2024-04-08 17:17-19:17 (maximum ± 1 h) |
| 5 | UEFA Euro 2024 final (Berlin) | 2024-07-14 19:00-21:00 |
| 6 | Paris 2024 Olympics opening | 2024-07-26 17:30-20:30 |
| 7 | US presidential inauguration | 2025-01-20 17:00-19:00 |
| 8 | Funeral of Pope Francis | 2025-04-26 08:00-10:00 |
| 9 | Inauguration Mass of Pope Leo XIV | 2025-05-18 08:00-10:00 |
| 10 | Milano-Cortina 2026 Winter Olympics opening | 2026-02-06 19:00-22:00 |
| 11 | FIFA World Cup 2026 final (New Jersey) | 2026-07-19 19:00-21:00 |
| 12 | Total solar eclipse Europe | 2026-08-12 16:46-18:46 (maximum ± 1 h) |

Same categories and window lengths as amendment 1 (openings 3 h; finals, ceremonies 2 h; eclipses maximum ± 1 h).

## 3. Data and cleaning
- Source: monthly `GCP2_Network_Coherence_Global_Network_YYYY_MM.csv.zip`, columns `epoch_time_utc, network_coherence, active_devices`. All months needed for events and controls are downloaded; SHA-256 of every file is published.
- Valid second: numeric `network_coherence` and `active_devices` ≥ 10, outside the official exclusion dates (`gcp2.net/data-results/display-exclusion-dates`, as listed on 2026-12-11).
- An event or control window with < 50 % valid seconds is excluded and reported.

## 4. Statistic
- Per window: Z_e = Σ_t NC_t / √(2T), T = valid seconds (exact if NC_t = Zs² − 1; otherwise the empirical null below calibrates it).
- Combined: Z_comb = Σ Z_e / √E (Stouffer, equal weights).

## 5. Controls and primary test (identical to amendment 1)
- **Control windows:** same UTC time structure shifted by ±7k days, k = 1…10 (20 per event; same weekday). A control within ≤ 1 day of any listed event, or lacking data, is discarded.
- **Primary test (a single one):** empirical p = fraction of 10,000 null combinations (per event, one of its controls at random; seed 20261211) with Z_comb_null ≥ observed. α = 0.05 one-sided.
- **Pipeline positive control:** inject δ = 0.33 per event into control windows and report recovery (empirical power).

## 6. Bayes factor
- As amendment 1: Z_cal = (Z_comb − null mean)/null SD; H1: δ ~ Normal(0.33; 0.10²) truncated > 0; Z_cal ~ Normal(δ√E, 1). BF10 > 3 supports H1; < 1/3 supports H0.

## 7. Decision
- p_emp < 0.05 → replication of the GCP effect on a new, ~30× larger network.
- p_emp ≥ 0.05 and BF10 < 1/3 → evidence against an effect of GCP size.
- Otherwise → inconclusive.

## 8. Secondary (reported, no separate decision)
- **Pooled GCP 1 + GCP 2:** Stouffer of the calibrated Z of amendment 1 (E = 14) and of this amendment, weighted by √E; BF10 with the same prior and E = 14 + E_GCP2.
- **Null calibration:** mean and SD of Z_e over all control windows (is NC_t ≈ Zs² − 1?).
- Exploratory: Z_e per event and category; dose (mean `active_devices`) vs Z_e.
