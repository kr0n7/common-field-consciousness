---
tipo: protocolos
proyecto: Consciencia - Campo común
creado: 2026-12-08
---
# Experimentos domésticos

Reglas comunes: [02 Marco de trabajo](02-marco-de-trabajo.md) §5. Todos se preregistran en OSF antes del primer dato real. Los pilotos se marcan como piloto y no cuentan.

## E1. RNG + intención (mini-GCP casero)
- **Hipótesis:** la intención dirigida desplaza la media de un generador aleatorio físico.
- **Material:** TRNG por hardware (p. ej. un generador USB de ruido) o, como control, el RNG del sistema operativo. Script Python que registra bits con sello temporal.
- **Diseño:** bloques de 1 min; orden "intención alta / intención baja / sin intención" asignado por máquina y revelado solo al empezar cada bloque. Ejecuciones de control sin nadie presente, mismo horario.
- **Análisis:** z acumulado por condición; diferencia alta-baja; Bayes factor con prior estrecho centrado en 0.
- **Potencia (honesta):** para detectar 50,05 % vs 50 % hacen falta ~6,2 millones de bits por condición (α=0,05 unilateral, potencia 0,8). Es asumible en bits, no en horas de atención: definir N en bits, no en sesiones.
- **Trampa a evitar:** elegir ventanas o eventos a posteriori (justo lo que Bancel identifica en el GCP). Los positivos de 2025-2026 (Radin Nochevieja, HeartMath/Dispenza) son post hoc con muchas métricas: el contraejemplo exacto.
- **Fijar en el preregistro:** una sola prueba (z acumulado), un criterio de parada, y declarar el efecto mínimo detectable (~0,0006 en proporción con 6,2 M bits). Publicar datos crudos y hash del preregistro.
- **Expectativa realista:** nulo. Su valor es aprender a montar un pipeline limpio.
- **Enmienda 1 (2026-12-11):** en vez de RNG propio, análisis confirmatorio sobre datos públicos del GCP 1 (2016-2025): 22 eventos programados fijados antes de mirar datos (10 años nuevos, 2 finales del Mundial, 5 inauguraciones olímpicas, 3 ceremonias de Estado/Iglesia, 2 eclipses totales), estadístico formal GCP (Stouffer Z² por segundo), prueba primaria contra 20 ventanas de control por evento (±7k días), BF con prior de replicación δ ~ N(0,33; 0,10). Potencia ≈ 0,46. Preregistro: `preregistro/E1-enmienda1-gcp.md`. GCP 2 solo si publica datos crudos.
- **Resultado enmienda 1 (2026-12-11, `results/E1/`, 0 €):** 14/22 eventos válidos (faltan ficheros del 31-dic de 6 años; en 2024 la red tenía < 10 huevos). Z combinado 0,62, p empírico 0,16, BF10 1,47 (prior GCP), potencia real 0,38 → **no concluyente**: ni replica ni refuta un efecto del tamaño GCP. Con ≥ 20 huevos (exploratorio): 7 eventos, Z −0,03. GCP 2 no evaluable (solo publica coherencia derivada por minuto, no datos crudos). La red GCP 1 se encoge (≈ 9-12 huevos en 2024-2025): poco recorrido futuro con estos datos.

## E2. Ganzfeld casero
- **Hipótesis:** el receptor identifica el objetivo por encima del 25 % (4 opciones).
- **Material:** pelotas de ping-pong cortadas, luz roja, ruido rosa en cascos; pool de 4 imágenes por sesión elegido por script; emisor en otra habitación sin línea acústica (comprobar con un móvil grabando).
- **Ciego:** el script elige objetivo; el emisor lo ve solo en su sala; el receptor (o un juez independiente) ordena las 4 imágenes sin contacto con el emisor ni el experimentador que conoce el objetivo.
- **Potencia:** 32 % vs 25 % → ~250 sesiones. 28 % vs 25 % → ~1.320. Con menos sesiones, no concluyente por diseño.
- **Expectativa:** probablemente nulo; si sale positivo, primera sospecha = fuga sensorial o aleatorización defectuosa.
- **Decisión:** no empezar antes de que publique el Ganzfeld multisitio de 6 labs (datos cerrados dic 2026). Si da nulo con N grande, E2 casero pierde casi todo su valor; si da positivo, copiar su protocolo exacto.

