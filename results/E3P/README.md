# E3-P / E9-P · Between-brain coupling at rest in public EEG hyperscanning data (2026-12-11)

**Line A (common field).** Preregistration: [preregistro/E3P-E9P-hiperescaneo-publico.md](../../preregistro/E3P-E9P-hiperescaneo-publico.md) (committed 2026-12-11 17:57 UTC, before any EEG file was downloaded; SHA-256 of the English version `fd1a673a…59e0`). Code: [code/E3P](../../code/E3P/). Environment: CPU, Python 3.13, MNE 1.13.2, NumPy 2.5.3, SciPy 1.18.1.

## Data
| Code | Dataset | Groups | Hardware | Rest | Task |
|---|---|---|---|---|---|
| D1 | OpenNeuro ds008322 (Duorhythm) | 10 dyads | one shared amplifier | 2 × 2 min (before/after the task) | cooperative rhythmic game |
| D2 | OpenNeuro ds007822 (3-player prisoner's dilemma) | 11 triads | separate devices | 3 min | 40 decision epochs |

All 20 + 33 people passed the bad-channel rule (none excluded). Per-person rejection log in `log.txt`.

## Results (alpha AEC, Fisher z; permutation p over 10,000 matchings with no real group)
| Hypothesis | real − pseudo | p | Time-shift excess (95 % CI) | Orthogonalized (C1) | After waveform/mains regression (C3) | Verdict |
|---|---|---|---|---|---|---|
| **HP3 · D2 rest, separate devices (direct test)** | −0.0028 | 0.93 | −0.0036 (−0.0061 to −0.0011) | −0.0024, p 0.94 | −0.0026, p 0.92 | **null** |
| HP1 · D1 rest, shared amplifier | +0.0063 | 0.014 | +0.0041 (0.0008 to 0.0068), Wilcoxon p 0.024 | +0.0043, p 0.025 | +0.0063, p 0.016 | passes, but **not field evidence by design** (shared hardware, shared room) |
| HP2 · D1 rest after − before cooperating | +0.0072 (0.0002 to 0.0147) | Wilcoxon 0.032 | | | | passes (not Holm-corrected) |
| HP4 · synergy (ΔO-information) D1 rest | +0.0001 | 0.54 | | | | null |
| HP4 · synergy (ΔO-information) D2 rest | +0.0028 | 0.79 | | | | null |
| HP0 · positive control D1 task "simultaneous" | +0.0105 | 0.0001 | | +0.0074, p 0.0001 | +0.0094, p 0.0001 | met |
| HP0 · positive control D2 decision | +0.0036 | 0.009 | | +0.0006, p 0.28 | +0.0028, p 0.036 | met (primary rule) |

Holm over HP1-HP4 (5 tests): no test survives (smallest adjusted p = 0.071).

Full table with all bands and controls: [tabla.md](tabla.md). Raw numbers: `resultados.json`; pair matrices: `*.npz`.

## Reading
- **Direct test (D2): null, with a sensitive pipeline.** People in the same room, at rest, recorded with separate devices are not more alike than people from different triads; the point estimate is slightly negative and the time-shift CI excludes any positive excess above ~0 (upper bound −0.001). The same pipeline does detect the coupling produced by a shared task in the same data (HP0, p = 0.009), so the null is informative within its power (11 triads, 3 min).
- **D1 shows a small resting coupling** (z ≈ 0.006, about a third of the coupling produced by the shared task, 0.0105) that survives orthogonalization and the mains/waveform regression, and is larger after cooperating than before. Fixed in advance as not interpretable as a field: both caps share one amplifier, and across dyads the alpha excess tracks the raw-waveform excess (Spearman ρ = 0.45), the signature of a common technical or environmental source. A shared post-task state (fatigue, arousal, same room events on the same timeline) is the simplest explanation of HP2.
- **Synergy (E9-P):** at rest, joining two or three brains adds no synergy beyond pseudo-groups (both datasets).
- In both tasks the coupling appears in every band and in the raw waveform, including gamma and, in D2, mains; this is what shared stimuli, movements and muscle activity look like. It confirms that the positive control detects shared behaviour, not a field.

## Deviations (declared)
- D2 `pddecision` is published as 40 epochs of 5 s, not a continuous recording; the first 4 s of each epoch were used and epochs were matched by index across groups.
- HP4 in D2 used 2,000 permutations (each needs a new triple), not 10,000.
- The D1 task run stored analytic signals in single precision (memory); rest runs used double precision.
- HP1 pooled time-shift excess = mean of the pre and post excesses per dyad.

## Credences
- H1 (strong common field): stays at 2-5 %. First direct, preregistered, artifact-controlled test at rest is null.
- H12 (exogenous drivers produce detectable synchrony): no change; D1 shows how hardware produces a small "coupling" that a naive analysis would report.
- H9a (synergy in interacting brains): not tested (rest only); no change.

Run: `python code/E3P/hyper.py --d1 <ds008322> --d2 <ds007822> --out results/E3P` then `python code/E3P/summarize.py results/E3P`. Download: `aws s3 sync --no-sign-request s3://openneuro.org/ds008322 <dir>` (same for ds007822).
