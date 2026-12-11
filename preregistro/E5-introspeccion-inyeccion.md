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