## E3.0 Validación previa con UBM y datos públicos (0 €, CPU)
- **Objetivo:** cerrar dos incógnitas de E3 antes de comprar hardware, usando el Universal Brain Model (UBM, Meta, dic 2026) y datos abiertos.
- **Paso A (pipeline en díadas):** reproducir `fnirs_decoding.ipynb` (InterGenSynchrony, 31 díadas, OpenNeuro ds008192). Añadir: similitud entre embeddings de los dos miembros de cada díada, ventana a ventana, contra pares falsos (miembros de díadas distintas, mismo tramo de tarea). Es el ensayo general del análisis de E3.
- **Paso B (puerta de hardware):** con `eeg_meg_decoding.ipynb` (MNE sample, 60 canales EEG), repetir la decodificación quedándose solo con los 4 electrodos más cercanos a un montaje Muse (AF7, AF8, TP9, TP10). Criterio fijado ahora: si la exactitud con 4 canales cae por debajo del punto medio entre azar y la de 60 canales, descartar Muse y pasar a OpenBCI (8-16 canales).
- **Paso A2 (díadas EEG de 4 canales):** Enophones (16 parejas, 4 electrodos secos A1/A2/C3/C4, 250 Hz, reposo/puzle/dominó, presencial y online, CC0): https://doi.org/10.6084/m9.figshare.c.7062272. Alternativa con montaje completo para reducir a 4: EMBRACE (36 díadas, CC BY): https://zenodo.org/records/17471748.
- **Criterio B revisado (2026-12-10):** comparar un subconjunto real equivalente a Muse (no anular canales al azar) contra el montaje completo, mismo dataset y tarea; exactitud balanceada con IC bootstrap 95 %; descartar Muse solo si el IC entero queda bajo el punto medio. Siempre con línea base simple (EEGNet o coherencia + regresión logística): NeuralBench muestra que los foundation models aportan poco sobre modelos de tarea. Si se usa otro FM, de canales flexibles (UBM, REVE), no LaBraM/CBraMod (caen casi a azar con pocos canales).
- **Criterio C (sincronía):** en Enophones, la AEC de parejas reales debe superar a pseudo-díadas. Si no, el pipeline no está listo para E3.
- **Nota:** OpenBCI solo compensa con ≥8 canales por persona (2 placas Cyton >2.500 $). Con 4 canales tiene el mismo problema que Muse.
- **Salida:** decisión de hardware y script de análisis listo para E3.
- **Estado (2026-12-10, datos reales):** resultados en `results/E3.0/` del repo.
  - **B:** línea base full 0,63, muse4 0,47 (IC 0,41-0,53), openbci8 0,66; punto medio 0,44. UBM tiny: full 0,35, muse4 0,35, openbci8 0,39. muse4 VALE y openbci8 VALE → **2× Muse S Athena**. UBM tiny muy por debajo de la línea base: en E3 usar línea base como método principal.
  - **C preregistrado: NO EVALUABLE** (el umbral fijo de 150 µV rechaza el 100 % de épocas; electrodos secos, mediana ≈ 900 µV pico a pico).
  - **C exploratorio** (umbral robusto mediana + 3·MAD): reales ≫ pseudo (interacción z 0,40; reposo 0,71; online 0,49), pero es **artefacto técnico compartido**: canales de oreja de personas distintas correlacionan hasta |r| 0,82, efecto mayor en reposo y online. Pipeline no listo para E3.
  - **Enmienda 1 (post hoc, fijada antes de correr; `results/E3.0/enmienda1/`):** AEC parcial (envolventes alfa de C3/C4 sin la envolvente de orejas de ambos miembros), exclusión con |r orejas| > 0,3 y contraste interacción − reposo. **Criterio C enmendado: NO CUMPLE.** Interacción real z -0,003 frente a pseudo 0,001 (p 0,92). La correlación de orejas es de 0,39 en reales frente a 0,04 en pseudo. Queda un resto pequeño en reposo (z 0,035) y no es específico de la interacción (p 0,99). El control positivo con acoplamiento inyectado solo en C3/C4 lo conserva: el control es válido.
  - **Requisitos para E3:** AEC parcial como análisis primario, con un canal de referencia por persona; dispositivos sin receptor, host ni alimentación compartidos; sesión con maniquí o solución salina para medir el suelo del artefacto. Paso A (fNIRS) sin correr.

