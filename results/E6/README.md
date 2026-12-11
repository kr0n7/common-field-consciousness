# E6 · Results with public data (2026-12-11)

Code: [code/E6](../../code/E6/README.md) · Preregistration: [preregistro/E6-sueno-discontinuidad.md](../../preregistro/E6-sueno-discontinuidad.md) (analysis fixed before opening the EEG, commit `ccfd963`).

Environment: CPU, Python 3.13, MNE 1.13.2, scikit-learn 1.10, universal-brain 0.1.1, UBM tiny revision `ff11aae548ba58e318f041e2aed581ee69f85383`. Data: Sleep-EDF Expanded cassette (PhysioNet, AWS mirror `physionet-open`, official hashes verified) and DREAM (Monash, CC BY 4.0; hashes in `sha256_dream_zip.txt`).

## H2 · Sleep-onset bifurcation (Sleep-EDF, 153 valid nights, 78 subjects, first night per subject)
| | Fpz-Cz (primary) | Pz-Oz |
|---|---|---|
| Median t* (min relative to SO) | **−7.1** (95 % CI −9.3 to −5.1) | −6.2 (−7.7 to −5.2) |
| Nights with t* < 0 | 88 % | 88 % |
| H2a (whole CI < 0) | **MET** | met |
| τ variance pre vs control (median; p) | −0.11 vs 0.09; p = 0.99 | 0.13 vs 0.06; p = 0.50 |
| τ autocorrelation pre vs control | −0.02 vs −0.02; p = 0.61 | 0.03 vs −0.05; p = 0.39 |
| H2b (critical slowing) | **NOT MET** (n = 58) | not met (n = 66) |

- SO = first epoch of a run of ≥ 5 min of sleep after lights off. Index = log(1-8 Hz / 8-30 Hz) in 5 s windows.
- **Exploratory (post hoc, `h2_explora.json`):** the first scored sleep falls at a median of 1 min before SO; t* precedes it by a median of 3.5 min and in 72 % of nights. The inflection is not just the edge of the run that defines SO: it appears before any scored sleep epoch. Consistent with Grossman et al. (~4.5 min before).
- **Reading:** there is a reproducible inflection point several minutes before scored sleep, but without the generic signs of critical slowing (variance and autocorrelation) in 2 channels at 100 Hz. A transition with a turning point, without a saddle-node-type bifurcation signature detectable with this montage.
- **Limits:** 2 bipolar channels; in half of the nights SO comes < 15 min after lights off, so part of the preceding window is wake with lights on; H2b control only in 58-66 nights with ≥ 90 % wake at −40 min.

## H2c · UBM layer (secondary)
- Logistic probe on UBM tiny (Fpz, Pz; 8 s windows every 10 s; 18,720 windows; 5 subject-level folds): wake vs sleep balanced accuracy **0.85**.
- t* of the probe's sleep probability: median **−8.5 min** (CI −10.3 to −6.8), 2 min earlier than the spectral index. Per night, the two t* do not correlate (Spearman −0.02): the group median is stable; the per-night estimate is noisy.

## H1 · Does the EEG before awakening separate "experience" from "nothing"? (DREAM)
Balanced accuracy, leave-one-subject-out; p = 1,000 within-subject permutations.

| | Tononi (N2, 39 subjects, 124 exp / 107 no exp) | Zhang & Wamsley (NREM, 27 subjects, 139 / 47) |
|---|---|---|
| Baseline (power 6 bands × channels) | 0.48 (p = 0.71) | 0.54 (p = 0.49) |
| UBM tiny | 0.52 (p = 0.34) | 0.52 (p = 0.63) |
| Muse-like (AF7, AF8, TP9/TP7, TP10/TP8), baseline | 0.47 (p = 0.72) | 0.55 (p = 0.024) |
| Stage only (reference) | — | 0.69 (p = 0.001) |
| Posterior delta exp < no exp (subjects; sign p) | 61 % of 39; p = 0.10 | 80 % of 20; p = 0.006 |

- **H1 criterion: NOT SUPPORTED.** Neither the baseline nor UBM beat the null in the primary or in the replication.
- The posterior hot-zone effect (Siclari 2017) goes in the published direction but is not significant at sensor level in Tononi. In Zhang it is, but there stage (N1 vs N2) predicts experience better than any EEG feature (0.69): posterior delta may be stage, not experience.
- The Muse-like subset in Zhang (p = 0.024) does not hold in the primary and does not count for the criterion.
- **Reading:** with 24 s of scalp EEG and linear classifiers, the content of experience is not decodable across subjects in N2. UBM tiny adds nothing. For own nights with Muse S, the experience probe is not viable; the wake/sleep probe and the inflection point are.

## Files
`h2_resumen.json`, `h2_noches.csv`, `h2_log.txt`, `h2_trayectorias.npz`, `h2_explora.*`, `h2c_resumen.json`, `h2c_noches.csv`, `h1_resumen.json`, `h1_*_feat.npz` (features and embeddings), `h1_*_canales.json`, `sha256_*`.
