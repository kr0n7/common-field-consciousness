# Preregistration: E14 Does self-transcendence track less brain activity and less complexity? Reanalysis of public DMT EEG (H15)

- **Line:** A (common field; the metaphysical version, analytic idealism). No link to line B.
- **Status:** fixed before any outcome value was analysed (2026-12-11). Registered in this repository by pull request before the analysis code is run.
- **Type:** confirmatory reanalysis of published, open data. Rationale and the full list of candidate predictions: [docs/10-analytic-idealism-testability.md](../docs/10-analytic-idealism-testability.md).

## Why this test
Bare analytic idealism (Kastrup) maps every brain process onto an inner experiential process ("the brain is what a dissociated mind looks like from outside"). It therefore predicts every brain-mind correlation that physicalism predicts; the bare thesis is empirically equivalent by construction. Discriminating content comes only from its auxiliary commitments. The most explicit one is the **filter / impairment auxiliary**: experiences of self-transcendence (unity, loss of self boundaries) correspond to a *reduction* of the dissociative process, whose extrinsic appearance is *reduced brain function* (Kastrup, "Self-transcendence correlates with brain function impairment", J Cogn Neuroethics 4(3), 2017). The main physicalist family that speaks to the same data (entropic brain / signal diversity; Carhart-Harris 2014, Schartner et al. 2017) predicts that richer or more unbounded experience tracks *higher* neural signal diversity.

The two accounts make opposite predictions about **neural complexity**, and only the filter account makes a directional prediction about **activity**. This test measures both against self-transcendence ratings, between participants, on the same open data.

## Disclosure of prior contact with the data and literature
- Files downloaded from Zenodo record 3992359 and hashed (`results/E14/data_sha256.txt`).
- Read before this document: file names, EEG headers (24 EEG channels + Status, 500 Hz, durations), the column names of `scales_results.csv`, and the participant id column. No outcome value was summarised or plotted.
- Known from the literature (abstract / search snippets of Pallavicini et al. 2021, J Psychopharmacol 35:406): at group level DMT decreased alpha/beta power, increased delta/theta/gamma power, and increased Lempel-Ziv complexity on all channels versus eyes-closed baseline; the authors reported **no significant correlations** between questionnaire scores and Lempel-Ziv complexity, and some correlations between 5D-ASC items (unity, disembodiment, anxiety) and band power. The signs and sizes of those correlations were not read. Our primary composite, broadband activity measure and spectrum-controlled complexity are not reported there. Because a null between LZ and scales is already reported, a null in T1 is the expected outcome under both accounts and is **not** evidence for either.
- Not used: OpenNeuro ds003059 (LSD fMRI). Its public copy has no rating files.

## Data
| Id | Source | Content |
|---|---|---|
| D1 | Pallavicini et al. 2021; Zenodo 3992359 | 35 participants, inhaled freebase DMT in natural settings. Per participant: `DMT` recording (≈7-10 min), eyes-closed (`EC`, ≈10 min) and eyes-open (`EO`, ≈5 min) baselines. 24-channel wireless EEG, 500 Hz (BDF; S21 baselines as XDF). `scales_results.csv`: 5D-ASC, NDE scale, MEQ (`Post-*`), Mind-Body/beliefs scale pre (1) and post (2). |

## Preprocessing (fixed)
1. EEG channels: all except `M1`, `M2` (mastoids) and `Status`: 22 channels. S21 XDF: channels taken in the BDF order (24 EEG channels, same device); if the XDF carries labels, labels are used.
2. Average reference over retained channels; FIR band-pass 1-45 Hz (MNE defaults); non-overlapping 2 s epochs.
3. Bad channels per participant: flat (SD < 0.1 µV) or SD > 5× the median channel SD in either recording → dropped from both recordings of that participant. Re-reference after dropping.
4. Bad epochs per recording: max channel peak-to-peak > median + 5 × MAD of that recording's epochs → dropped. (A fixed µV threshold rejected everything in E3.0.)
5. A recording needs ≥ 60 clean epochs (2 min) and ≥ 16 channels; otherwise the participant is excluded and counted.
6. Baseline = `EC` (the DMT recordings are compared with EC in the original paper). `EO` is used only in robustness R3.

