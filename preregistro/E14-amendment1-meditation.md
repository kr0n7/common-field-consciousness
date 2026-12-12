# Preregistration: E14 amendment 1. Filter auxiliary, replication on open meditation EEG with experience probes (H16)

- **Line:** A (analytic idealism, metaphysical level). Parent: [E14](E14-analytic-idealism-filter-dmt.md); rationale: [docs/10](../docs/10-analytic-idealism-testability.md).
- **Status:** fixed before any outcome value was analysed (2026-12-11). Registered by pull request before the analysis code is run.
- **Type:** confirmatory reanalysis of open data, within-person design.

## Why a second dataset
E14 found no between-person relation (n = 34, DMT). A between-person test has low power and mixes people with different skulls, electrodes and doses. Here the same person reports, every ~2.5 min, how deep the meditation was. The filter auxiliary (self-transcendence ↔ reduced brain function) predicts that **deeper moments show less activity and no more complexity than shallow moments of the same person**.

What this test can and cannot do, stated in advance:
- It **can falsify** the filter auxiliary's direction on activity (deeper ↔ more power would contradict it).
- A negative relation would **not discriminate** idealism from physicalism: reduced power in deep absorption has ordinary physiological readings (less movement, less sensory processing). Entropic physicalism makes no clear directional prediction for meditative depth, because depth is not the same as richness of content.

## Disclosure of prior contact
- Read before this document: README, `task-meditation_events.json` (event codes), `participants.json`, the channel list, one sidecar JSON, and the experiment script `code/run_mw_experiment6.m` (probe sequence). No events file, behavioural file or EEG value was read.
- Literature known to the analyst: Brandmeyer & Delorme 2018 (Exp Brain Res; same data) reported that experts mind-wander less and that deep meditation vs mind wandering differs in frontal theta and somatosensory alpha. Signs/sizes of broadband or complexity relations to depth were not read; not aware of an LZ analysis of this dataset.

## Data
OpenNeuro ds001787 (Delorme & Brandmeyer; CC0): 24 meditators (experts and novices), 1-3 sessions of ≈45 min, BioSemi 64 channels, 256 Hz. Every 150-165 s a voice probe (event value 128) asks three questions in order: Q1 depth of meditation, Q2 depth of mind wandering, Q3 tiredness. Answers are key presses 0-3, coded in events as 1, 2, 4, 8 (= 0, 1, 2, 3); value 16 = involuntary press.

## Probe parsing (fixed)
For each 128 event, the next three response events (values 1/2/4/8) before the next 128 event, in order, are Q1, Q2, Q3. Probes with fewer than three responses, or with a value 16 between the 128 and the third response, are dropped and counted.

## EEG preprocessing (fixed)
1. 64 scalp channels only (EXG/GSR/etc. dropped). Average reference; FIR band-pass 1-45 Hz.
2. Analysis window: **[−20, −1] s before each probe onset** (128): nine 2 s epochs per probe (the second before the voice is skipped).
3. Bad channels per session: flat (SD < 0.1 µV) or SD > 5× median channel SD → dropped, re-reference. Session needs ≥ 48 channels.
4. Bad epochs: max channel peak-to-peak > median + 5 × MAD over all pre-probe epochs of the session → dropped. A probe needs ≥ 5 clean epochs.
5. Measures per probe (mean over retained channels and clean epochs), identical to E14: **A** = log10 broadband power 1-45 Hz; **C** = LZ76, median-binarised, normalised by a shuffle; **C_spec** = C / mean C of 5 phase-randomised surrogates.

## Hypotheses and tests
Depth D = Q1 (0-3); tiredness T = Q3 (0-3). Participants with < 10 valid probes in total are excluded.

**Primary (linear mixed models, REML, statsmodels; participant random intercept and random slope for D; sessions pooled within participant; A and C z-scored within session):**
- **M1 (activity):** A ~ D + T + (1 + D | participant). Filter prediction: β_D < 0.
- **M2 (complexity):** C ~ D + T + (1 + D | participant). Filter prediction: β_D ≤ 0.
- Two-sided Wald p for β_D, Holm across M1 and M2, α = 0.05. If the random-slope model does not converge, fall back to random intercept only (reported).

**Decision rules (fixed):**
| Outcome | Reading |
|---|---|
| M1 β_D < 0 significant and M2 β_D not > 0 | Consistent with the filter auxiliary in meditation; not discriminating (see above). |
| M1 β_D > 0 significant | Against the filter auxiliary's direction on activity. |
| M2 β_D > 0 significant | Against the "impairment" reading (deeper = more complex). |
| Neither significant | Inconclusive; report 95 % CI of β_D. |

**Secondary (reported, not decisive):** S1 M2 with C_spec; S2 models without T; S3 mind-wandering Q2 instead of D (control: expected sign opposite to D if both index the same axis); S4 per-participant Spearman ρ(D, A) and ρ(D, C), Fisher-z mean with one-sample t; S5 alpha-excluded power (1-7, 13-45 Hz); S6 experts vs novices interaction D × group.

## What would change credences
H16 (now 5-15 % after E14): drops further with "against" rows; rises at most to its prior range (10-20 %) with the "consistent" row, because that row does not discriminate.

## Software
Python 3, MNE, statsmodels, NumPy/SciPy; LZ from `code/E14/lz.py`; seed 141.

## Deviation 1 (2026-12-11, before any EEG-outcome association was computed)
The probe-parsing rule above assumed three response events per probe in the BIDS events files. A first run showed that the events files carry on average ~2 responses per probe and never the code for answer "0"; 9 of 40 sessions yielded no valid probe. The dataset's own `code/MW_Current_TextFileBIDS/README.txt` states that some BDF files miss events (connection glitch) and that the presentation-program text files are the reliable source of answers. The analysis crashed before any model was fitted; no statistic relating EEG to answers was produced or seen.

Replacement rule (fixed now):
- Answers come from the text files `subNN_info.txt` (session 1; `subNN__info.txt` too), `subNN_2_info.txt` (session 2), `subNN_3_info.txt` (session 3); `*_old.txt` ignored. A probe = a line "MW question asked at time t"; its answers are the keys pressed with status 1 (Q1 depth), 2 (Q2 mind wandering) and 3 (Q3 tiredness) before the next question. Keys 0-3 are the answer values. A probe without all three statuses is dropped and counted.
- Time alignment to EEG: candidate offsets = (each 128-event onset in the BDF events file − each text-file question time); the offset is the value (rounded to 0.5 s) matched by the most question/128 pairs within ±1 s. Each question is placed at its matched 128 onset if one lies within ±1 s of t + offset, else at t + offset. Sessions with fewer than 3 matching pairs are dropped and counted.
- Everything else (windows, measures, models, decision rules) is unchanged.
