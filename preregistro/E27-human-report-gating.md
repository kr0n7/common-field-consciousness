# Preregistration E27: detection without identification in humans, a baseline for E5 (H29)

- **Status:** preregistered 2026-12-15, **not run**. No dataset has been downloaded.
- **Line:** B (AI vs human minds), introspection sub-line, human baseline for E5 (issue #70 item 7). Separate from Line A.

## 1. Question
E5 finds, in open models, a detection signal for an injected concept without identification (identification 0-8 %) and localisation failing at the output. Masking and attentional-blink paradigms produce the analogous dissociation in humans: a stimulus is detected above chance while its identity is not reported. A human baseline tells whether the E5 profile is unusual or the normal shape of a capacity-limited report channel.

## 2. Hypothesis
- **H29:** in public human masking/attentional-blink data with both a detection and an identification response per trial, there is a regime (stimulus strength or lag) where detection sensitivity d′ > 0 while identification is at chance, and identification accuracy never exceeds what detection sensitivity allows (identification-given-detection ≤ detection).
- Prior credence (AI): 70-85 % (the dissociation is classic; the test is whether it holds in reusable public trial data with the frozen rule).

## 3. Data (selection rule, fixed before search)
A dataset qualifies if it is public with trial-level data and has, on the same trials, a detection response (present/absent or seen/unseen) and an identification response (n-alternative forced choice) with a manipulated visibility variable (mask SOA, contrast or attentional-blink lag), ≥ 10 participants. Search: OSF and figshare ("masking" | "attentional blink" | "blindsight" | "subjective visibility") × ("trial-level" | "raw data"); the Confidence Database (OSF s46pr) is screened by its metadata table for datasets with two responses per trial. The search and every dataset screened are logged in `results/E27/search.md` before any trial file is opened. Up to 3 qualifying datasets are used, chosen by number of participants.

## 4. Analysis
Per participant and visibility level: detection d′ (log-linear correction); identification accuracy vs chance 1/n; identification accuracy on trials reported as "not seen". Group test: one-sample t and Wilcoxon over participants; Bayes factor (default JZS, r = 0.707).
- **Dissociation regime:** visibility levels where group detection d′ > 0 (p < 0.05, Holm over levels) and identification accuracy is equivalent to chance (TOST ±5 points, α = 0.05).
- **Bound check:** for each level, identification accuracy ≤ (1/n) + (1 − 1/n)·P(correct detection) within CI.

## 5. Decision rules
- **H29 supported:** a dissociation regime exists in ≥ 2 of the qualifying datasets and the bound holds at every level.
- **H29 refuted:** no dissociation regime in any qualifying dataset (identification tracks detection at all levels).
- **Not evaluable:** fewer than 2 qualifying datasets; then reported as such.
- **Cross-line reading (fixed now):** a supported H29 means the E5 profile (detection without identification) matches a known human capacity limit; it is not evidence that the model's report channel is "conscious". Interpretation in the results README needs a human sign-off (rule 13).

## 6. Stopping rule
- **Closes:** H29 refuted or not evaluable after the full search.
- **Reopens:** a new public dataset meeting Section 3.

## 7. Cost
CPU minutes after download.
