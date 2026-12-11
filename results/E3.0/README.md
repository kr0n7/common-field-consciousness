# E3.0 · Results with real data (2026-12-10)

Code: [code/E3.0](../../code/E3.0/README.md) · Preregistration: [preregistro/E3.0-validacion-ubm.md](../../preregistro/E3.0-validacion-ubm.md)

Environment: CPU, Python 3.13, MNE 1.13.2, universal-brain 0.1.1, UBM tiny revision `ff11aae548ba58e318f041e2aed581ee69f85383`. Data hashes in `sha256_datos.txt`.

## Criterion B (hardware gate) · MNE sample, 289 trials, 4 classes, chance 0.25
Balanced accuracy (95 % bootstrap CI). Midpoint = (0.25 + full)/2.

| Method | full | muse4 | openbci8 | Midpoint |
|---|---|---|---|---|
| Baseline (25 Hz ERP + LR) | 0.630 (0.574-0.683) | 0.471 (0.413-0.525) | 0.664 (0.614-0.715) | 0.440 |
| Frozen UBM tiny | 0.353 (0.299-0.410) | 0.346 (0.293-0.399) | 0.391 (0.336-0.448) | 0.301 |

**Preregistered decision:** muse4 ADEQUATE (it fails with no method), openbci8 ADEQUATE → **2× Muse S Athena**.
Nuances: muse4 loses 16 points against full with the baseline (its CI does lie below full); openbci8 matches full. UBM tiny performs much worse than the baseline (0.35 vs 0.63): do not use it as the main method in E3.

## Criterion C (AEC synchrony) · Enophones, 16 dyads × 4 tasks × 2 modalities
- **Preregistered (no re-reference, fixed threshold 150 µV peak to peak): NOT EVALUABLE.** No epoch passes: raw signal from dry electrodes, median peak to peak 1-40 Hz ≈ 900 µV. `aec_resumen.json`.
- **Exploratory (not preregistered, added after seeing data):** robust per-recording threshold (median + 3·MAD).
  - Ear re-reference (`exploratorio_ears_robust/`): real alpha interaction z = 0.40 vs pseudo 0.003 (p_pseudo < 0.001, p_shift < 0.001); after 50 Hz covariate z = 0.26. Rest z = 0.71; online z = 0.49; in person z = 0.30. Spearman AEC-time of day in pseudo ρ = -0.01.
  - No re-reference (`exploratorio_noref_robust/`): same pattern (interaction 0.48, rest 0.90).
  - **Interpretation: shared technical artifact, not brain coupling.** The ear channels of the two members (different people, also online) correlate in broadband up to |r| = 0.82; the effect is larger at rest than in interaction and larger online than in person; z = 0.9 (r ≈ 0.7) is implausible between brains. The pseudo-dyad and shift nulls do not control for a common acquisition source.
- **Conclusion C:** pipeline NOT ready for E3. A common-artifact control is missing: correlation between the reference (ear) channels of both members as covariate and exclusion criterion, and checking in E3 that the two devices do not share receiver/host/power supply.

## Files
`criterio_b.json`, `criterio_b_log.txt`, `aec_resumen.json`, `aec_pares.csv`, `aec_log.txt`, `inventario_enophones.txt`, `sha256_datos.txt`, `exploratorio_*/`.
