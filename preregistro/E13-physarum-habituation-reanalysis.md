# Preregistration: E13 Habituation without neurons, reanalysis of public *Physarum* data (H14)

- **Line:** B (minds across substrates; basal cognition). No link to the common-field line A.
- **Status:** fixed before any outcome value was analysed (2026-12-11). Registered in this repository by pull request before the analysis code is run.
- **Type:** confirmatory reanalysis of published, open data. The published conclusions of the original authors are known to the analyst (abstracts and the Vogel & Dussutour methods/results text); the raw outcome values have not been analysed.

## Disclosure of prior contact with the data
- Files downloaded from Zenodo (mirrors of the Dryad deposits) and hashed (see `results/E13/data_sha256.txt`).
- Read before this document: column names, SPSS variable labels and the design cross-tables (group × day × bridge counts, configuration counts). No outcome summaries.
- Incidental: a `head` of `Fusion.txt` printed its first ~60 raw rows to the analyst's console because the file uses CR line endings. `Fusion.txt` is therefore **excluded** from all confirmatory tests.

## Data
| Id | Source | Content |
|---|---|---|
| D1 | Boisseau, Vogel & Dussutour 2016, Proc R Soc B, doi 10.1098/rspb.2016.0446; data Zenodo 4943324 (`Data_Ms_REV.sav`) | Groups CC (agar bridge days 1-9), C (agar 1-5, test day 6, agar 7-8, test day 9), Q (quinine bridge days 1-5/6), CA (caffeine bridge days 1-5). Day 6 and 9 tests on quinine or caffeine. Variables: `Crossing_time`, `Contact` (min). No individual id. |
| D2 | Vogel & Dussutour 2016, Proc R Soc B, doi 10.1098/rspb.2016.2382; Zenodo 4990580 (`Habituation.txt`) | NaCl (150 mM) vs agar bridge days 1-5 (`Jour1-5`), day 6 all on NaCl (`Test1`), days 7-8 all on agar (`Recovery1-2`), day 9 all on NaCl (`Test2`). Individual id = `Session` × `Replicat`. |
| D3 | same, `Transfer.txt` | Fused entities of 2-4 plasmodia, H (habituated) / N (naive), tested on NaCl bridge on day 6. |

## Outcome
- D1: Y = ln(`Crossing_time`). Secondary: ln(`Contact`).
- D2/D3: crossing time is defined in the paper as time from the pseudopod on the bridge to food contact. Rule fixed blind: if `ContactFood` ≥ `ContactPont` in ≥ 99 % of complete rows, crossing = `ContactFood` − `ContactPont`; otherwise crossing = `ContactFood`. Y = ln(crossing). Rows with missing or non-positive crossing are dropped and counted.

## Hypotheses and tests (α one-sided unless stated)
**H14 (main): habituation in a non-neural organism meets the three core criteria (decrement, spontaneous recovery, stimulus specificity) in independent reanalysis.** Met if D1-A1, D1-A2, D1-A3, D2-B1 and D2-B2 are all met.

- **D1-A1 decrement:** OLS with HC3 errors on days 1-5, Y ~ group × day (day numeric), groups Q (quinine bridge), CA (caffeine bridge), CC (agar). Met if slope(Q) − slope(CC) < 0 and slope(CA) − slope(CC) < 0, each p < 0.025.
- **D1-A2 specificity (day 6):** within Q-trained, Y(caffeine bridge) > Y(quinine bridge); within CA-trained, Y(quinine) > Y(caffeine). Welch t, each p < 0.025. Secondary: trained-on-other-stimulus vs naive C on the same bridge, TOST with bounds ±0.2 ln units.
- **D1-A3 recovery:** for the trained stimulus, (day 9 − day 6) in the trained group > (day 9 − day 6) in group C on the same bridge (OLS interaction, HC3). Q vs C on quinine and CA vs C on caffeine, each p < 0.025.
- **D2-B1 decrement:** linear mixed model on days 1-5, Y ~ condition × day + (1 | individual). Met if the NaCl × day interaction < 0, p < 0.05.
- **D2-B2 recovery:** mixed model on Test1 and Test2, Y ~ condition × test + (1 | individual). Met if the interaction (NaCl − agar at Test2 minus at Test1) > 0, p < 0.05. Secondary: NaCl vs agar at Test2 within ±0.2 ln units (TOST).

**H14b (new, secondary): shape of individual habituation.** Single-cell *Stentor* habituates by a step switch per cell (Rajan et al. 2023). Question: is *Physarum* individual habituation a step or gradual?
- D2, NaCl individuals with all 5 training days. Per individual: (i) linear in day (2 parameters + σ), (ii) single change point (two means, split after day 1-4; 3 parameters + σ). ΔBIC = ΣBIC(linear) − ΣBIC(step).
- Null calibration: parametric bootstrap, 1,000 data sets simulated from the fitted per-individual linear model with pooled residual σ. Step favoured if observed ΔBIC > 95th percentile of the null; gradual favoured if observed ΔBIC < 5th percentile; otherwise undecided. Same pipeline on agar individuals as a negative control (reported, not decisive).

**H14c (new, secondary): transfer by fusion is graded (dilution) or all-or-none (threshold).** D3. f = number of H / number of plasmodia, n = number of plasmodia, batch = `Date` (fixed effect).
- M_lin: Y ~ f + n + batch. M_step: Y ~ 1[f > 0] + n + batch. M_both: Y ~ f + 1[f > 0] + n + batch.
- Graded if AIC(M_lin) ≤ AIC(M_step) − 2 and in M_both the f term is negative with p < 0.05 while 1[f > 0] has p ≥ 0.05. Threshold if the mirror holds. Otherwise mixed.
- Reading fixed in advance: the salt-uptake account of *Physarum* memory (Boussard et al. 2019) predicts a graded effect of the habituated fraction (the internal salt is diluted); a threshold pattern would need an additional mechanism (e.g., a dominant pseudopod source).

## Exclusions and robustness
- No outlier removal in confirmatory tests. Robustness (reported, not decisive): rank-based versions (Mann-Whitney / ranks in OLS) and untransformed minutes.
- Software: Python 3, statsmodels, scipy, pyreadstat; seed 13.

## What would change credences
- H14 met → credence that non-neural cells show genuine (non-fatigue, non-sensory-adaptation) habituation stays high or rises; not met in independent reanalysis → drops. H13 (unlimited associative learning in *Physarum*) is not tested here: habituation is non-associative.
