# Preregistration: E15 Is the near-death experience profile invariant across language, culture and the pre-1976 cultural template? (H17)

- **Line:** A (common field, phenomenological level). A "common source" reading of NDEs predicts invariance; cultural shaping predicts variation. No link to line B.
- **Status:** fixed before any outcome value was analysed (2026-12-11). Registered in this repository by pull request before the data file is downloaded.
- **Type:** confirmatory analysis of a public, structured dataset.

## Why this test
Claims that NDEs share "constants that point to a common source" rest on the observation that accounts look alike. Similarity alone does not separate a common source from (i) common neurophysiology or (ii) a shared cultural template. Two handles exist in public data:
1. **Template exposure at the time of the experience.** Moody's *Life After Life* (November 1975) made the NDE template widely known. People whose experience happened before 1976 had it without the template (their report is still written later, so recall contamination is controlled by recall delay).
2. **Language and culture of the experiencer.** A common source predicts the same feature profile across languages and regions; cultural shaping predicts differences.

Invariance on both handles is necessary, not sufficient, for a common-source reading (common neurophysiology predicts it too). Variation tied to era or culture counts against "constants" in the strong sense.

## Disclosure of prior contact with the data
- Dataset: TidyTuesday 2026-07-21, `nde_experiences.csv` (589 records scraped from NDERF, metadata only; no narrative text). Read before this document: the data dictionary and cleaning script in the TidyTuesday readme.
- Also seen by accident while locating the data (README of a third-party analysis): overall shares of five AI flags (clinical 89.5 %, OBE 57.2 %, unity 16.3 %, ESP 15.3 %, hellish 7.8 %) and two gender splits. No split by era, language or country was seen. These shares are not the tested quantities.
- Literature known: cross-cultural NDE reviews (Kellehear 1996, 2008) report culture-specific elements (e.g. tunnels rare outside the West); pre-Moody case collections (Zingrone & Alvarado 2009) report similar core features with fewer tunnels and life reviews.

## Data
| Field | Use |
|---|---|
| `exp_date` | Year of the experience → era: **pre** (< 1976) vs **post** (≥ 1976) |
| `post_date` | Year of submission; recall delay = post year − experience year |
| `language` | **English** vs **non-English** (narrative language) |
| `country` | **Western** (USA, Canada, UK, Ireland, EU/EFTA countries, Australia, New Zealand) vs **non-Western** (all other); missing → excluded from T3 |
| `gender`, `category`, `classification` | Covariate (gender) and descriptives |
| `greyson_score` | Outcome (0-32); also **validated NDE** = score ≥ 7 |
| `ai_obe`, `ai_unity`, `ai_hellish`, `ai_clinical`, `ai_esp`, `ai_past_lives`, `ai_world_future`, `ai_aliens` | Outcomes (8 binary flags coded by NDERF's AI from the narrative) |

Inclusion: records with a parseable experience year and a non-missing value for the outcome in question. Experience year after submission year, or before 1900 → excluded and counted.

## Outcomes and tests
Ten outcomes: 8 flags, validated NDE (binary), Greyson score (continuous).

For each contrast and outcome, a regression with the contrast indicator plus covariates gender and log(1 + recall delay in years) (binary outcomes: logistic; Greyson: OLS with HC3 errors). The effect is reported as an average marginal risk difference (binary) or mean difference (Greyson), with 95 % and 90 % CIs (bootstrap, 5,000 resamples, seed 15).

- **T1 (primary): era**, pre vs post 1976.
- **T2: language**, non-English vs English.
- **T3: culture**, non-Western vs Western.
- **Omnibus per contrast:** permutation test (10,000 label shuffles, seed 15) of the sum of squared standardised differences across the 8 flags.
- Multiplicity: Holm across the 10 outcomes within each contrast, α = 0.05.

**Equivalence margins (fixed):** ±0.10 risk difference for flags and validated NDE; ±2 points for Greyson. Equivalence (TOST) holds when the 90 % CI lies inside the margin.

## Decision rules (per contrast)
| Outcome | Reading |
|---|---|
| Any outcome Holm-significant, or omnibus p < 0.05 | **Variation**: the profile depends on this factor; against strong invariance. |
| All 10 outcomes equivalent and omnibus p ≥ 0.05 | **Invariance** on this factor. |
| Otherwise | **Inconclusive** at this n. |

**H17 (strong invariance of the NDE core profile)** is supported only if T1 and at least one of T2/T3 read "invariance" and none reads "variation". It is weakened if any contrast reads "variation". Expected limitation: the pre-1976 and non-English groups are probably small, so "inconclusive" is the likely outcome for some contrasts; that is reported as such.

## Secondary (reported, not decisive)
- S1: T1 restricted to records with Greyson ≥ 7 (validated NDEs).
- S2: T1 with era cut at 1980 instead of 1976.
- S3: recall-delay slope within the post group (does a longer delay go with a more template-like profile?).
- S4: descriptive co-occurrence matrix of the flags (phi coefficients) per era.

## Known limitations (fixed now, not post hoc)
- The flags are AI codes of NDERF's unknown model, not our own; a model bias that differs by language would show up as "variation" in T2. T2 is read together with T3 for that reason.
- Self-selected submissions to one archive. Pre-1976 experiences are reported decades later, so T1 tests template exposure at the time of the experience, not at the time of writing.
- Narrative text is not in the open copy and the NDERF site is not reachable from this environment, so an own LLM coding of the narratives (planned as E15b) is not possible here.

## What would change credences
- H17 (new, prior 25-40 %): up with "invariance" on T1 and T2/T3; down with "variation"; unchanged if inconclusive.
- H1/H3: no direct change; at most a note in the theory map.

## Software
Python 3, pandas, statsmodels, NumPy; code in `code/E15/`; seed 15.
