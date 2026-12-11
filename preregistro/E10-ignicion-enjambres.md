# Preregistro OSF: E10 Ignición colectiva en enjambres de agentes (H10)

Basado en [plantilla-osf.md](plantilla-osf.md) y en el protocolo de [docs/05-experimentos.md](../docs/05-experimentos.md). Campos prefijados desde el protocolo; lo marcado **POR FIJAR** se decide antes de registrar.

- **Estado:** ejecutado 2026-12-10 (resultados en [results/E10](../results/E10/README.md)). Extensión de escala 2026-12-11 con Qwen2.5-3B, Llama-3.2-3B y Gemma-3-4B, mismo diseño y análisis, 5 réplicas ([results/E10/scale3b](../results/E10/scale3b/README.md)).

## Hipótesis
- H1: con pizarra de capacidad limitada, la adopción de una señal frente a su fuerza sigue una sigmoide con umbral nítido (ΔAIC sigmoide vs lineal).
- H2: el umbral baja al aumentar N.
- H3: sin pizarra o con pizarra ilimitada no aparece umbral.

## Diseño
- N = 4, 8, 16 agentes LLM; pizarra de k entradas por ronda; señal inyectada en un agente con 10 niveles de fuerza; R rondas.
- Controles: solo vecinos; pizarra sin límite.
- Modelos de familias distintas. **Fijado (2026-12-10, antes de datos):** k = 2, R = 4 (+ ronda inicial), niveles de confianza de la señal 55-100 % en pasos de 5, modelos Qwen2.5-0.5B-Instruct y SmolLM2-360M-Instruct (CPU, lectura de logits), 5-10 réplicas por celda según tiempo de cómputo. Implementación: [code/E10](../code/E10/README.md).

## Análisis
- Ajuste sigmoide 4p vs lineal por modelo × condición × N (AIC gaussiano). Umbral nítido = ΔAIC ≥ 10 y amplitud ≥ 0,3. H2: pendiente de x0 frente a log2 N < 0 en pizarra limitada. Métrica primaria: proporción que adopta B; secundaria: P(B) media. IC de x0 por bootstrap (200).
