# Preregistration: E19 Do pharmacologically different routes into altered states converge on the same phenomenology? LLM coding of Erowid reports (H21)

- **Line:** A (common field, phenomenological level; background-field / filter reading). Continues E15 (E15b in the plan). No link to line B: the language model is used only as a coding instrument and is validated against a second model.
- **Status:** fixed before any report text was read or coded (2026-12-12). Registered by pull request before coding starts. The class rules, features, prompt, models and sample are fixed in `code/E19/spec.py` and `code/E19/code_reports.py`, merged with this document.
- **Type:** confirmatory content analysis of a public corpus.

## Why this test
The background-field reading of the filter idea (docs/11) holds that altered states give access to one pre-existing field; the route (the drug's mechanism) would gate access, while the content would be fixed by the field. That predicts a **mechanism-invariant** core profile across pharmacologically distinct hallucinogens. Standard pharmacology predicts **mechanism-specific** profiles: e.g. autonomous entities with salvia (κ-opioid) and deliriants (anticholinergic), out-of-body and death feelings with dissociatives (NMDA), unity with serotonergic drugs. Invariance is necessary, not sufficient, for the field reading (common downstream physiology predicts it too); clear specificity counts against the strong form.

## Disclosure of prior contact with the data
Dataset: Hugging Face `LeData/erowid-experiences`, file `erowid-experiences.jsonl` (1,664 reports; SHA-256 3ab8ee6d…). Read before this document: column names, the list and counts of substance names, the year field (mostly 2000; 248 empty), and the word-count distribution (median 548). **No report text was read.** A dummy, non-Erowid text was used to time the model (≈ 10 s per 950-token prompt on 4 CPUs).

## Sample (fixed)
Single-substance reports only (names with "&", ",", "?" or "sold as" excluded). Classes by the rules in `spec.py`:
| Class | Mechanism | Available | Coded |
|---|---|---|---|
| serotonergic | 5-HT2A agonists (LSD, psilocybin, DMT, 5-MeO-DMT, 2C-x, tryptamines, mescaline, LSA) | 475 | 150 (random, seed 19) |
| dissociative | NMDA antagonists (DXM, ketamine, nitrous oxide, PCP) | 148 | 148 |
| kappa | κ-opioid agonist (Salvia divinorum) | 87 | 87 |
| deliriant | anticholinergic (Datura, Brugmansia, dimenhydrinate, diphenhydramine, scopolamine) | 93 | 93 |
| control | non-hallucinogens (stimulants, opioids, sedatives, alcohol, caffeine, tobacco…) | 224 | 150 (random, seed 19) |

Excluded by rule (mixed or ambiguous mechanism): cannabis, MDMA/MDA/ecstasy, nutmeg, Amanita, absinthe/wormwood, inhalants, ibogaine, harmala-only brews, others not matched.

## Coding (fixed)
- Instrument: Qwen2.5-3B-Instruct (GGUF Q4_K_M, revision `7dabda4d`), llama-cpp-python, temperature 0, seed 19, output constrained to a JSON schema; first 900 words of each report. Prompt in `spec.py`.
- 11 binary features: unity, ego dissolution, out-of-body, autonomous entities, bright light, tunnel, deceased persons, feeling of dying/being dead, noetic quality, ineffability, terror.
- **Validity:** a second model from another family (Llama-3.2-3B-Instruct Q4_K_M, revision `5ab33fa9`) codes a fixed random subset of 150 reports with the same prompt. Cohen's κ per feature; a feature is **valid** only if κ ≥ 0.4. Invalid features are reported but excluded from T1. Parse failures are counted and excluded.

## Tests
- **T0 (positive control of the instrument):** the mystical-core composite (mean of the valid features among unity, ego dissolution, noetic, ineffable) is higher in the pooled hallucinogen classes than in controls (one-sided permutation, 10,000 shuffles, seed 19; α = 0.05). If T0 fails, T1 is not interpretable.
- **T1 (primary): mechanism specificity** across the four hallucinogen classes on the valid features. Omnibus: sum of per-feature χ² statistics, permutation null (10,000 class-label shuffles). Per feature: χ² test of the 4 × 2 table, Holm across features; effect = largest between-class difference in rate, 90 % bootstrap CI (5,000).

## Decision rules
| Outcome | Reading |
|---|---|
| Omnibus p < 0.05 and ≥ 1 feature Holm-significant with a between-class difference ≥ 15 points | **Mechanism-specific**: against the strong background-field reading |
| Omnibus p ≥ 0.05 and every valid feature's largest difference has its 90 % CI upper bound < 15 points | **Mechanism-invariant**: compatible with the field reading (and with common downstream physiology) |
| Otherwise | **Inconclusive** |

## Exploratory (reported, not decisive)
NDE-like composite (out-of-body, light, tunnel, deceased, dying) by class: which route comes closest to the NDE template. Feature rates per class. Dose and year are not used (dose is free text; years are nearly all 2000).

## Known limitations (fixed now)
- Self-selected online reports from one site, mostly from one year; English only.
- A 3B model is a coarse coder; the κ gate limits claims to features two model families agree on.
- Class sizes differ (87-150); power is adequate only for differences of ≈ 15-20 points.

## What would change credences
- H21 (new, prior 10-25 %): "mechanism-invariant core profile across hallucinogen classes". Up with the invariant row, down with the specific row, unchanged if inconclusive or if T0 fails.
- H20 (background field) and H17: noted, not changed by this test alone.

## Software
Python 3.13, llama-cpp-python 0.3.38, pandas, NumPy, SciPy; code in `code/E19/`; seed 19.