## Measures (per recording, averaged over clean epochs and retained channels)
- **A (activity):** log10 of broadband power 1-45 Hz (Welch, 2 s Hann, per channel, mean over channels). ΔA = A(DMT) − A(EC).
- **C (complexity):** LZ76 complexity of each channel's epoch, binarised at the epoch median, normalised by the LZ76 of a random shuffle of the same binary sequence; mean over channels and epochs. ΔC = C(DMT) − C(EC).
- **C_spec (spectrum-controlled complexity, secondary):** C divided by the mean C of 5 phase-randomised (FFT) surrogates of the same epoch and channel. Tests complexity beyond what the power spectrum already implies. ΔC_spec likewise.
- **X (self-transcendence, primary composite):** mean of the z-scores (across included participants) of `5D-Unity`, `5D-Disembodiment`, `NDE-Trasc`, `Post-Mystical`. Missing component → mean of the available ones (needs ≥ 3).
- **I (global intensity, secondary):** `5D-Total`.

## Hypotheses and tests
**H15 (filter / impairment auxiliary of analytic idealism):** across participants, more self-transcendence goes with *less* brain activity and *not more* neural complexity.

- **T1 (discriminating, primary):** Spearman ρ(X, ΔC). Filter account: ρ ≤ 0. Entropic physicalism: ρ > 0.
- **T2 (directional only for the filter account, primary):** Spearman ρ(X, ΔA). Filter account: ρ < 0. Physicalism: no constraint.
- Two-sided p, Holm across T1 and T2, α = 0.05. Also reported: 95 % bootstrap CI (10,000 resamples, seed 14) and BF10 for a correlation (Jeffreys' beta(1,1) prior on ρ, computed on ranks; Ly et al. 2016).
- Power: n ≈ 34 gives 80 % power for |ρ| ≥ 0.46. Smaller effects are not resolvable; nulls are reported as inconclusive unless BF10 < 1/3.

**Decision rules (fixed):**
| Outcome | Reading |
|---|---|
| T1 ρ > 0 significant | Against the filter/impairment auxiliary; for entropic physicalism. |
| T1 ρ < 0 and T2 ρ < 0, both significant | For the filter auxiliary; against entropic physicalism. |
| T2 ρ < 0 significant, T1 not significant | Consistent with the filter auxiliary on activity, but not discriminating (activity loss is compatible with physicalism). |
| T2 ρ > 0 significant | Against the filter auxiliary on activity. |
| Neither significant | Inconclusive at this n; BF reported. |

**G (group level, descriptive, already known):** sign and Wilcoxon p of ΔA, ΔC and ΔC_spec across participants. This bears on the auxiliary as a *state-level* claim ("the self-transcendent state is a state of impaired function"): if ΔC > 0 and ΔC_spec > 0, the state shows more complexity than its spectrum implies, which the strict "impairment" reading does not predict. Not confirmatory, because the ΔC sign is known.

## Secondary and robustness (reported, not decisive)
- S1: T1 with ΔC_spec. S2: T1/T2 with I instead of X. S3: each component of X separately (Holm over 4 × 2). S4: first half of the DMT recording only (inhaled DMT peaks in the first minutes). 
- R1: Pearson instead of Spearman. R2: without bad-epoch rejection. R3: EO baseline instead of EC. R4: activity as alpha-excluded power (1-7 + 13-45 Hz) to check that T2 is not only alpha suppression.
- Exploratory: change in the beliefs scale `MBS-Idealismo` (post − pre) and its rank correlation with X. Sociological only; belief change is not evidence about the world.

## What would change credences
- H15 (new, prior 10-20 %): rises with the "for the filter auxiliary" row; drops with either "against" row; unchanged when inconclusive.
- H3 (consciousness is fundamental): this test bears only on one auxiliary. Bare idealism survives any outcome; the doc records which versions are tested and which are not.

## Software
Python 3, MNE, NumPy/SciPy; LZ76 implemented in `code/E14/lz.py` (unit tested on known sequences before the run); seed 14.
