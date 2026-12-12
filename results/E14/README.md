# E14 results: analytic idealism, filter/impairment auxiliary (H16)

Line A, metaphysical level. Preregistration: [preregistro/E14-analytic-idealism-filter-dmt.md](../../preregistro/E14-analytic-idealism-filter-dmt.md) (PR #38, merged before the analysis was run). Rationale: [docs/10](../../docs/10-analytic-idealism-testability.md). Code: [code/E14](../../code/E14/).

**Data:** open EEG of 35 people who inhaled DMT in natural settings (Pallavicini et al. 2021; Zenodo 3992359). 34 included; S24 excluded by the preregistered rule (12 bad channels, fewer than 16 left). Median 21 channels per participant; clean 2 s epochs per recording 128-350.

## Confirmatory tests (Spearman, n = 34, Holm over T1 and T2)
| Test | ρ | 95 % CI | p (Holm) | BF10 |
|---|---|---|---|---|
| T1 self-transcendence X vs Δ complexity (discriminating) | −0.03 | −0.41 to 0.35 | 1.0 | 0.22 |
| T2 self-transcendence X vs Δ broadband power (filter prediction: negative) | 0.10 | −0.27 to 0.44 | 1.0 | 0.25 |

**Verdict (preregistered rule):** neither significant. Both BF10 < 1/3: moderate evidence for no between-person relation of the size a uniform prior expects. The filter account's predicted relation on activity (ρ ≤ −0.3) lies outside the T2 interval. Entropic physicalism's predicted positive relation on complexity is not seen either. **H16 not supported; the test does not discriminate idealism from physicalism, because neither side's between-person prediction appears.**

## Group level (descriptive, preregistered as non-confirmatory)
| Δ (DMT − eyes closed) | Median | Positive | Wilcoxon p |
|---|---|---|---|
| Broadband power (log10) | +0.08 | 21/34 | 0.04 |
| Power without alpha (1-7, 13-45 Hz) | +0.27 | 27/34 | 2×10⁻⁶ |
| LZ complexity | +0.009 | 22/34 | 0.09 |
| LZ beyond spectrum (C_spec) | +0.005 | 20/34 | 0.16 |

The DMT state shows **more**, not less, EEG power outside the alpha band. This does not fit "self-transcendence = reduced brain function" as a description of the state, with one caveat: in natural settings part of the high-frequency increase can be muscle and movement, which this pipeline does not remove (no ICA was preregistered). Our complexity increase is weaker than the original paper's (different pipeline: average reference, 2 s epochs, adaptive rejection, shuffle normalisation).

## Secondary and robustness (all non-significant, BF10 0.21-0.33)
S1 complexity beyond spectrum ρ 0.17; S2 global intensity (5D total) ρ −0.13 (complexity), 0.12 (power); S3 each component of X, |ρ| ≤ 0.15, Holm p = 1; S4 first half of the DMT recording ρ −0.01 / 0.11; R1 Pearson −0.12 / 0.11; R2 no epoch rejection −0.04 / 0.05; R3 eyes-open baseline −0.02 / −0.07; R4 power without alpha 0.09.

Exploratory: belief in idealism (MBS scale) after vs before DMT: 6 up, 10 down, 18 unchanged (p 0.31); no relation with X (ρ 0.10).

## What this means
- The auxiliary that Kastrup offers as empirical support (self-transcendence tracks brain-function impairment) does not appear in the first between-person test we could run on open data: who has the most self-transcendent experience is not who loses the most EEG power or complexity.
- Bare analytic idealism is untouched: it is empirically equivalent to physicalism on these data by construction ([docs/10](../../docs/10-analytic-idealism-testability.md)).
- Limits: n = 34 resolves only |ρ| ≥ ~0.46 at 80 % power; scalp EEG in natural settings; ratings are retrospective; one drug.

## Credences
H16: 10-20 % → 5-15 %. H3 unchanged.

## Files
`summary.json` (all tests), `per_participant.csv` (derived measures only), `data_sha256.txt`.
