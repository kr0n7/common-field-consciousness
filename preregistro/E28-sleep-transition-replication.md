# Preregistration E28: replication of the E6 pre-onset trajectory turn on a second public sleep EEG dataset (H30)

- **Status:** preregistered 2026-12-15, **not run**. Only the HMC file list, license and one annotation file (SN001_sleepscoring.txt, to confirm the format and the "Lights off" annotation) were read; no EEG was downloaded.
- **Line:** B (consciousness transitions), replication of E6 H2a/H2b (issue #70 item 8). Replication only: no extension before it passes.

## 1. Question and hypothesis
E6 on Sleep-EDF (78 subjects): the wake→sleep spectral trajectory turns 7.1 min before scored sleep onset (CI −9.3 to −5.1), with no critical slowing.
- **H30a:** on an independent dataset with the frozen pipeline, the median hinge t* lies before sleep onset (95 % CI entirely < 0).
- **H30b:** critical-slowing indicators rise before the turn (as E6 H2b; E6 found no support).
- Prior credence (AI): H30a 65-80 %, H30b 10-20 %.

## 2. Data
Haaglanden Medisch Centrum Sleep Staging Database (PhysioNet `hmc-sleep-staging` 1.1, public, unsigned S3 `physionet-open`): 151 whole-night PSGs, AASM scoring by sleep technicians, "Lights off" annotation. Clinical population (sleep-disorder referrals, mean age 54): declared as a difference from Sleep-EDF.
- **Channels (deviation from E6, fixed now):** HMC has no Fpz-Cz or Pz-Oz. Primary: F4-M1 (frontal, closest to Fpz-Cz); secondary: O2-M1 (occipital, closest to Pz-Oz). Resampled to 100 Hz as Sleep-EDF.
- **Epoch mapping:** "Sleep stage W/N1/N2/N3/R" → W/1/2/3/R; "Lights off" replaces the `SC-subjects.xls` lights-off time.

## 3. Analysis
Frozen E6 code (`code/E6/h2_sleepedf.py`) with only a loader for HMC EDF/annotations added (`code/E28/`). Same definitions: sleep onset (first non-W epoch opening ≥ 10 consecutive sleep epochs after lights off), inclusion (≥ 30 min before SO, ≥ 10 min after), depth index log(P1-8 / P8-30), 5 s windows, 1 min smoothing, hinge grid −25 to +5 min, bootstrap 10,000 over subjects; H2b indicators and wake control exactly as E6.
- **Two routes (rule 10):** t* is computed by the E6 grid search and, independently, by a continuous piecewise-linear least-squares fit (`scipy.optimize`, 20 starts); median t* must agree within 5 s.
- **Synthetic fixture first:** a generated night with a planted turn at −6 min and one with no turn must give t* within ±1 min and a CI including 0, respectively, before HMC is loaded (added to `code/run_checks.sh`).

## 4. Decision rules
- **H30a replicated:** CI entirely < 0. Compared descriptively with E6 (−7.1 min).
- **H30a not replicated:** CI includes or is above 0. Then E6 H2a is reported as not replicated on a clinical population.
- **H30b:** as E6 H2b.

## 5. Stopping rule
- **Closes the E6 trajectory line:** H30a not replicated.
- **If replicated:** the extension (e.g. relation to the first subjective sleep report) is proposed as a separate preregistration.

## 6. Cost
~30 GB download, CPU ~1-2 h.
