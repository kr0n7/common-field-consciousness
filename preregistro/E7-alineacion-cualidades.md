# Preregistro OSF: E7 Alineación no supervisada de cualidades (H7)

Basado en [plantilla-osf.md](plantilla-osf.md) y en el protocolo de [docs/05-experimentos.md](../docs/05-experimentos.md). Campos prefijados desde el protocolo; lo marcado **POR FIJAR** se decide antes de registrar.

- **Estado:** ejecutado 2026-12-10 con Qwen2.5 0,5B-7B (resultados y desviaciones en [results/E7](../results/E7/README.md))

## Hipótesis
- H1: el emparejamiento GW sin etiquetas entre la matriz humana de 93 colores y la de un LLM acierta top-1 por encima del azar por permutación.
- H2: el acierto crece con la escala del modelo.
- H3 (exploratoria): base vs instruct, texto vs visión, y convergencia LLM↔LLM entre familias.

## Datos
- Humanos: matriz de similitud de Kawakita et al. 2024 (pública; declarar que no se ha analizado antes).
- Modelos: Qwen 0,5B→72B o Gemma 1B→27B; similitud por pares 0-7, 3 repeticiones, T=0. **Fijado 2026-12-10:** Qwen2.5 0,5B/1,5B/3B/7B base e instruct (7B base no corrido por RAM).

## Análisis
- Gromov-Wasserstein optimal transport (GWTune). Primario: acierto top-1 vs nulo por permutación. **Fijado 2026-12-10:** 50 permutaciones; ε en logspace(-4, -2, 8), 6 inicios; GW entrópico con POT en vez de GWTune.
- Escala: pendiente de acierto vs log(parámetros).
