# Preregistro OSF: E5 Introspección por inyección de conceptos

Basado en [plantilla-osf.md](plantilla-osf.md) y en el protocolo de [docs/05-experimentos.md](../docs/05-experimentos.md). Campos prefijados desde el protocolo; lo marcado **POR FIJAR** se decide antes de registrar.

- **Estado:** borrador

## Hipótesis
- H1: detección de concepto inyectado > sham y > perturbación aleatoria de igual norma, en modelo ≥27B.
- H2: la capacidad aparece tras DPO, no tras SFT (OLMo-3.1-32B por etapas).

## Diseño
- Modelo: Gemma3-27B-IT (por defecto). Fijar pesos, capa y fuerza de inyección.
- Controles: sham, ruido igual norma, gaslight a nivel de input, preguntas sí/no ajenas (sesgo a sí), probe lineal, logit lens por capa, juez ciego.

## Análisis
- Métricas separadas: detección, identificación del concepto, localización.
- Primario: detección corregida por sesgo a sí. **POR FIJAR:** N de ensayos por condición.
- Interpretación limitada a acceso funcional a estados internos.
