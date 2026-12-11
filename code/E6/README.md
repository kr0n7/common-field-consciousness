# E6 · Transiciones de conciencia en sueño

Protocolo: [docs/05-experimentos.md](../../docs/05-experimentos.md) · Preregistro: [preregistro/E6-sueno-discontinuidad.md](../../preregistro/E6-sueno-discontinuidad.md) · Resultados: [results/E6](../../results/E6/README.md)

- `h2_sleepedf.py`: H2a (inflexión de la trayectoria vigilia→sueño, bisagra) y H2b (varianza y autocorrelación crecientes) en Sleep-EDF cassette.
- `h2_explora.py`: exploratorio post hoc; compara t* con el primer sueño puntuado.
- `h2c_ubm.py`: sonda UBM tiny vigilia/sueño y su t*.
- `h1_dream.py`: H1 en DREAM (Tononi Serial Awakenings, Zhang & Wamsley 2019): línea base de potencia por bandas, UBM tiny, subconjunto tipo Muse y zona caliente posterior; dejando un sujeto fuera + 1.000 permutaciones dentro de sujeto.
- `run.sh`: descarga y corre todo en CPU (~1 h, ~13 GB de datos fuera del repo).
