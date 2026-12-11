# E14 code

Reanalysis of the open DMT EEG data (Zenodo 3992359) for the filter/impairment auxiliary of analytic idealism (H16).

1. Download all files of Zenodo record 3992359 into one directory and check them against `results/E14/data_sha256.txt`.
2. `python test_lz.py` (LZ76 unit tests).
3. `python features.py <data_dir> features.csv` (≈ 10 min on 4 CPU; needs mne, pyxdf, numba, scipy, pandas).
4. `python analyze.py features.csv <data_dir>/scales_results.csv ../../results/E14`.

Amendment 1 (meditation, OpenNeuro ds001787 + `code/MW_Current_TextFileBIDS.zip`): `python meditation.py features <bids_dir> features.csv <text_dir>` then `python meditation.py analyze features.csv <out_dir>` (put `participants.tsv` next to `features.csv`).
