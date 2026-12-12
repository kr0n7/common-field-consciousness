# E14 amendment 1 results: meditation depth vs EEG activity and complexity (H16)

Line A, analytic idealism (filter / impairment auxiliary). Preregistration: [preregistro/E14-amendment1-meditation.md](../../../preregistro/E14-amendment1-meditation.md) (PR #40), with deviation 1 (PR #41, answers taken from the presentation text files because the BIDS events files miss responses; recorded before any EEG-answer association was computed). Code: [code/E14/meditation.py](../../../code/E14/meditation.py).

**Data:** OpenNeuro ds001787, 24 meditators (12 expert, 12 novice), 40 sessions. 930 probes analysed (4 dropped for incomplete answers; session sub-023 ses-01 has no valid probe in its text file; sessions sub-013 and sub-014 align on only 5 and 4 events and use the offset rule). Depth answers: 0 = 85, 1 = 347, 2 = 334, 3 = 164. Window: 18 s of EEG before each probe.

## Confirmatory (linear mixed models, Holm over M1 and M2)
The preregistered random-slope models did not converge; the preregistered fallback (random intercept) was used.

| Model | β per depth point (SD units, within session) | 95 % CI | p (Holm) |
|---|---|---|---|
| M1 activity (broadband power) | −0.12 | −0.17 to −0.06 | 5×10⁻⁵ |
| M2 complexity (LZ) | +0.05 | −0.02 to 0.12 | 0.18 |

**Verdict (preregistered rule):** "M1 β < 0 significant, M2 not > 0: consistent with the filter auxiliary in meditation; **not discriminating**." Deeper moments of the same person show less EEG power, and not less complexity.

## Secondary (reported, not decisive)
| Test | Result |
|---|---|
| S1 complexity beyond spectrum | β +0.06, p 0.24 |
| S2 without tiredness covariate | power −0.12 (p < 10⁻⁴); complexity +0.08 (p 0.26) |
| S3 mind wandering instead of depth (control) | power +0.13 (p 0.0006); complexity −0.10 (p 0.02): the mirror of depth on power |
| S4 per-person Spearman, Fisher-z mean | power ρ −0.15 (p 0.01); complexity ρ +0.09 (p 0.28) |
| S5 power without alpha | β −0.16 (mixed-model SE singular; cluster-robust OLS p 0.0001; per-person ρ −0.19, p 0.0004) |
| S6 depth × expert | power +0.10 (p 0.19); complexity −0.24 (p 0.0003) |

Descriptive split behind S6 (per-person ρ): novices power −0.21, complexity **+0.23**; experts power −0.09, complexity −0.05. The complexity link differs by group and has no consistent sign overall.

## What this means
- The filter auxiliary's direction on **activity** holds within persons in meditation: deeper = less broadband power, also without alpha. The DMT test (E14) found the opposite at state level and nothing between persons.
- As preregistered, this does **not** favour idealism over physicalism: less power in deep absorption has ordinary physiological readings (less movement, less sensory and verbal processing), and mind wandering shows the mirror pattern.
- The "impairment" reading on **complexity** is not supported: depth does not lower complexity (novices trend the other way).
- Taken with E14: the filter auxiliary fits one context on activity (meditation) and fails another (DMT); its complexity claim fails both. It is not a general law and does not separate the two metaphysics.

## Credences
H16 stays at 5-15 % (the confirming row was declared non-discriminating in advance). H3 unchanged.
