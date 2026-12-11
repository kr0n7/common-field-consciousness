# Preregistro E10, enmienda 2: enjambres grandes y pizarra sin competición por confianza

Línea A (campo común, análogo artificial). Enmienda de [E10-ignicion-enjambres.md](E10-ignicion-enjambres.md).

- **Estado:** fijado 2026-12-11, antes de correr.
- **Motivo:** en la extensión 3-4B ([results/E10/scale3b](../results/E10/scale3b/README.md)) el único umbral salió de la regla de la pizarra (entran los k mensajes de mayor confianza y los agentes publican 95-100 %), no de la dinámica colectiva. Para medir ignición colectiva hay que quitar esa competición y subir N.

## Diseño
- Modelo: Qwen2.5-3B-Instruct (el único que respondió a la confianza ajena con controles limpios), bf16, CPU, lectura de logits. Mismos prompts, pistas, 10 niveles (55-100 %), R = 4, k = 2.
- N = 8, 16, 32, 64.
- Condiciones:
  - `limited_random` (nueva, primaria): pizarra de k = 2 entradas elegidas **al azar** entre los N mensajes de la ronda, sin mirar la confianza.
  - `limited` (original): k = 2 de mayor confianza.
  - `unlimited` (control): todos los mensajes; N = 8, 16, 32 (N = 64 no se corre: prompts de 63 mensajes, coste).
- Réplicas: 3 por celda en `limited_random` y `limited`, 2 en `unlimited` (cómputo CPU).

## Hipótesis y análisis (mismo código `analyze.py`)
- **H10a′:** en `limited_random`, umbral nítido (ΔAIC sigmoide − lineal ≥ 10, amplitud ≥ 0,3, x0 dentro de 55-100) en ≥ 2 de los 4 N, y no en `unlimited` al mismo N.
- **H10b′:** en `limited_random`, pendiente de x0 frente a log2 N < 0 (IC bootstrap 95 % por encima de 0 excluido).
- **Firma de ignición (secundaria):** bimodalidad de la adopción final entre réplicas en los niveles cercanos a x0 (coeficiente de bimodalidad de Sarle > 0,555 con todas las réplicas del nivel agrupadas por N).
- Métrica primaria `adopt`; secundaria `mean_pb`.

## Lectura fijada
- H10a′ y H10b′ sí → ignición colectiva que escala con N en agentes artificiales (análogo de "campo" por difusión, sin canal no local).
- `limited_random` plano y `limited` con umbral en 95-100 → el umbral de E10 era un artefacto de la regla de acceso. H10 baja.
