# E6 · Consciousness transitions in sleep

Protocol: [docs/05-experimentos.md](../../docs/05-experimentos.md) · Preregistration: [preregistro/E6-sueno-discontinuidad.md](../../preregistro/E6-sueno-discontinuidad.md) · Results: [results/E6](../../results/E6/README.md)

- `h2_sleepedf.py`: H2a (inflection of the wake→sleep trajectory, hinge) and H2b (rising variance and autocorrelation) on Sleep-EDF cassette.
- `h2_explora.py`: post hoc exploratory; compares t* with the first scored sleep.
- `h2c_ubm.py`: UBM tiny wake/sleep probe and its t*.
- `h1_dream.py`: H1 on DREAM (Tononi Serial Awakenings, Zhang & Wamsley 2019): band-power baseline, UBM tiny, Muse-like subset and posterior hot zone; leave-one-subject-out + 1,000 within-subject permutations.
- `run.sh`: downloads and runs everything on CPU (~1 h, ~13 GB of data outside the repo).
