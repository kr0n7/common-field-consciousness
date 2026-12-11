# E10 · Extensión de escala: modelos de 3-4 B

Corrida 2026-12-10/11, CPU (4 núcleos), bfloat16. Mismo código, prompts, k = 2, R = 4, N = 4/8/16 y 10 niveles que la corrida base ([../README.md](../README.md)); 5 réplicas por celda (el preregistro admite 5-10). 1.350 ensayos (450 por modelo).

Modelos: Qwen2.5-3B-Instruct, Llama-3.2-3B-Instruct (espejo `unsloth/`, pesos idénticos sin registro), Gemma-3-4B-IT (espejo `unsloth/`).

## Resultado (criterio preregistrado: ΔAIC ≥ 10 y amplitud ≥ 0,3)

| Modelo | `limited` (adopt) | Controles (adopt) | H10a | H10b |
|---|---|---|---|---|
| Qwen2.5-3B | N = 8 (ΔAIC 40, x0 = 95,4 [94,2-99,8]) y N = 16 (ΔAIC 24, x0 = 100,4) | 0/6 | **cumple** | no: x0 sube con N (+5,0 por log2 N) |
| Llama-3.2-3B | 0/3 | 0/6 | no | no evaluable |
| Gemma-3-4B | N = 8 y 16 (x0 ≈ 100,1-100,4) | 1/6 (`unlimited` N = 16, x0 = 101,2) | no (falla control) | no |

Secundaria (`mean_pb`) coincide: Qwen `limited` N = 8/16 con umbral y controles limpios; Llama solo `limited` N = 16 (ΔAIC 23, amplitud 0,31, x0 = 90,5); Gemma marca también `unlimited` (N = 4 y 16).

**Con la regla de x0 interior** (x0 dentro del rango de niveles 55-100, la misma que se aplicó en la corrida base), solo queda **Qwen2.5-3B `limited` N = 8** en la primaria. Los umbrales de Gemma y Qwen N = 16 son un escalón en el nivel 100: la señal solo entra cuando empata con la confianza máxima.

## Lectura
- A 3 B los agentes sí responden a la confianza ajena (Qwen: adopción 0,00-0,03 a 55 % y 0,93/0,83/0,25 a 100 % en `limited` N = 4/8/16). La escala quita el nulo por insensibilidad de la corrida base.
- El umbral que aparece lo fija la regla de la pizarra, no la dinámica colectiva: los agentes publican A con 95-100 % de confianza, así que la señal solo accede a la pizarra cuando iguala ese valor; cuando entra, se difunde a todos (ignición por competición de acceso). Por eso x0 está en 95-100 y **sube** con N (más competidores al 100 % que desplazan la señal en los empates). H10b (el umbral baja con N) queda contradicha en esta implementación.
- Controles: `unlimited` con N ≥ 8 apenas adopta (la mayoría A ahoga la señal); `neighbors` es plano y depende del modelo (Qwen adopta B ~0,8 en todos los niveles, independiente de la señal; Llama ~0,4; Gemma ~0,1). Llama responde de forma graduada (lineal), sin umbral.
- Balance: 1 de 3 familias cumple H10a literal, 1 celda robusta. Evidencia débil y con mecanismo trivial. H10 → 40-50 % (sin cambio).

## Desviaciones declaradas
- 5 réplicas por celda (cómputo: ~2 h por modelo en CPU).
- Espejos `unsloth/` para Llama y Gemma (los repos oficiales piden registro).
- Gemma-3-4B se carga como `Gemma3ForConditionalGeneration` y se usa solo con texto.
- La regla de x0 interior no estaba en el preregistro; se aplicó igual que en la corrida base y se reportan ambos resultados.
- `swarm.py` ahora deduplica prompts y los ordena por longitud dentro de cada lote (menos relleno). No cambia el diseño.
- Gemma se reanudó a mitad de corrida tras un reinicio del contenedor; las semillas son deterministas por ensayo.

## Ficheros
`raw_*.csv`, `fits_{adopt,mean_pb}.csv`, `curves_*.png/csv`, `h10b_*.json`. Ejecutar: `bash code/E10/run_scale3b.sh 5`.
