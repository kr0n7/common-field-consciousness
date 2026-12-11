# Resultados E10 · Ignición colectiva en enjambres (H10)

Corrida 2026-12-10, CPU (4 núcleos), bfloat16, 10 réplicas por celda, k = 2, R = 4, N = 4/8/16, 10 niveles de señal. 1.800 ensayos (900 por modelo).

## Resultado
- **Primaria (`adopt`): 0 de 18 celdas cumplen el criterio de umbral nítido** (ΔAIC ≥ 10 y amplitud ≥ 0,3). La adopción de B es casi plana frente a la fuerza de la señal: Qwen2.5-0.5B 0,34-0,80; SmolLM2-360M 0,20-0,63. H10a no apoyada; H10b no evaluable (no hay umbrales que comparar entre N).
- **Secundaria (`mean_pb`):** 1 de 18 celdas marcada (Qwen, `limited`, N = 4: ΔAIC 11,7, amplitud 0,68), pero x0 = 49,5 cae fuera del rango de niveles (55-100): es un artefacto de borde, no un umbral interior. SmolLM2 en `limited` muestra respuesta sigmoide con ΔAIC alto (8,8 / 49,7 / 208 para N = 4/8/16) pero amplitud ≈ 0,12, por debajo del criterio; en controles no aparece. Es la única huella del cuello de botella de la pizarra, y es pequeña.

## Lectura
Con modelos de 0,36-0,5 B los agentes apenas condicionan su elección a la confianza ajena: el enjambre no tiene la sensibilidad necesaria para que un cuello de botella genere ignición. Resultado nulo a esta escala, no refutación de H10. Siguiente paso: repetir con modelos ≥ 3 B (misma configuración) cuando haya cómputo.

## Extensión de escala (3-4 B)
Ver [scale3b/](scale3b/README.md): Qwen2.5-3B cumple H10a (umbral en pizarra limitada, controles limpios), Llama-3.2-3B no, Gemma-3-4B falla un control. El umbral está en 95-100 y sube con N: lo fija la competición por acceso a la pizarra. H10b no apoyada.

## Desviaciones declaradas
- bfloat16 en vez de float32 (4× más rápido en CPU con AMX). Comprobado en 72 ensayos iguales: r = 0,92 en P(B) media, diferencia absoluta media 0,019 (adopt 0,044).

## Ficheros
`raw_*.csv` (ensayos), `fits_{adopt,mean_pb}.csv` (ajustes), `curves_*.png/csv`, `h10b_*.json` (vacío: sin umbrales).
