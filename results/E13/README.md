# E13 results: habituation without neurons, reanalysis of public *Physarum* data

Line B (basal cognition). Preregistration: [preregistro/E13-physarum-habituation-reanalysis.md](../../preregistro/E13-physarum-habituation-reanalysis.md) (merged in PR #35 before the analysis ran). Code: [code/E13/analyze.py](../../code/E13/analyze.py) (`python analyze.py <data_dir> results/E13`). Raw output: [results.json](results.json). Data hashes: [data_sha256.txt](data_sha256.txt).

## Summary
- **H14 as preregistered: not met.** The NaCl data (D2) replicate decrement and spontaneous recovery cleanly. The quinine/caffeine data (D1) do not pass the preregistered tests, for two reasons that are reported, not repaired: caffeine is not aversive on the crossing-time measure, and our within-group specificity contrast was badly specified.
- **H14b (step vs gradual individual habituation): not evaluable.** The test labels the agar control as "step" as well, so it is not specific with five noisy points per plasmodium.
- **H14c (transfer by fusion): "mixed" by the preregistered rule, mostly graded.** Crossing time falls with the fraction of habituated plasmodia (AIC favours the linear model by 40 points), with a small extra jump when at least one is habituated.

## D1: Boisseau et al. 2016 (quinine, caffeine; 3,662 rows, no individual id)
| Test | Result | Met |
|---|---|---|
| A1 decrement, quinine vs agar (slope difference, ln min/day) | −0.043, p = 0.007 (rank version p = 0.36) | yes |
| A1 decrement, caffeine vs agar | +0.056, p = 0.996 | no |
| A2 specificity, quinine-trained: caffeine bridge slower than quinine bridge | opposite (ln 4.08 vs 4.71) | no |
| A2 specificity, caffeine-trained: quinine bridge slower than caffeine bridge | ln 5.27 vs 4.17, p < 10⁻¹¹ | yes |
| A3 recovery, quinine (day 9 − day 6, trained vs naive) | +0.34, p = 6 × 10⁻⁵ | yes |
| A3 recovery, caffeine | +0.05, p = 0.38 | no |

Medians on days 1-5 (min): agar 70 → 70, quinine 175 → 148, caffeine 55 → 68. **Caffeine was crossed faster than plain agar from day 1**, so on this measure it does not act as a repellent and there is no aversion to lose or recover. In the original paper the caffeine effect was read on other variables; on time to contact the bridge (secondary outcome) the caffeine slope is steeper than agar (−0.11, p = 0.003).

The A2 contrast compares two different bridges within one trained group. Since caffeine is crossed faster than quinine by anyone, that contrast measures the stimuli, not specificity. That is an error in our preregistration. The secondary contrast against naive plasmodia on the same bridge is the correct one: quinine-trained plasmodia cross caffeine like naive ones (difference −0.03 ln, TOST ±0.2 p = 0.09, not formally equivalent; n naive = 18).

## D2: Vogel & Dussutour 2016, habituation to NaCl (3,031 of 3,360 rows with valid crossing)
| Test | Result | Met |
|---|---|---|
| B1 decrement (NaCl × day, mixed model) | −0.158 ln/day, p < 10⁻⁵⁰ | yes |
| B2 spontaneous recovery (NaCl × test) | +0.53, p < 10⁻¹¹ | yes |
| Day 9: NaCl-trained vs naive within ±0.2 ln | difference −0.06, TOST p = 0.02 | equivalent |

Medians (min): NaCl 85 → 42 → 40 → 32 → 26 over days 1-5 (agar 38 → 25). Day 6 on salt: trained 53 vs naive 101. After two salt-free days, day 9: 80.5 vs 83. Crossing = `ContactFood − ContactPont` (rule fixed blind; 99.9 % of rows met the condition).

## H14b: shape of individual habituation (D2)
Preregistered test (ΔBIC linear vs one change point, calibrated with 1,000 parametric simulations): NaCl ΔBIC = 0.03, undecided (p = 0.45). The agar control comes out "step" (ΔBIC 461 > 95th percentile 213). An exploratory rerun with day effects removed ([explore_shape.py](../../code/E13/explore_shape.py), [exploratory_shape.json](exploratory_shape.json)) leaves the agar control still "step" (p = 0.006) and NaCl undecided. The test reacts to heavy-tailed noise, so the shape of individual habituation in *Physarum* cannot be identified from these data. The *Stentor* step result (Rajan et al. 2023) is neither supported nor contradicted.

## H14c: transfer by fusion (D3, 1,223 fused entities, 2-4 plasmodia)
| Habituated fraction | 0 | 0.25 | 0.33 | 0.5 | 0.67 | 0.75 | 1 |
|---|---|---|---|---|---|---|---|
| Median crossing (min) | 38 | 31 | 30 | 29 | 25 | 26 | 26 |

AIC linear 1,168.5 vs step 1,208.2. In the joint model the fraction term is negative (−0.33, p = 2 × 10⁻¹¹) and the any-habituated term is also negative (−0.11, p = 0.011), so the preregistered rule returns "mixed". Reading: the effect is mainly graded with the habituated fraction and saturates from about two thirds. This fits a diluted internal carrier (salt uptake, Boussard et al. 2019) better than an all-or-none switch.

## What this changes
- Non-neural habituation to NaCl is robust in independent reanalysis (decrement, recovery to naive level, graded transfer by fusion). Stimulus specificity, the criterion that separates habituation from sensory adaptation or fatigue, is only partly supported (quinine-trained vs naive on caffeine), with small naive groups.
- H13 (unlimited associative learning) is not touched: habituation is non-associative.
- Limits: two datasets from the same lab; D1 has no individual id; the specificity contrast was misspecified in the preregistration and is not corrected post hoc.
