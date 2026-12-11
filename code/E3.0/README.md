# E3.0 · Prior validation with UBM and public data

Protocol: [docs/05-experimentos.md](../../docs/05-experimentos.md) · Preregistration: [preregistro/E3.0-validacion-ubm.md](../../preregistro/E3.0-validacion-ubm.md)

## What it does
- `criterio_b.py` (hardware gate): MNE sample, 60 EEG, 4 classes, 0-1 s window. Real position-based subsets: `muse4` (AF7, AF8, TP9, TP10), `openbci8` (Fp1, Fp2, C3, C4, P7, P8, O1, O2) and `full`. Methods: baseline (25 Hz ERP + logistic regression) and frozen UBM tiny (revision `ff11aae5`, token mean + logistic regression). Balanced accuracy, 95 % bootstrap CI.
- `aec.py` (criterion C + H12 controls): Enophones (16 dyads, 4 dry channels, 250 Hz, in person/online, rest/puzzle/dominoes). Alpha AEC 8-12 Hz on C3/C4, 4 s epochs, real vs pseudo-dyads and vs time shift; power-grid control (48-52 Hz AEC as covariate) and time-of-day control (pseudo-dyads with start < 2 h apart, Spearman AEC-time distance).
- `enophones.py`: tolerant reader for `EEG.mat` (the exact nesting is not documented).
- `test_sintetico.py`: known ground truth. With coupling → criterion C MET; without it → NOT MET. Passes (2026-12-10).

## Decision rules (fixed before seeing data)
- **Criterion B:** midpoint = (0.25 + `full` accuracy)/2 per method. A subset fails with a method if the upper bound of its CI lies below the midpoint. It is discarded only if it fails with both methods.
- **Hardware:** `muse4` ADEQUATE → 2× Muse S Athena. `muse4` DISCARD and `openbci8` ADEQUATE → 8-channel OpenBCI. Both DISCARD → revise E3 before buying.
- **Criterion C:** in interaction (puzzle + dominoes), real AEC > pseudo with p < 0.05 (permutation) and > shift with p < 0.05 (paired sign), and it stays > 0 after removing the 50 Hz AEC. Otherwise the pipeline is not ready for E3.

## Run
`bash code/E3.0/run.sh` (CPU, ~2 GB of downloads). Needs network access to `ndownloader.figshare.com`, `huggingface.co` (+ CDN) and `osf.io`. Results in `results/E3.0/`.

## Status
2026-12-10: run with real data, see [results/E3.0](../../results/E3.0/README.md). Criterion B: muse4 and openbci8 ADEQUATE → Muse S Athena. Preregistered criterion C: NOT EVALUABLE (the 150 µV threshold rejects everything); exploratory with a robust threshold gives an effect, attributable to a shared technical artifact. Pipeline not ready for E3.

Network notes: MNE sample (OSF) is served from an Oracle Cloud host that had to be allowed; the UBM weights need `HF_HUB_DISABLE_XET=1` if `cas-server.xethub.hf.co` is not allowed. `aec.py` accepts `--ref ears` and `--ptp robust` (exploratory).
