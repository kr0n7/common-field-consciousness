# Preregistro OSF: E7 Alineación no supervisada de cualidades (H7)

Basado en [plantilla-osf.md](plantilla-osf.md) y en el protocolo de [docs/05-experimentos.md](../docs/05-experimentos.md). Campos prefijados desde el protocolo; lo marcado **POR FIJAR** se decide antes de registrar.

- **Estado:** borrador

## Hipótesis
- H1: el emparejamiento GW sin etiquetas entre la matriz humana de 93 colores y la de un LLM acierta top-1 por encima del azar por permutación.
- H2: el acierto crece con la escala del modelo.
- H3 (exploratoria): base vs instruct, texto vs visión, y convergencia LLM↔LLM entre familias.

## Datos
- Humanos: matriz de similitud de Kawakita et al. 2024 (pública; declarar que no se ha analizado antes).
- Modelos: Qwen 0,5B→72B o Gemma 1B→27B; similitud por pares 0-7, 3 repeticiones, T=0. **POR FIJAR:** familia y versiones exactas.

## Análisis
- Gromov-Wasserstein optimal transport (GWTune). Primario: acierto top-1 vs nulo por permutación. **POR FIJAR:** nº de permutaciones e hiperparámetros de ε.
- Escala: pendiente de acierto vs log(parámetros).
