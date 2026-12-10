# Preregistro OSF: E10 Ignición colectiva en enjambres de agentes (H10)

Basado en [plantilla-osf.md](plantilla-osf.md) y en el protocolo de [docs/05-experimentos.md](../docs/05-experimentos.md). Campos prefijados desde el protocolo; lo marcado **POR FIJAR** se decide antes de registrar.

- **Estado:** borrador

## Hipótesis
- H1: con pizarra de capacidad limitada, la adopción de una señal frente a su fuerza sigue una sigmoide con umbral nítido (ΔAIC sigmoide vs lineal).
- H2: el umbral baja al aumentar N.
- H3: sin pizarra o con pizarra ilimitada no aparece umbral.

## Diseño
- N = 4, 8, 16 agentes LLM; pizarra de k entradas por ronda; señal inyectada en un agente con 10 niveles de fuerza; R rondas.
- Controles: solo vecinos; pizarra sin límite.
- Modelos de familias distintas. **POR FIJAR:** k, R, modelos, repeticiones por celda.

## Análisis
- Ajuste sigmoide vs lineal por condición (ΔAIC ≥ 10 como criterio). Pendiente del umbral vs N.
