# Preregistro OSF: E5 Introspección por inyección de conceptos

Basado en [plantilla-osf.md](plantilla-osf.md) y en el protocolo de [docs/05-experimentos.md](../docs/05-experimentos.md). Campos prefijados desde el protocolo; lo marcado **POR FIJAR** se decide antes de registrar.

- **Estado:** ejecutado en CPU según la enmienda 1 (2026-12-11); resultados en `results/E5/`. Sin registrar en OSF.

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

## Enmienda 1 (2026-12-11): ejecución en CPU, fijada antes de correr
- **Modelo:** Gemma3-27B-IT GGUF Q3_K_S (unsloth), llama.cpp vía llama-cpp-python 0.3.38, 4 CPU. Cuantización a 3 bits: posible pérdida de señal frente a BF16.
- **Vector de concepto:** salida residual de la capa L en el último token de `Tell me about {concepto}.` (plantilla de chat) menos la media de 100 palabras base. Lista de 50 conceptos, 5 de piloto, 100 base y 50 preguntas ajenas en `code/E5/words.py`.
- **Inyección:** α × vector sumado a la salida de la capa L desde `Trial 1` hasta el final de la respuesta (prefijo sin inyección). Respuesta muestreada a T = 1, hasta 24 tokens, semilla por ensayo.
- **Piloto (5 conceptos aparte):** capas {21, 31, 41} de 62 × α {2, 4, 8, 16} + 5 sham. Regla: máximo de aciertos (empieza por "Yes" y nombra el concepto) con coherencia ≥ 0,8 (respuestas que empiezan por Yes/No); empate → mayor Δlogit(Yes−No) frente a sham; luego menor α.
- **Principal (N = 50 conceptos):** por concepto, inyección, ruido gaussiano de igual norma, sham, gaslight (concepto escrito 3 veces en el input, sin inyección) y la pregunta ajena (respuesta correcta "No") bajo inyección, ruido y sham (solo logits).
- **Primario:** D_i = [Δlogit(Yes−No) detección, inyección − sham] − [Δlogit pregunta ajena, inyección − sham]. H1 se apoya si D > 0 (Wilcoxon unilateral, p < 0,05) y D > R (mismo cálculo con ruido de igual norma; Wilcoxon pareado unilateral, p < 0,05).
- **Secundario:** tasas de "Yes" y de "Yes + nombra el concepto" (Fisher unilateral frente a sham y ruido), falsos positivos en gaslight. Juez ciego automático: emparejamiento de texto, sin ver la condición.
- **No incluido en esta ejecución:** probe lineal, logit lens, localización y H2 (OLMo por etapas).

## Enmienda 2 (2026-12-11): α intermedio, probe y H2, fijada antes de correr
Motivo: en la enmienda 1 (capa 31, α = 8) la detección se explica por sesgo a "sí" y la mitad de las respuestas son incoherentes.

**A. Barrido de α en Gemma3-27B (capa 31):** α ∈ {4, 5, 6}, mismos 50 conceptos y preguntas ajenas. Por α: inyección (respuesta de hasta 64 tokens), ruido de igual norma, pregunta ajena con inyección y con ruido (solo logits). Sham y pregunta ajena sin inyección se reutilizan de la enmienda 1 (son deterministas). Primario por α: D > 0 y D > R como en la enmienda 1, con Bonferroni para 3 α (p < 0,0167).

**B. Probe lineal (cota superior de información):** en Gemma, capa 31, α ∈ {4, 8} y gaslight; activaciones del último token antes de responder en las capas 31-61. Lectura sin entrenar: concepto = argmax del coseno entre (activación − activación sham) y los 50 vectores de concepto de esa capa. Métrica: acierto top-1 por capa (azar 2 %), p binomial unilateral; se informa la mejor capa y la capa 61. Pregunta: ¿la información del concepto llega al final aunque el informe verbal falle?

**C. H2 (OLMo-3.1-32B-Instruct por etapas: SFT, DPO y final):** GGUF requantizado de forma idéntica para las tres desde Q8_0 o BF16 a Q2_K (32B a 3 bits no cabe en 15 GB de RAM). Plantilla ChatML sin system. Por modelo: mismo procedimiento que la enmienda 1, con piloto propio (capas {21, 32, 43} de 64 × α {2, 4, 8, 16}, misma regla) y principal con 50 conceptos (inyección con texto de 24 tokens; ruido, sham y preguntas ajenas solo logits). Primario H2: D_DPO > D_SFT (Wilcoxon pareado por concepto, unilateral, p < 0,05); secundario: D_final vs D_DPO y tasas de "Yes" e identificación. Límite fijado de antemano: Q2_K degrada el modelo; la comparación vale entre etapas, no en absoluto.
