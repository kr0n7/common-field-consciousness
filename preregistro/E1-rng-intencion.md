# OSF preregistration: E1 RNG + intention

> English translation. The original (Spanish) is [es/E1-rng-intencion.md](es/E1-rng-intencion.md).

Based on [plantilla-osf.md](plantilla-osf.md) and on the protocol in [docs/05-experimentos.md](../docs/05-experimentos.md). Fields prefilled from the protocol; anything marked **TO BE FIXED** is decided before registration.

- **Status:** draft (home-made design). Superseded by [amendment 1](E1-enmienda1-gcp.md): confirmatory analysis on public GCP data.

## Hypotheses
- H1: directed intention shifts the mean of a physical random generator (high > low).

## Design
- 1-min blocks; order high / low / no intention assigned by machine and revealed at the start of each block.
- Control: runs with nobody present, same schedule.
- Source: hardware TRNG; OS RNG as control.

## Sampling
- N in bits: ~6.2 M bits per condition (50.05 % vs 50 %, α=0.05 one-sided, power 0.8).
- Stopping rule: on reaching N in bits. **TO BE FIXED:** number of sessions and schedule.

## Analysis
- Primary: cumulative z of the high-low difference (a single test).
- Bayes factor with a narrow prior centred on 0. **TO BE FIXED:** prior scale.
- Declared minimum detectable effect: ~0.0006 in proportion.
- Choosing windows or events post hoc is forbidden.

## Publication
- Raw bits with timestamp, script and hash of the preregistration.
