# OSF preregistration: E3 Brain synchrony between two people

> English translation. The original (Spanish) is [es/E3-sincronia-eeg.md](es/E3-sincronia-eeg.md).

Based on [plantilla-osf.md](plantilla-osf.md) and on the protocol in [docs/05-experimentos.md](../docs/05-experimentos.md). Fields prefilled from the protocol; anything marked **TO BE FIXED** is decided before registration.

- **Status:** draft

## Hypotheses
- H1 (weak): synchrony in (a) interaction > fake pairs.
- H2: (a) > (b) after removing what the shared stimulus predicts.
- H3 (strong): (d) separation + intention > (c) separation without stimulus.

## Design
- Conditions (a)-(d) in machine-randomised order; identical instructions in (c) and (d).
- Prior test of clock offset with a common event.
- Hardware according to the outcome of E3.0.

## Sampling
- Number of sessions computed from the E3.0-A effect. **TO BE FIXED.**

## Variables and analysis
- Primary metric: AEC in a fixed band (**TO BE FIXED** band), epochs ≥3 s.
- Nulls: pseudo-pairs, time shift, condition (c).
- Covariates: accelerometer and PPG; exclude windows with speech from the primary analysis.
- Exploratory: UBM embeddings (200 Hz, 0.1-75 Hz, 50 Hz notch, 8 s windows).

## Exogenous controls (E11, added 2026-12-10)
- Covariates: hourly Kp (GFZ), 50 Hz amplitude per recording, local time, temperature.
- Extra null: pseudo-pairs shifted by ±24 h and ±7 days.

## Exogenous controls (E11, H12)
- Covariates: Kp index (GFZ Potsdam, hourly), 50 Hz amplitude in each recording, local time, temperature.
- Extra null: pseudo-pairs shifted by ±24 h and ±7 days. Only the simultaneous excess that survives the covariates counts.
