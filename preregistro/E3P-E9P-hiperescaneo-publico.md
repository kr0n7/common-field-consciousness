# Preregistration E3-P / E9-P: between-brain coupling and synergy at rest, using public EEG hyperscanning data

Line A (common field). Public-data phase of [E3](E3-sincronia-eeg.md) (weak H1, condition (c) "no stimulus") and [E9](E9-sinergia-diadas.md) (H9a). Replaces own hardware with two public hyperscanning datasets. Applies the artifact controls learned in [E3.0](../results/E3.0/README.md) (a shared artifact that mimicked coupling).

- **Status:** fixed 2026-12-11, before downloading any EEG file. The SHA-256 of this file is published with the results. (English translation of the Spanish version committed in the same PR; content unchanged.)
- **Data seen before fixing:** metadata only (README, `participants.tsv`, `*_eeg.json`, `*_channels.tsv`, one D2 rest `events.tsv`, file listings and sizes). No EEG values.

## 1. Question and logic
If there is a coupling between minds that does not go through stimuli or behaviour (common field), it should show up in people sharing a space **at rest**, with no common task: activity of members of a real group should be more alike than that of members of different groups (pseudo-groups) and than that of the same pair with a time shift. Trivial common sources (recording hardware, mains, room) produce the same pattern. Therefore any positive result must survive the artifact controls fixed here, and is interpreted according to the hardware type.

## 2. Data
| Code | Dataset | Groups | Rest | Hardware | Task (positive control) |
|---|---|---|---|---|---|
| D1 | OpenNeuro ds008322 "Duorhythm" | 10 dyads (20 people) | 2 min before and 2 min after the task, eyes open, fixation cross | **one shared** BrainAmp amplifier for both caps (64 + 64 channels, 1000 Hz, ref. FCz) | cooperative rhythmic game, 12 s trials "simultaneous", "alternating", "free" |
| D2 | OpenNeuro ds007822 prisoner's dilemma triads | 11 triads (33 people) | `pdrest`, 3 × 60 s | 19 channels 10-20, 300 Hz, separate synchronized devices (per the paper) | `pddecision` |

Interpretation fixed in advance: **D1 cannot give evidence of a field** even if positive (shared amplifier); it measures how much spurious coupling the hardware produces, and tests HP2. **D2 is the direct test** (separate devices), with the limitation that the room is still shared.

## 3. Hypotheses (one-sided)
- **HP1 (D1, rest pre + post):** real coupling > pseudo-dyads and > time-shifted.
- **HP2 (D1):** the real excess (over time shift) is larger in the rest after cooperating than before.
- **HP3 (D2, rest, direct test):** real coupling > pseudo-triads and > time-shifted.
- **HP4 (E9-P, synergy):** between-person O-information in real groups is lower (more synergy) than in pseudo-groups, at rest (D1 and D2 separately).
- **HP0 (positive control, sensitivity):** in the task (D1 "simultaneous" trials; D2 `pddecision`) real > pseudo. If HP0 fails in a dataset, its rest nulls are declared **non-informative**.

## 4. Preprocessing (same for D1 and D2)
- Channels: the 19 10-20 channels present in both datasets (Fp1, Fp2, F7, F3, Fz, F4, F8, T7/T3, C3, Cz, C4, T8/T4, P7/T5, P3, Pz, P4, P8/T6, O1, O2). In D1 the two caps are separated per the metadata.
- D1 is resampled to 250 Hz with anti-aliasing; D2 kept at 300 Hz.
- Bad channel: |robust z of log-variance| > 5 relative to the person's channels; interpolated by the mean of its 10-20 neighbours (person excluded if > 4 bad).
- **Average reference per person** (removes anything common to all channels of a person, including a shared physical reference).
- Zero-phase FIR filter 1-45 Hz. Non-overlapping 4 s epochs. Epoch rejected if the maximum peak-to-peak across channels exceeds median + 3·MAD (×1.4826) of that recording (robust E3.0 criterion). A pair epoch is used only if valid in both members.
- Time alignment: D1 shares a clock (sample alignment). D2: by recording start; if member lengths in a triad differ by > 1 s, by the first common event; if not alignable, the triad is excluded and reported.
- D1 rest: pre and post separately (HP2) and pooled (HP1). D1 task: 12 s trials, 4 s epochs within each trial. D2 task: the whole `pddecision` recording.

