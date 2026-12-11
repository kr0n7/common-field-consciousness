# E3-P / E9-P · Public EEG hyperscanning (Line A)

Preregistration: [preregistro/E3P-E9P-hiperescaneo-publico.md](../../preregistro/E3P-E9P-hiperescaneo-publico.md) · Results: [results/E3P](../../results/E3P/README.md)

```
pip install mne pandas scipy awscli
aws s3 sync --no-sign-request s3://openneuro.org/ds008322 data/d1
aws s3 sync --no-sign-request s3://openneuro.org/ds007822 data/d2
python code/E3P/hyper.py --d1 data/d1 --d2 data/d2 --out results/E3P   # ~40 min on 4 CPUs
python code/E3P/summarize.py results/E3P
```
`--skip-task` runs rest + D2 only; `--only-task` adds the D1 task positive control to an existing run.
