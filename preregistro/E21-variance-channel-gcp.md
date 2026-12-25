# Preregistration E21: the variance channel of a shared background field in GCP 1 (H23)

- **Status:** preregistered 2026-12-14, fixed before data. **Run: null** (one-sided p = 0.77), rms bias bound e ≤ 0.029; see [results/E21](../results/E21/README.md).

Line A, mathematical-foundations sub-line. Derived from the Lean-checked results in [formal/](../formal/README.md) (sections 3, 4 and 6 of `CFC/Basic.lean`) and [docs/12](../docs/12-mathematical-foundations.md). Fixed 2026-12-14, **before** any squared-deviation statistic was computed on GCP data.

## 1. Why
GCP eggs XOR their raw bits with a balanced mask (alternating 1010… for PEAR/Orion; a balanced 560-bit mask for Mindsong). Formal result (proved): a field that acts as a shared **bias** on raw bits cancels exactly in the mean of every masked pair, so the per-second sum keeps mean 100 and the BG1 statistic of E18 (zero-lag cross-egg product of z) is exactly zero (`bg1_blind`). The same field lowers every egg's variance by a factor 1 − 4e²; if e varies in time and is shared, the cross-egg covariance of squared deviations is 16·Var(e²) in z units (`variance_channel`), strictly positive when e² varies (`var_pos_of_two_values`). E1 and E18 were therefore blind by construction to the simplest background field that acts on the noise source. E21 tests the only channel left open.

## 2. Hypothesis (H23)
Zero-lag cross-egg covariance of u = z² − 1 exceeds its value at lags 1-300 s (one-sided).

## 3. Data
- GCP 1 daily files as in E18 (`global-mind.org/data/eggsummary/YYYY/basketdata-YYYY-MM-DD.csv.gz`), same egg cleaning (E1 amendment 1). z = (x − 100)/√50.
- **Fresh sample:** 1,200 dates drawn uniformly without replacement from 1998-08-05 … 2025-10-31 **excluding the 1,000 days used in E18** (numpy default_rng, seed 20261214); the first 1,000 that download and have ≥ 10 valid eggs are used.
- Data already seen: E18 computed only cross-products of z on other days; no function of z² was computed on any GCP data in this project. Declared.

## 4. Statistic
Identical to E18 BG1 with u_i(t) = z_i(t)² − 1 in place of z_i(t): within each UTC hour, Q(t) = Σ_i u_i(t); N_L = Σ_t [Q(t)Q(t+L) − Σ_i u_i(t)u_i(t+L)]; P_L = valid distinct-egg pair-seconds; c_L = N_L / P_L; day excess d = c_0 − mean_{L=1..300} c_L (numerators and denominators summed over the day's hours).
- **Primary test:** one-sided one-sample t-test of the 1,000 day excesses > 0, confirmed by 10,000 random sign flips. α = 0.05.
- **Sensitivity statement (reported, not a test):** the 95 % upper bound on 16·Var(e²) and the implied rms bias e (assuming e² has coefficient of variation 1).

## 5. Decision
- Pass → a zero-lag variance co-modulation between distant eggs exists. First suspects are technical (shared clock, server-side processing, temperature seasonality reaching many eggs at once); checks: excess by year, by device type (PEAR/Orion vs Mindsong) and by egg-pair distance, before any field reading.
- Null → upper bound on any shared bias-type field acting on REG noise; H23 down; together with E18, both first- and second-order channels of GCP 1 are closed for that field class.

## 6. Credence before the test
H23: 1-3 %.
