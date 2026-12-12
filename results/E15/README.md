# E15 results: NDE profile across era, language and culture (H17)

Preregistration: [preregistro/E15-nde-phenomenology-invariance.md](../../preregistro/E15-nde-phenomenology-invariance.md) (PR #46, merged before download). Code: [code/E15/analyze.py](../../code/E15/analyze.py). Data: TidyTuesday 2026-07-21 copy of NDERF metadata (hash in `data_sha256.txt`).

## Sample
589 records; 76 without an experience year and 1 with impossible dates excluded → **n = 512**. Groups: pre-1976 experiences 123 (pre-1980: 164); non-English narratives 35; non-Western countries 45.

## Primary results
| Contrast | Omnibus p (8 flags) | Holm-significant outcomes | Outcomes equivalent (±10 pp / ±2 Greyson) | Reading |
|---|---|---|---|---|
| T1 era (pre vs post 1976) | 0.46 | none | 9 of 10 (not OBE: +9 pp, 95 % CI −1 to +19) | **inconclusive** |
| T2 language (non-English vs English) | 0.49 | none | 3 of 10 | **inconclusive** |
| T3 culture (non-Western vs Western) | 0.25 | none | 3 of 10 | **inconclusive** |

**H17: not decided.** No contrast shows variation; only the era contrast comes close to invariance, and it misses on one feature. The language and culture groups are too small (35 and 45) for equivalence at ±10 pp.

## Secondary
- S2 (era cut at 1980): **variation** by the preregistered rule. Out-of-body experience is *more* frequent in experiences before 1980 (66 % vs 53 %, +14 pp, Holm p 0.04; omnibus p 0.03); hellish content is lower (3 % vs 9 %, uncorrected p 0.03). The direction is the opposite of what template inflation predicts (Moody's template features the OBE, so contamination predicts more OBE after 1975, not fewer). A plausible non-anomalous reading is selection: people who still report an experience decades later are those whose experience was vivid.
- S1 (only Greyson ≥ 7): 44 records (10 pre-1976); inconclusive.
- S3 (recall delay within post-1976): no outcome correlates with delay (all |ρ| < 0.08), but see the data note below.
- S4: flag co-occurrence matrices per era in `S4_phi_*.csv`.

## Data notes (they limit the reading)
- **Submission date is missing in 403 of 512 records**, so the recall-delay covariate is mostly imputed (median delay). The adjustment for recall is therefore weak.
- **The Greyson field looks incomplete**: median 2, only 9 % ≥ 7, although 89 % of records are classified "NDE" by NDERF. The Greyson outcomes are reported but carry little weight.
- The 8 features are NDERF's AI codes, not our own; narrative text is not in the open copy and the NDERF site is not reachable from this environment, so our own LLM coding (E15b) was not possible.

## Credences
H17 (new): prior 25-40 % → **25-40 %, unchanged** (inconclusive). One exploratory signal (more OBE in pre-1980 experiences) runs against the "cultural template inflates the profile" reading, not for a common source.

## Files
`results.json` (summary), `T1_era.csv`, `T2_language.csv`, `T3_culture.csv`, `S1_era_validated.csv`, `S2_era_1980.csv`, `S4_phi_pre1976.csv`, `S4_phi_post1976.csv`.
