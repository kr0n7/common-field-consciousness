# OSF preregistration: E6 Consciousness transitions in sleep

> English translation. The original (Spanish) is [es/E6-sueno-discontinuidad.md](es/E6-sueno-discontinuidad.md). If the two differ, the Spanish original is the record of what was fixed before data.

Based on [plantilla-osf.md](plantilla-osf.md) and on the protocol in [docs/05-experimentos.md](../docs/05-experimentos.md).

- **Status:** closed with public data (2026-12-11). Analysis fixed before opening any EEG (commit `ccfd963`). Only metadata had been read (DREAM tables `Datasets.csv` and `Data records.csv`, Sleep-EDF file listing).

## Hypotheses
- **H1 (report separation):** the EEG of the last 24 s before a provoked awakening separates "experience" from "no experience" (Q1, correlates).
- **H2 (sleep-onset bifurcation):** the trajectory into sleep has an inflection point before scored onset (H2a) and signs of critical slowing before it (H2b: rise in variance and autocorrelation).

## Data (existing, public, not analysed before)
- **H1, primary:** DREAM (Monash, CC BY 4.0) "Tononi Serial Awakenings" (Siclari et al. 2017; N2; EGI 257 channels; 500 Hz).
- **H1, replication:** DREAM "Zhang & Wamsley 2019" (58 channels, 400 Hz; N1, N2, N3, REM, wake).
- **H2:** Sleep-EDF Expanded, sleep-cassette (PhysioNet, official AWS mirror `physionet-open`; 153 nights, 78 subjects; Fpz-Cz and Pz-Oz at 100 Hz; 30 s R&K hypnogram).

## H1 analysis
- **Labels:** `Experience` = 1, `No experience` = 0. `Without recall` and `Unknown` are excluded. Labels from the DREAM `Data records` table.
- **Inclusion:** recordings with ≥ 24 s of EEG before the end are used. If the recording is longer, the last 24 s.
- **Preprocessing:** 0.5-45 Hz filter, average re-reference, resampling to 250 Hz (Zhang: 200 Hz). Channels with variance > 5× the median are interpolated if positions are available; otherwise they are set to zero.
- **Baseline:** log-power (Welch, 4 s) in delta 1-4, theta 4-8, alpha 8-12, sigma 12-16, beta 16-25, gamma 25-40 Hz per channel; standardised; L2 logistic regression (C = 1, balanced weights).
- **UBM:** frozen UBM tiny, revision `ff11aae548ba58e318f041e2aed581ee69f85383`; 3 windows of 8 s; mean over tokens and windows; same logistic regression.
- **Validation:** leave-one-subject-out; metric = balanced accuracy; p = permutation (1,000) of labels within each subject.
- **Replication:** Zhang & Wamsley, NREM awakenings only (N1, N2, N3). A stage-only reference is also reported.
- **H1 criterion:** supported if UBM **or** baseline give balanced accuracy > 0.5 with p < 0.05 in the primary **and** the same method replicates with p < 0.05. If one method supports and the other does not, it is reported per method. If it does not replicate: "does not replicate".
- **Secondary (E6 hardware):** repeat the baseline with the 4 channels closest to AF7, AF8, TP9 and TP10 (Muse S) by 3D position.
- **Secondary (posterior hot zone, Siclari 2017):** mean delta power in posterior channels (y > 0 negative, z > 0 in head coordinates, behind Cz): experience < no experience; paired sign test per subject.

## H2 analysis
- **Sleep onset (SO):** first epoch (not W, not MT) that opens a run of ≥ 10 consecutive epochs (5 min) of sleep, after lights-off time (`SC-subjects.xls`). Inclusion: ≥ 30 min of recording before SO and ≥ 10 min after.
- **Trajectory:** Fpz-Cz (primary) and Pz-Oz (secondary), 0.5-30 Hz filter, 5 s windows. Depth index = log(power 1-8 Hz / power 8-30 Hz). Analysis window [-30, +10] min relative to SO.
- **H2a (inflection):** per night, two-segment linear fit (continuous hinge, 5 s grid search between -25 and +5 min) of the smoothed index (1 min moving average). t* = hinge. Statistic: median of t* across nights (one per subject: the first night) with 95 % subject-level bootstrap CI (10,000). **Met** if the CI lies entirely < 0 (inflection before SO). External reference: Grossman et al. (~4.5 min before).
- **H2b (critical slowing):** detrended index series (subtraction of a 2 min Gaussian kernel). In 3 min moving windows: variance and lag-1 autocorrelation (5 s step). Kendall τ of each indicator between -20 min and t*. Control: the same computation on a wake window of equal duration ending ≥ 40 min before SO, only if it is ≥ 90 % W. **Met** if τ(pre-SO) > τ(control) with one-sided paired Wilcoxon p < 0.05 in **both** indicators (Fpz-Cz). If a night lacks a control, it is excluded from H2b.
- **UBM layer (H2c, secondary):** UBM tiny embeddings of 8 s windows with Fpz and Pz (position of the active electrode of each bipolar pair); logistic wake vs sleep probe (scored epochs, ±30 min of SO) with 5 subject-level folds. The probe's sleep probability replaces the index and H2a is repeated. The probe's t* is compared with that of the spectral index.

## Results (2026-12-11)
Details: [results/E6](../results/E6/README.md).
- **H2a MET:** median inflection −7.1 min before SO (CI −9.3 to −5.1; Fpz-Cz; 78 subjects). Pz-Oz −6.2.
- **H2b NOT MET:** neither variance nor autocorrelation rises before SO compared with control wake (p 0.99 and 0.61).
- **H2c:** UBM wake/sleep probe 0.85; its t* −8.5 min (CI −10.3 to −6.8).
- **H1 NOT SUPPORTED:** Tononi 0.48 baseline / 0.52 UBM; Zhang 0.54 / 0.52; all p > 0.3.

## Deviations (declared after opening data)
- H1: the EGI Cz reference channel is flat; it is marked bad and interpolated along with the high-variance channels ("variance < 0.001× median" was added).
- H1: filtering and referencing are applied to the whole recording and the last 24 s are then cut. UBM receives the whole recording with the 3 windows in the last 24 s, because its high-pass (0.1 Hz, 33 s FIR) does not admit 24 s segments.
- H1: Muse-like uses the channel with the same name if it exists (Zhang: AF7, AF8) and otherwise the closest by Euclidean distance (Tononi: E46, E10, E91, E216; Zhang: TP7, TP8).
- H2: exploratory analysis added post hoc (`h2_explora`): position of t* relative to the first scored sleep. It does not count towards the criteria.
