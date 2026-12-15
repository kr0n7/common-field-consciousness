# 13 · Reproducibility and CI baseline

Status: established 2026-12-15 (issue #72). This page is the maintained inventory of what can be checked automatically, how, and what remains manual. **Passing CI is not a replication of any scientific claim.** It only shows that the code still compiles, that synthetic pipelines with known ground truth still return the right verdict, and that the Lean library still builds with the declared axioms. Independent routes (rule 10) and adversarial review stay required for key claims.

## Supported checks

| Check | Command (from repo root) | Environment | Inputs | Positive / negative case |
|---|---|---|---|---|
| Python syntax | `python -m compileall -q code` | any Python ≥ 3.12 | none | n/a |
| E8 CHSH pipeline | `cd code/E8 && python -m pytest -q test_chsh.py` | `code/requirements-ci.txt` | simulated, fixed seeds | local model stays ≤ 2; quantum model detected; signalling, PR-box and silent post-selection flagged |
| E8-B sealed ingestion | `cd code/E8/humanos && python test_ingesta.py` | same | synthetic CSVs in a temp folder | valid pair accepted; leaked/lossy pairs rejected |
| E14 Lempel-Ziv | `cd code/E14 && python test_lz.py` | same (numba) | synthetic signals | known complexity ordering; phase randomisation |
| E3.0 synthetic ground truth | `cd code/E3.0 && python test_sintetico.py` | same (mne, scikit-learn) | synthetic EEG.mat, fixed seeds | criterion C MET with planted coupling, NOT MET without it |
| All Python checks | `bash code/run_checks.sh` (set `PYTHON=` to choose the interpreter) | `pip install -r code/requirements-ci.txt` | none | as above |
| Lean build | `cd formal && lake exe cache get && lake build CFC.Basic` | elan; toolchain from `formal/lean-toolchain`, Mathlib from `formal/lake-manifest.json` | Mathlib cache (or ~40 min source build) | n/a |
| Lean axiom audit | `cd formal && bash check_axioms.sh` | same | none | fails on `sorryAx`, on any axiom other than `propext`, `Classical.choice`, `Quot.sound`, or on a missing report |

CI (`.github/workflows/ci.yml`) runs the Python checks and the Lean build plus axiom audit on every pull request and on pushes to `main`. If the Mathlib cache cannot be fetched, the job prints a warning and builds Mathlib from source; it never skips the proof check.

## Not covered by CI (manual, data-, model- or hardware-dependent)

| Exp. | Why manual | Inputs (labelled, not replaced by defaults) | Main extra dependencies |
|---|---|---|---|
| E1, E18, E21 | network downloads of GCP 1 / GCP 2 data (global-mind.org, gcp2.net) | public, large; not redistributed here | numpy, pandas |
| E3.0 `test_control.py` | positive control on real Enophones recordings | public EEG.mat (path as argument) | mne, scikit-learn |
| E3P | OpenNeuro hyperscanning downloads | public (ds008322, ds007822) | mne, pandas |
| E4, E5, E8-A, E10, E19 | open-weights LLM inference (GGUF or HF), CPU hours | model weights (hashes in `results/modelos_sha256.txt`) | llama_cpp, torch, transformers |
| E6 | Sleep-EDF and DREAM downloads | public EEG | mne, scikit-learn, joblib |
| E7, E22 | human similarity matrices + model forward passes | public human data (OSF); HF weights | transformers, POT (`ot`) |
| E13 | public *Physarum* dataset | public (SPSS files) | pyreadstat, statsmodels |
| E14 | public DMT and meditation EEG | public EEG | mne, numba |
| E15, E16 | NDERF metadata; dream database + ONNX embedder | public | statsmodels, onnxruntime |
| E17 | exact IIT Φ (PyPhi) | simulation only, but hours of CPU | pyphi |
| E20 | public similarity data via R packages | public (OSF, CRAN mirrors on GitHub) | pandas, rdata |
| E8-B humans | needs participants | none collected | — |

Each experiment keeps its own preregistered analysis and declared deviations in `results/<E>/README.md`. No result, preregistration, hypothesis or credence was changed to make CI pass.

## Known gaps (next steps, in order)
1. Synthetic positive/negative fixtures for E21 (planted variance co-modulation vs none) and E20 (planted triangle violations vs a true metric).
2. Per-experiment requirement files for the manual analyses above (versions as used in each results README).
3. New lines E23-E29 add their synthetic fixtures to `code/run_checks.sh` before touching real data.