## 5. Primary metric
- **Alpha AEC** (8-13 Hz): Hilbert envelope, Pearson correlation per epoch between every channel of A and every channel of B (19 × 19 pairs), Fisher z, mean over pairs and epochs = pair Z. In triads, mean of the 3 pairs.
- Secondary: theta 4-8, beta 13-30, gamma 30-45 Hz (reported, no decision).

## 6. Nulls (both required)
- **Pseudo-groups:** members of different groups, same dataset and condition, aligned by start and cropped to common length. Statistic: real mean − pseudo mean. Permutation p: 10,000 random matchings with no real group (D1: "person 1" matched with "person 2" of another dyad; D2: triads with one person from each slot S01/S02/S03 from different triads). p = (1 + # ≥ real)/(1 + 10,000).
- **Time shift:** same pair with B circularly shifted by multiples of 4 s between 12 s and length − 12 s; pair excess = real − mean of shifts. Test: one-sample Wilcoxon > 0 across groups.

## 7. Artifact controls (gate: the effect counts only if it passes all three)
- **C1 orthogonalized:** orthogonalized alpha AEC (Hipp 2012, symmetric) between people. Removes any common zero-lag component (hardware, mains, reference). Must remain real > pseudo (p < 0.05).
- **C2 waveform:** correlation of the raw 1-45 Hz filtered signal (not the envelope) between people, mean |r| over channel pairs. Two brains do not share a zero-lag waveform; an artifact does.
- **C3 mains:** AEC at 58-62 Hz (signal before the 1-45 filter). Gate: the alpha real − pseudo excess must remain > 0 (permutation p < 0.05) after regressing, at pair level, alpha AEC on C2 and C3.
- The correlation between the alpha excess and C2/C3 per pair is also reported.

## 8. E9-P: synergy (HP4)
- Variables: mean alpha envelope in 5 regions per person (frontal: Fp1 Fp2 F7 F3 Fz F4 F8; central: C3 Cz C4; temporal: T7 T8 P7 P8; parietal: P3 Pz P4; occipital: O1 O2), log, downsampled to 4 Hz, z-scored per person, valid epochs only.
- O-information with Gaussian estimator (Rosas 2019). Group statistic: ΔO = O(all) − Σ O(each person). ΔO < 0 = the union adds synergy.
- Null: pseudo-groups with the same permutation scheme (one-sided, real < pseudo).

## 9. Decision
- α = 0.05 one-sided per hypothesis; Holm over HP1-HP4 reported separately.
- **"Coupling at rest" in a dataset** = HP1/HP3 with p < 0.05 in both nulls **and** gate C1-C3 passed.
- **"Common-field candidate"** = only if met in **D2** (separate devices) and HP0 holds in D2. Even then the shared-room confound remains (light, sound, ventilation, visible movement); declared, and replication in E3 with people in separate rooms is required.
- If HP3 is null with HP0 positive: evidence against a common field detectable with scalp EEG at rest at this scale (small N: only large effects detectable; the CI of the excess is reported).

## 10. Power and limits
- D1 N = 10 dyads, D2 N = 11 triads. The permutation test with 10-11 groups has minimum p ≈ 1/10,000 but power only for large effects (d ≳ 0.8). Effect size and bootstrap CI (2,000) of the excess are reported.
- Short rest (D1 2 min, D2 3 min) → ~30-45 epochs per recording.

## 11. Exploratory (declared, no decision)
- D1 task: "simultaneous" vs "alternating" vs "free". Relation of the excess with `acquaintance_length` (D1).
- Same analysis with E11 covariates (recording time if present in metadata).
