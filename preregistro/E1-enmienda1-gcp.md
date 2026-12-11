# Preregistration E1, amendment 1: confirmatory analysis on public GCP data

> English translation. The frozen original (Spanish) is [es/E1-enmienda1-gcp.md](es/E1-enmienda1-gcp.md); the SHA-256 cited in the results refers to that file. If the two differ, the Spanish original is the record of what was fixed before data.

Amendment to [E1-rng-intencion.md](E1-rng-intencion.md). It replaces our own RNG with the public data of the Global Consciousness Project RNG network (GCP 1, `global-mind.org/data/eggsummary/`). It is fixed in full before downloading any data.

- **Status:** fixed 2026-12-11, before downloading data. The SHA-256 hash of this file is published with the results.
- **Reference protocol:** [docs/05-experimentos.md](../docs/05-experimentos.md#e1-rng--intención-mini-gcp-casero)
- **Data seen before fixing:** only the directory index (which days exist: GCP 1 has daily files `basketdata-YYYY-MM-DD.csv.gz` up to 2025-10-31) and the size of one file. No egg value.

## 1. Hypotheses
- **H1-GCP (confirmatory, one-sided):** during scheduled mass-attention events, the network variance (Stouffer Z per second, squared) exceeds its expected value. This is the GCP "formal" hypothesis, applied to events not analysed in its formal series (closed in 2015).
- Reference effect (GCP formal series 1998-2015, ~500 events, Z ≈ 7.3): δ ≈ 0.33 of Z per event.

## 2. Events (fixed now, objective rule)
Rule: events with a start time fixed in advance, massive live worldwide audience, between 2016-01-01 and 2025-10-31 (data coverage), fixed window from the scheduled time. No unscheduled events (attacks, disasters, elections), because their start and window would be a post hoc choice.

| # | Event | UTC window |
|---|---|---|
| 1-10 | New Year 2016 to 2025 | For each whole time zone UTC−10 … UTC+12 (23 zones): local midnight ± 5 min (600 s). 13,800 s per year |
| 11 | 2018 World Cup final (Moscow) | 2018-07-15 15:00-17:00 |
| 12 | 2022 World Cup final (Lusail) | 2022-12-18 15:00-17:00 |
| 13 | Rio 2016 Olympics opening | 2016-08-05 23:00 - 08-06 02:00 |
| 14 | PyeongChang 2018 Winter Olympics opening | 2018-02-09 11:00-14:00 |
| 15 | Tokyo 2020 Olympics opening | 2021-07-23 11:00-14:00 |
| 16 | Beijing 2022 Winter Olympics opening | 2022-02-04 12:00-15:00 |
| 17 | Paris 2024 Olympics opening | 2024-07-26 17:30-20:30 |
| 18 | Funeral of Elizabeth II | 2022-09-19 10:00-12:00 |
| 19 | Coronation of Charles III | 2023-05-06 10:00-12:00 |
| 20 | Funeral of Pope Francis | 2025-04-26 08:00-10:00 |
| 21 | 2017 US total eclipse | 2017-08-21 17:25-19:25 (maximum ± 1 h) |
| 22 | 2024 North America total eclipse | 2024-04-08 17:17-19:17 (maximum ± 1 h) |

Openings: 3 h from the scheduled time. Finals, funerals, coronation: 2 h.

## 3. Data and cleaning
- Source: GCP 1 daily files. Data row = second; value of each egg = sum of 200 bits (expected 100, variance 50).
- Valid value: integer in [0, 200]; otherwise that egg-second is discarded.
- Rotten egg (per egg and day, computed over the whole day, not the window): the egg is excluded that day if |z of its mean| > 5 or |z of its variance| > 5 (sample variance against 50, z = (s²/50 − 1)·√((n−1)/2)), or if it has < 3,600 valid seconds.
- Valid second: ≥ 10 valid eggs.
- Missing data: an event with < 50 % valid seconds is excluded and reported.

## 4. Statistic
- Per second: z_i = (x_i − 100)/√50; Zs = Σz_i/√N.
- Per event: Z_e = Σ_t (Zs² − 1) / √(2T), T = valid seconds.
- Combined: Z_comb = ΣZ_e/√E (Stouffer, equal weights).

## 5. Controls and primary test
- **Control windows:** same UTC time structure shifted by ±7k days, k = 1…10 (20 per event; same weekday). A control that falls ≤ 1 day from any listed event or lacks sufficient data (same rule as point 3) is discarded.
- **Primary test (a single one):** empirical p = fraction of 10,000 null combinations (for each event, one of its control windows at random; seed 20261211) with Z_comb_null ≥ observed Z_comb. α = 0.05 one-sided. It calibrates any deviation from the theoretical variance or any daily/weekly cycle.
- **Pipeline positive control:** on control windows, inject a bias giving δ = 0.33 per event and check that it is recovered (empirical power).
- **Declared power:** with E = 22 and δ = 0.33, E[Z_comb] ≈ 1.55; power ≈ 0.46 at α = 0.05. A null does not exclude an effect of GCP size; it is quantified with the Bayes factor.

## 6. Bayes factor
- On Z_cal = (Z_comb − null_mean)/null_sd, with mean and standard deviation of the 10,000 null combinations.
- H0: δ = 0. H1: δ ~ Normal(0.33; 0.10²) truncated to δ > 0 (replication prior taken from the GCP formal series). Z_cal ~ Normal(δ·√E, 1).
- Reading: BF10 > 3 supports H1; BF10 < 1/3 supports H0; in between, inconclusive.

## 7. Decision
- p_emp < 0.05 → replication of the GCP effect on new events.
- p_emp ≥ 0.05 and BF10 < 1/3 → evidence against an effect of GCP size.
- Otherwise → inconclusive.

## 8. Secondary and exploratory
- **GCP 2 (IONS, gcp2.net):** only if it offers raw per-second, per-device data for events 2-22 after its launch; same analysis, reported separately. If it only publishes derived "coherence", it is declared not evaluable.
- Exploratory (reported as such): Z_e per event and per category; theoretical p of Z_comb; sensitivity to a minimum of 20 eggs per second; correlation statistic between pairs of eggs.

## 9. Publication
- Script `code/E1/`, list of downloaded files with SHA-256, per-event results and nulls in `results/E1/`, hash of this preregistration.
