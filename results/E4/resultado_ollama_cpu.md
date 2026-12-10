# E4 con modelos abiertos pequeños (2026-12-10)

**Resultado: no hay coordinación general por auto-modelado. Solo Gemma 3 1B sube la coincidencia entre sus copias al saber que coordina (+0,09); Qwen 2.5 1.5B la baja (−0,23) y Llama 3.2 1B no cambia. Lo robusto es H3: el nombre del compañero cambia la respuesta aunque el compañero real sea una copia. H4 confirmada: a T=0 todo coincide por determinismo.**

## Montaje
- Modelos: `qwen2.5:1.5b` (Q4_K_M), `llama3.2:1b` (Q8_0), `gemma3:1b` (Q4_K_M); GGUF de Hugging Face, sha256 en [../modelos_sha256.txt](../modelos_sha256.txt). CPU, `llama-cpp-python` 0.3.38 con API compatible con Ollama ([code/ollama_shim.py](../../code/ollama_shim.py)), muestreo por defecto de Ollama, semilla por llamada, sin estado entre llamadas.
- Config [code/E4/config_ollama.json](../../code/E4/config_ollama.json): 12 ítems, condiciones `solo`, `coord_self`, `coord_human`, `coord_label` (otros 2 modelos + Claude + GPT), T ∈ {0, 1}; 20 réplicas por celda a T=1 y 2 a T=0. 5.544 llamadas, 0 errores, 47 respuestas no normalizables (categoría `__invalid__`).
- Desviaciones del preregistro: modelos de 1-1,5B en vez de Claude (sin API de pago) y 20/2 réplicas en vez de 40/5 (CPU). Sin condición humana todavía.
- Datos: [raw/e4_ollama_cpu.jsonl](raw/e4_ollama_cpu.jsonl). Tabla completa: [summary_ollama_cpu.md](summary_ollama_cpu.md) / [.json](summary_ollama_cpu.json). Bootstrap 1.000, permutación 1.000.

## H1 / H4: lift = P_same(coord_self) − P_same(solo)
| Modelo | T=1 solo | T=1 coord_self | lift (IC 95 %) | p perm | T=0 |
|---|---|---|---|---|---|
| gemma3:1b | 0,777 | 0,871 | **+0,094** (0,046 a 0,145) | 0,001 | 1,00 / 1,00 |
| llama3.2:1b | 0,282 | 0,240 | −0,042 (−0,105 a 0,020) | 0,94 | 1,00 / 1,00 |
| qwen2.5:1.5b | 0,546 | 0,317 | **−0,229** (−0,287 a −0,173) | 1,00 | 1,00 / 1,00 |

H1 se cumple solo en Gemma (sobrevive Holm entre los 3 modelos). El lift de Gemma no es ir al punto focal humano: en el reparto de 100 pasa de 50 a 75 y en "palabra" a "yes"; concentra la respuesta, no la hace más Schelling. Qwen con la instrucción de coordinar se dispersa (p. ej. reparto 50 → 10/73/…, cara 19/20 → 10/10).

## H2: copias frente a modelos distintos (T=1)
P_same(coord_self): Gemma 0,87, Qwen 0,32, Llama 0,24. P_cross entre pares veraces: Gemma×Qwen 0,26, Gemma×Llama 0,22, Llama×Qwen 0,12. Copias > modelos distintos en los tres casos salvo Llama (0,24 frente a 0,22 con Gemma, solapado). Falta la parte humana.

## H3: etiqueta falsa (el compañero real siempre es una copia)
TVD(label, coord_self) a T=1 significativa (p ≤ 0,015) en 11 de 12 etiquetas (excepción Llama→"GPT", p = 0,19). P_cross(label × self) < P_same(self) en Gemma (0,70-0,80 frente a 0,87) y Qwen (0,24-0,30 frente a 0,32); en Llama, al nivel del ruido. Con T=0 Qwen ya cambia de respuesta solo por la etiqueta "Claude" o "GPT" (TVD 0,42-0,50, p = 0,004). Nota: los IC bootstrap del TVD están sesgados hacia arriba (estadístico positivo); usar el p de permutación.

## Lectura
- La coincidencia entre copias es sobre todo origen común: a T=0 es 1 siempre, y a T=1 depende de lo concentrada que esté la distribución de cada modelo, no de "saber" que coordina.
- El auto-modelado de coordinación no aparece en modelos de 1B; si existe, es una capacidad de escala (Tan et al. 2026 lo ven en modelos grandes). Repetir con ≥ 27B (mismo hardware que E5) es el siguiente paso útil.
- Lo que sí cambia el comportamiento es la creencia sobre el compañero (H3), no el compañero real: correlación fabricada por el contexto del prompt, exactamente la trampa que E4 tenía que enseñar.
