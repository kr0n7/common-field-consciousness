# Preregistro OSF: E6 Transiciones de conciencia en sueño

Basado en [plantilla-osf.md](plantilla-osf.md) y en el protocolo de [docs/05-experimentos.md](../docs/05-experimentos.md). Campos prefijados desde el protocolo; lo marcado **POR FIJAR** se decide antes de registrar.

- **Estado:** borrador

## Hipótesis
- H1: informes de 'no había nada' vs 'estaba soñando' se separan en el espacio de embeddings antes del despertar.
- H2: ralentización crítica (varianza y autocorrelación) antes de la bifurcación del inicio del sueño.

## Diseño
- Sonda lineal sobre UBM con datos públicos (NeuralBench sleep_stage, sleep_onset).
- Noches propias solo si el hardware de E3.0 lo permite; tratar como piloto.
- Despertares con pregunta de experiencia; clasificación en 4 estados mentales, ciega al estadio.

## Análisis
- Umbrales preregistrados. **POR FIJAR:** N de noches y despertares, umbral de bifurcación.
