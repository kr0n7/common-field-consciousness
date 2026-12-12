# Preregistration E18: background-field signatures in global RNG networks (H20)

Line A (common field, background model). Rationale: [docs/11-background-field.md](../docs/11-background-field.md). Fixed in full before downloading any data used here.

- **Renumbered** from E15/H17 to E18/H20 on 2026-12-11 after a numbering collision with a parallel preregistration (PR #46); content unchanged. SHA-256 of the file as merged in PR #45: `2d947470…3fef`.
- **Status:** fixed 2026-12-11, before download. SHA-256 of this file published with the results.
- **Data already seen:** the GCP 1 days used in E1 amendment 1 (event windows and their controls, ~640 days) and GCP 2 event/control windows from E1 amendment 2. Neither analysis computed lagged correlations or any time-of-day/sidereal statistic. The GCP 1 sample below is drawn afresh; days that overlap with amendment 1 are kept (declared).

## 1. Hypotheses (H20: a background field that acts on physical detectors, independent of minds)
- **BG1 (simultaneity, confirmatory, one-sided):** the mean pairwise product of standardized egg outputs at zero lag exceeds its mean at lags 1-300 s.
- **BG2 (cosmic orientation, confirmatory):** the zero-lag excess (BG1 statistic per UTC hour) is modulated by Greenwich mean sidereal time (harmonics k = 1, 2), beyond solar-time harmonics; anti-sidereal harmonics serve as the artifact control.
- **BG2-R (replication):** the same sidereal modulation appears in GCP 2 per-second network coherence, with the k = 1 phase within ±3 h of GCP 1's.

## 2. Data
- **GCP 1:** daily files `global-mind.org/data/eggsummary/YYYY/basketdata-YYYY-MM-DD.csv.gz`. Sample: 1,200 dates drawn uniformly without replacement from 1998-08-05 … 2025-10-31 (numpy default_rng, seed 20261212); days are processed in draw order and the first 1,000 that download and have ≥ 10 valid eggs are used.
- Egg cleaning exactly as E1 amendment 1 (value in [0, 200]; rotten egg per day if |z mean| > 5, |z variance| > 5 or < 3,600 valid seconds). z = (x − 100)/√50.
- **GCP 2:** the 33 monthly Global Network files already downloaded for E1 amendment 2 (2024-03 … 2026-11), with the same cleaning (≥ 10 devices, official exclusion dates).

## 3. Statistics
- Within each UTC hour h of each day: S(t) = Σ_i z_i(t) over valid eggs. For lag L, numerator N_L = Σ_t [S(t)S(t+L) − Σ_i z_i(t)z_i(t+L)] (excludes same-egg terms), denominator P_L = number of valid distinct-egg pair-seconds; c_L = N_L / P_L (mean pairwise product). Lags within the hour only (no wrap-around), L = 0 … 300.
- Hour excess: d_h = c_0 − mean_{L=1..300} c_L (c_{−L} = c_L by symmetry). Day excess: same with numerators and denominators summed over the day's hours.
- **BG1 primary test:** one-sided one-sample t-test of day excesses > 0 (1,000 days), confirmed by 10,000 random sign flips. α = 0.05.
- **BG2 test:** weighted least squares over all day-hours (weight = P_0), d_h ~ 1 + cos/sin(2πk·GMST/24) + cos/sin(2πk·UT/24) + cos/sin(2πk·AST/24), k = 1, 2, where AST (anti-sidereal) runs at 2 × solar − sidereal rate. F-test of the 4 sidereal terms. Pass = p < 0.05 **and** anti-sidereal F-test p ≥ 0.05 (if the anti-sidereal terms are significant, a seasonal artifact is present and BG2 is declared not interpretable).
- **BG2-R:** hourly mean of GCP 2 network coherence (all valid seconds), same regression, weights = valid seconds. Pass = sidereal F p < 0.05, anti-sidereal p ≥ 0.05 and k = 1 phase within ±3 h of GCP 1.

## 4. Decision
- BG1 pass → a zero-lag coupling between distant independent detectors exists; first suspects are common technical sources (shared clock/network/firmware), which must be excluded before any field reading (checks: excess by year and by egg-pair type if identifiable).
- BG2 and BG2-R pass → sidereal modulation replicated on two networks: candidate background-field signature.
- BG1 null with its CI → upper bound on any simultaneous background coupling of detectors; H20 down.

## 5. Power
- Per day ~10⁸ pair-seconds → SE of c per day ≈ 10⁻⁴; over 1,000 days SE of the mean excess ≈ 3 × 10⁻⁶ (in units of correlation). For reference, the GCP formal event effect corresponds to a mean pairwise correlation of ~10⁻⁴ during events; a background effect 30× smaller than that would be detected.

## 6. Exploratory (declared)
- Phase of the k = 1 sidereal term compared with Spottiswoode's (1997) 13.5 h local sidereal time; BG1 excess by year and by number of eggs.