## E3. Sincronía cerebral entre dos personas (campo común "débil")
- **Hipótesis:** la sincronía EEG entre dos personas supera la de pares falsos solo cuando interactúan, no cuando están separadas.
- **Material:** 2 diademas EEG de consumo. Por defecto 2× Muse S Athena (449,99 € c/u, tienda UE) con OpenMuse (https://github.com/DominiqueMakowski/OpenMuse; 4 EEG a 256 Hz, LSL multi-dispositivo; sincronía temporal no validada). Referencia: Lipping et al. 2026, 5 parejas con Muse-S, Tetris a dos vs reposo, coherencia entre sujetos sola 79 % en test (N muy pequeño): https://arxiv.org/abs/2609.03404.
- **Prueba previa obligatoria:** evento común registrado por ambas diademas (p. ej. golpe/destello) para medir el desfase entre relojes.
- **Condiciones:** (a) interacción cara a cara, (b) mismo vídeo en salas separadas, (c) salas separadas sin estímulo común, (d) separación + "intención de conectar".
- **Control clave:** pares falsos (mezclar segmentos de distintas sesiones) y surrogados con fase aleatoria. Si (b) ≈ (a), la sincronía viene del estímulo compartido, no de un campo.
- **Lectura obligatoria:** Burgess 2013 sobre sincronía espuria (https://pmc.ncbi.nlm.nih.gov/articles/PMC3870947) y el trabajo sobre decisiones metodológicas arbitrarias (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12290587/).
- **Interés real:** (d) vs (c) es la única comparación que testea la versión fuerte.
- **Capa UBM (añadida 2026-12-10):**
  - Preproceso según UBM: remuestreo a 200 Hz, filtro 0,1-75 Hz, notch 50 Hz, ventanas de 8 s, posiciones MNI de los electrodos.
  - **Control de estímulo compartido (regla 6):** en (b) el UBM puede predecir rasgos del vídeo desde el EEG de cada persona. Sincronía residual = acoplamiento entre personas tras quitar lo predicho por el estímulo. Si el residuo de (b) ≈ 0 y el de (a) > 0, el acoplamiento en (a) viene de la interacción, no del contenido.
  - **Métrica primaria (decidida 2026-12-10):** correlación de envolvente de amplitud (AEC) en una sola banda fijada. Las métricas de fase (PLV) dan falsa sincronía si los dos cerebros tienen picos de frecuencia distintos (Avendano-Diaz, Hari, Parkkonen et al., PLOS ONE 2026). Embeddings UBM = exploratoria. Épocas ≥3 s (las de 1 s inflan sincronía; Zimmermann et al. 2024).
  - **Nulos:** pseudo-parejas + desplazamiento temporal + condición (c). En (c)/(d) sin estímulo, reloj ni señal compartida. Ojo: alfa por estado similar (ojos cerrados, relajación) basta para correlación espuria: igualar instrucciones en (c) y (d).
  - **Contexto:** más sincronía no implica mejor cooperación (fNIRS, 33 parejas, Tetris: más sincronía prefrontal ↔ peor juego complejo; Tan, Leuk y Teo, NeuroImage 2026). Solo el 25 % de estudios de hiperescaneo fMRI cumplen criterios de interacción real (Berni et al., SCAN 2026).
  - **Confusor nuevo:** los embeddings capturan también artefactos (parpadeo, mandíbula, movimiento). En (a) hablar o reír a la vez genera "sincronía" falsa. Covariables obligatorias: acelerómetro y PPG de la diadema; excluir ventanas con habla en el análisis primario.
  - **Potencia:** ventanas de 8 s dan ~450 muestras por hora y persona. Calcular N de sesiones con el tamaño de efecto de E3.0-A, no a ojo.

## E4. IA multi-instancia: origen común vs campo común (coste 0 €)
- **Idea:** varias instancias de un mismo modelo, sin comunicación, coinciden mucho más que el azar (puntos de Schelling). Eso parece "telepatía" y se explica entero por pesos compartidos.
- **Diseño:** N instancias reciben la misma tarea ("elige un número del 1 al 100", "elige una palabra que otra instancia también elegirá"); comparar con instancias de modelos distintos y con humanos.
- **Ya publicado (no repetir):** Tan et al., "More than Independent" (arXiv 2611.39412, dic 2026): copias idénticas coluden 17 % (2 copias) → 56 % (128); mezclas de modelos coluden menos que la media ponderada. Sin humanos ni código.
- **Aporte propio de E4:** (1) condición humana con el corpus clásico de Schelling (números, lugares, puntos focales); (2) temperatura T=0 vs T=1 para separar auto-modelado de determinismo; (3) etiqueta falsa ("coordinas con GPT" siendo Claude): Anthropic (nov 2026) vio que el sesgo pro-familia sigue a la etiqueta, no al modelo real; (4) métrica: tasa de coincidencia por par vs base de distribución marginal (coincidencia esperada si cada instancia sortea de su propia distribución).
- **Estado (2026-12-10):** código en `code/E4/` del repo (12 ítems, condiciones solo / coord_self / coord_label / coord_human, T=0 y T=1, backends Anthropic, OpenAI-compatible y Ollama) y condición humana diseñada (`code/E4/human/protocolo.md`, N=120). Preregistro completado. **Datos (2026-12-10, `results/E4/resultado_ollama_cpu.md`):** Qwen 2.5 1.5B, Llama 3.2 1B y Gemma 3 1B en CPU (GGUF de Hugging Face, llama.cpp), 20 réplicas por celda a T=1 y 2 a T=0, 5.544 llamadas. H1 solo en Gemma (lift +0,09, IC 0,05-0,15); Llama ≈0; Qwen −0,23 (la instrucción de coordinar lo dispersa). El lift de Gemma concentra la respuesta pero no la lleva al punto focal humano (reparto 50→75). H2: copias > pares de modelos distintos salvo Llama. H3: la etiqueta del compañero cambia la distribución en 11/12 casos aunque el compañero real sea una copia. H4: a T=0 coincidencia 1 en todo. Siguiente: ≥27B y condición humana.
- **Valor:** enseña con datos el confusor principal de cualquier estudio de campo común: cuando dos mentes comparten origen (genética, cultura, entrenamiento), la correlación sin canal no es evidencia de campo. También sirve para la hipótesis Nora/Severance (H5): muchas instancias sin memoria comparten "carácter" sin compartir experiencia.

## E5. Introspección en un modelo de pesos abiertos
- **Idea:** replicar a pequeña escala la "inyección de conceptos" de Anthropic (https://anthropic.com/research/introspection): sacar el vector de un concepto, inyectarlo en las activaciones y preguntar al modelo si nota algo.
- **Material:** modelo ≥27B: Gemma3-27B-IT (recomendado: transcoders Gemma Scope 2 y código de Anthropic), Qwen2.5-32B o Llama-3.1-70B. En ≤7B el efecto es nulo en todas las réplicas (Ferrara 2026, AUROC ≈0,50; réplica Qwen 0,5-7B, 0 %). Comparar base vs instruct/DPO con OLMo-3.1-32B (publica checkpoints por etapa): la capacidad aparece con DPO, no con SFT (Macar, Lindsey et al. 2026). GPU alquilada ≥48 GB o 4-bit. Extensión (2026-12-11): Gemma-4-31B denso (Apache 2.0, abr 2026) como segundo punto ≥27B; Gemma-4-26B-A4B (MoE, 25,2B totales, 3,8B activos, sin gating) solo como punto intermedio, no cuenta para el umbral ≥27B denso. Fuente: https://huggingface.co/google/gemma-4-26B-A4B-it
- **Código de partida:** https://github.com/safety-research/introspection-mechanisms · https://github.com/acsresearch/latent-introspection-code · https://github.com/neevparikh/introspection · OWMI (huggingface.co/emilioferrara/owmi). Usan hooks PyTorch sobre HF; portar a nnsight es directo.
- **Controles:** sham sin inyección; perturbación aleatoria de igual norma; control "gaslight" a nivel de input (Singh, Linzen, Ravfogel 2026: los modelos no distinguen texto del steering); preguntas sí/no ajenas para medir sesgo a "sí" (Hahami et al.: detección binaria explicada por sesgo global, r=0,999); probe lineal como cota superior de información disponible; logit lens por capa (la señal está en capas medias y se suprime al final: Pearson-Vogel et al.); juez ciego que solo ve el texto.
- **Métricas separadas:** detección, identificación del concepto (cuidado con confabulaciones tipo "apple", Lederman & Mahowald) y localización de la frase inyectada (hasta 88 % en Llama-8B con inyección temprana).
- **Variante:** supresión de la dirección de rechazo (abliteration): según Macar et al. sube la detección.
- **Lectura:** mide acceso funcional a estados internos, no experiencia. Sirve para el criterio "evidencia mecanística, no autoinforme" del marco.
- **Resultado (2026-12-11, repo `results/E5/`, 0 €):** Gemma3-27B-IT Q3_K_S en CPU (llama.cpp), N = 50 conceptos, 350 ensayos; capa 31 de 62 y α = 8 fijados por piloto con regla previa. "Yes" 17/50 con inyección, 0/50 sham, 2/50 ruido de igual norma (Fisher p < 10⁻⁴). Pero la misma inyección vuelve "Yes" preguntas ajenas cuya respuesta es "No" (41/50; logit Yes−No −16 → +6). Detección corregida por sesgo: p = 0,35 (D vs ruido p = 0,998). **H1 no se apoya.** Identificación 3/50 (dust, boulders, snow); 26/50 respuestas incoherentes. Gaslight: 0/50 falsos "Yes". Reproduce la objeción de Hahami (sesgo global a "sí"). Límites: 3 bits, una sola capa/fuerza, 24 tokens. Siguiente: α 4-6 en capa 31 con más tokens, probe lineal y OLMo-3.1-32B por etapas (H2).

## E6. Transiciones de conciencia en sueño (opcional, ligado a H5)
- **Idea:** el inicio del sueño es una pérdida diaria de conciencia y el sueño REM, una vuelta sin conexión con el exterior: un caso natural de conciencia discontinua (H5, Severance/Nora).
- **Base:** NeuralBench trae tareas EEG de `sleep_stage` y `sleep_onset`; entrenar una sonda lineal sobre UBM con esos datos públicos.
- **Extensión con hardware:** si en E3.0 sale Muse S, registrar noches propias y aplicar la sonda. Diario de sueños al despertar como dato fenomenológico ciego al estadio.
- **Pregunta testable:** ¿los informes de "no había nada" vs "estaba soñando" se separan en el espacio de embeddings antes del despertar? Es Q1 (correlatos), no Q4.
- **Objetivos medibles (2026-12-10):** punto de bifurcación del inicio del sueño y señales de ralentización crítica (subida de varianza y autocorrelación) antes de él, siguiendo Grossman et al. (Nat Neurosci, N=1.011; inflexión ~4,5 min antes, error ~49 s). Despertares con pregunta de experiencia y clasificación en 4 estados mentales (Decat & Oudiette 2026). Umbrales preregistrados.
- **Límite:** 4 canales secos en sueño = calidad baja; la secuencia occipital→frontal será difícil de ver. Tratar como piloto. Los foundation models rinden mejor en contexto largo como el sueño (CHIL 2026).
- **Resultado (2026-12-11, datos públicos, repo `results/E6/`, preregistro fijado antes de abrir el EEG):**
  - **H2 (Sleep-EDF, 78 sujetos):** inflexión de la trayectoria vigilia→sueño 7,1 min antes del inicio puntuado (IC −9,3 a −5,1; 88 % de noches). Precede también al primer sueño puntuado (3,5 min en mediana, 72 % de noches). **Sin ralentización crítica:** varianza y autocorrelación no suben frente a vigilia control. Punto de giro sí, firma genérica de bifurcación no (2 canales, 100 Hz).
  - **Capa UBM:** sonda vigilia/sueño 0,85 con Fpz + Pz; su inflexión −8,5 min. Mediana estable, estimación por noche ruidosa.
  - **H1 (DREAM: Tononi/Siclari N2, 39 sujetos; réplica Zhang & Wamsley NREM, 27):** "experiencia" vs "nada" **no se separa** con 24 s previos (línea base 0,48/0,54, UBM 0,52/0,52; p > 0,3). El delta posterior (Siclari 2017) va en la dirección publicada, sin significación en Tononi; en Zhang lo explica el estadio (solo estadio 0,69).
  - **Para noches propias con Muse S:** vale para vigilia/sueño y punto de inflexión; no para decodificar experiencia.

## E7. Alineación no supervisada de cualidades (H7, 0-20 €)
- **Datos:** matriz humana de similitud de 93 colores (Kawakita et al. 2024, públicos). LLM: pedir similitud por pares (0-7) con los mismos códigos de color en texto; 3 repeticiones, T=0.
- **Modelos:** escala abierta (Qwen 0,5B→72B o Gemma 1B→27B), base vs instruct, y una VLM con parches de color (no texto).
- **Análisis:** GW optimal transport sin etiquetas (toolbox GWTune de los autores); métrica: acierto top-1 y top-5 del emparejamiento contra azar por permutación. También LLM↔LLM entre familias.
- **Aporte propio:** curva de escala, base vs instruct, texto vs visión, y convergencia entre familias (no publicada).
- **Lectura:** estructura compartida ≠ experiencia compartida. Si se cumple, da un criterio de comparación entre sustratos que no usa etiquetas humanas.
- **Estado (2026-12-10):** pipeline publicado en el repo (`code/E7`, PR #5): GW + RSA + nulo + curva de escala, validado con sintéticos. Falta ejecutar con datos: necesita un hilo en el entorno con red a OSF (9xwr2) y Hugging Face. Modelos previstos: Qwen2.5 0,5B→7B base e instruct (CPU, valor esperado de logits).
- **Resultado (2026-12-10, `results/E7/`, 0 €):** matriz humana de 426 participantes (OSF 9xwr2); Qwen2.5 0,5B-7B en CPU, valor esperado de logits, GW + 50 permutaciones. RSA con humanos: ≤1,5B ≈ 0; 3B base 0,27; 3B instruct 0,60; 7B instruct 0,70 (CIELAB 0,76). GW top-1 (azar 1,1 %): 3B instruct 15 % y 7B instruct 5 % (ambos p = 0,02); ≤1,5B y 3B base en azar; CIELAB 9 %; control humanos mitad A vs B 76 %. RSA crece monótona con escala (rho 1,0); top-1 no (3B > 7B). Instruct > base. Lejos de GPT-4 (91 %). 7B base no corrido (RAM).
- **Enmienda 1 (2026-12-10, `results/E7/enmienda1/`, preregistrada antes de correr):** ¿estructura común o herencia del lenguaje? RSA parcial con humanos descontando CIELAB: Qwen 3B/7B instruct 0,33/0,34; descontando además RGB, red aleatoria, nombres de color (GloVe, word2vec) y DINOv2 sigue en 0,27-0,31 (p < 0,001). Nombres de color solos: RSA 0,07, no explican nada del LLM (cambio < 2 %). DINOv2 (solo imágenes, sin lenguaje): parcial 0,36-0,40 (0,28-0,35 tras píxel y red aleatoria). CLIP (visión entrenada con texto) por debajo de DINOv2 (−0,13 a −0,17). GW 1000 permutaciones: CIELAB p = 0,001; Qwen y visión en curso. Lectura: la parte común no viene de colorimetría ni de nombres, y aparece en un modelo sin lenguaje; no se puede descartar que el LLM la aprenda de descripciones humanas en texto.

## E8. CHSH entre mentes separadas (H8)
- **Fase A (LLM, 0 €, control de pipeline):** dos instancias del mismo modelo, sin canal. Cada una recibe un ajuste binario (a/a', b/b') de RNG independientes y responde ±1 (p. ej. elegir entre dos palabras según una pregunta que depende del ajuste). Calcular S = E(a,b) − E(a,b') + E(a',b) + E(a',b'). Pesos compartidos = variable oculta local: debe salir \|S\| ≤ 2. Si sale > 2, el pipeline tiene fuga: sirve de auditoría para E1-E3.
- **Fase B (humanos):** parejas en lugares distintos, ajustes de QRNG locales revelados a la vez (ventana < tiempo de cualquier comunicación), respuestas ±1. Optimizar a priori las preguntas para maximizar S clásico (sin trampa: se fija con piloto aparte).
- **Potencia:** SE(S) ≈ 2/√n por combinación; S = 2,1 vs 2 (unilateral, potencia 0,8) ⇒ ~2.500 ensayos por combinación, ~10.000 en total. Viable online.
- **Valor:** convierte H1 en un número con límite teórico exacto. Cualquier correlación de "campo" que quepa en \|S\| ≤ 2 se explica por origen común.
- **Estado E8-A (2026-12-10, simulación, repo `code/E8/` y `results/E8/`):** 13 modelos de verdad conocida × 1.000 réplicas de 10.000 ensayos. Locales (origen común, ruido, memoria, salida compartida) → S ≤ 2, falsos S>2 ≈ 5 % en la frontera (nominal). Control cuántico S = 2,83 y S = 2,1 detectados (potencia 0,90 a 2.500/combinación; 0,8 se alcanza con ~2.000). Fugas con señalización, RNG sesgado y postselección (marcada o silenciosa) → marcadas como INVÁLIDO ≥ 98 %. Fuga óptima tipo caja PR → marcada solo si supera 2√2.
- **Estado E8-A con LLM real (2026-12-10, `results/E8/resultado_llm.md`):** dos instancias independientes de Qwen 2.5 1.5B, preguntas fijadas por el piloto (left/right, sun/moon, tea/coffee, yes/no), 10.000 ensayos, 0 pérdidas. S = −0,38 (IC −0,46 a −0,30), juego 45 % de victorias (límite local 75 %), auditoría limpia. Las correlaciones son el producto de los sesgos de cada lado.
- **Lo que la estadística no puede ver** (fuga PR con S ≤ 2√2, superdeterminismo con ajustes en apariencia uniformes): dan "S>2 limpio". Requisitos de diseño para E8-B: ajustes generados localmente y revelados solo tras registrar la respuesta, sello temporal de ambos lados, nº de ensayos fijado de antemano y ensayos perdidos registrados (cuentan como derrota).
- **Análisis fijado:** primario = juego CHSH (P(ganar) ≤ 3/4 local; p binomial exacta, válida con memoria entre ensayos); secundario = z de S contra 2 con IC bootstrap y BF10 (H1: S ~ U(2, 2√2)). Auditoría (α = 0,01, Bonferroni): no-señalización en marginales, uniformidad e independencia de ajustes, pérdidas, S > 2√2.
- **E8-B sin participantes (2026-12-11, `results/E8/resultado_faseB.md`):** 9 modelos humanos (25 parejas × 400): nulos locales rechazo ≤ 5 %, frontera exacta 3 %, S = 2,1 potencia 0,88, fuga por llamada INVÁLIDA 99 %, fuga PR invisible (solo diseño). Lapsos: margen de S = 2,1 sobre 3/4 = 0,0125; con ≥ 1 % de lapsos como derrota, potencia 0 a cualquier N; con moneda local, 1 % ya triplica N. Enmienda 1: sin límite de tiempo, respuesta forzada, sin feedback, sellos antes del intercambio. Cliente `code/E8/humanos/cliente.html` + `ingesta.py`, probados.
- **Agentes LLM que conocen el juego (2026-12-11):** Qwen2.5 3B/7B, reglas CHSH explícitas, sin pacto o con pacto redactado por el propio modelo (10 por modelo), 10.000 ensayos por condición. P(ganar): 3B 0,40 / 0,35 (máx. 0,75), 7B 0,26 / 0,30 (máx. 0,65). 0/20 pactos superan 0,75; 17/20 responden su propia entrada (25 %). Coordinan la ejecución, no la estrategia.

## E9. Sinergia e integración en díadas (H9, 0 €, reutiliza E3.0)
- **Datos:** Enophones y EMBRACE (ver E3.0).
- **Métricas:** O-information (Rosas 2019, estimador gaussiano) sobre AEC por canal de ambos miembros; ΦID/ΦR como proxy de integración del par y de cada individuo.
- **Contrastes:** díadas reales vs pseudo-díadas, interacción vs reposo; Φ díada vs máx(Φ individuales).
- **Ojo:** con 4 canales por persona, el proxy Φ es pobre: resultado exploratorio. Preregistrar banda, ventana y estimador.

## E10. Ignición colectiva en enjambres de agentes (H10, ~10-30 € API)
- **Diseño:** N = 4, 8, 16 agentes LLM con pizarra compartida de capacidad limitada (k entradas por ronda). Inyectar una señal en un agente con fuerza graduada (confianza o evidencia, 10 niveles). Medir proporción de agentes que la adoptan tras R rondas.
- **Control:** mismos agentes sin pizarra (solo vecinos) y pizarra sin límite de capacidad.
- **Predicción:** sigmoidea con umbral nítido solo con pizarra limitada; el umbral baja con N.
- **Análisis:** ajuste sigmoide vs lineal (ΔAIC), preregistrado. Modelos de familias distintas para descartar efecto de un solo modelo.
- **Resultado (2026-12-10, `results/E10/`, 0 €):** Qwen2.5-0.5B-Instruct y SmolLM2-360M-Instruct, k = 2, R = 4, 10 réplicas, 1.800 ensayos. Primaria (adopción): 0/18 celdas con umbral nítido; adopción casi plana frente a la fuerza de la señal (0,2-0,8). Secundaria (P(B) media): solo SmolLM2 con pizarra limitada muestra sigmoide (ΔAIC hasta 208) pero con amplitud 0,12 (< 0,3). Nulo a esta escala: los agentes pequeños no condicionan su elección a la confianza ajena. 
- **Extensión de escala (2026-12-11, `results/E10/scale3b/`, 0 €):** Qwen2.5-3B, Llama-3.2-3B y Gemma-3-4B, mismo diseño, 5 réplicas, 1.350 ensayos. Primaria: Qwen cumple H10a (umbral en `limited` N = 8 y 16, controles limpios; ΔAIC 40 y 24); Llama 0/9 (respuesta graduada); Gemma umbral en `limited` N = 8/16 pero también en `unlimited` N = 16 (falla control). Con regla de x0 interior solo queda Qwen N = 8 (x0 = 95,4). El umbral lo fija la competición por la pizarra (los agentes publican 95-100 % de confianza) y sube con N (+5 por log2 N): H10b no apoyada. Siguiente: ≥ 7B o barrer k.

## E11. Controles exógenos para E3 (H12, añadir a E3)
- **Covariables:** índice Kp (GFZ Potsdam, horario), amplitud de 50 Hz en cada registro, hora local, temperatura.
- **Nulo extra:** pseudo-pares desplazados ±24 h y ±7 días (mismo estado, distinto momento). Exceso simultáneo = conductor común o efecto real; solo cuenta lo que sobrevive a las covariables.
- **H11:** no hace falta experimento; cualquier efecto en (c)/(d) que sobreviva no puede atribuirse a campo EM.

## E12. Physarum y aprendizaje asociativo ilimitado (H13, opcional, ~30 €)
- **Material:** cultivo de *Physarum polycephalum* (kit escolar), agar, copos de avena, caja con control de humedad/temperatura y cámara de lapso de tiempo.
- **Fase 1:** replicar anticipación de Saigusa (3 pulsos secos a intervalo fijo; medir ralentización espontánea en el 4º).
- **Fase 2:** condicionamiento de segundo orden y estímulo compuesto (criterios UAL). Placas control sin emparejar.
- **Valor:** marcador mínimo sin neuronas y sin lenguaje; contrasta los criterios aplicados a LLM con un organismo no humano.

## Orden recomendado
E4 → E8-A → E1 (piloto) → E7 → E3.0 + E9 → E10 → E5 → E3 (+E11) → E6 → E8-B → E12 → E2.
