---
tipo: plan
proyecto: Consciencia - Campo común
creado: 2026-12-08
---
# Plan de acción

Roles: investigador humano = interfaz humana (experimentos con cuerpo, juicio fenomenológico, decisiones). IA = interfaz AI (búsqueda, síntesis, estadística, diseño de protocolos, vigilancia de literatura).

## Fase 0. Base (semana 1-2)
- [ ] Revisar [02 Marco de trabajo](02-marco-de-trabajo.md) y fijar credencias iniciales en [07 Registro de credencias](07-registro-de-credencias.md) (antes de leer más, para medir el propio sesgo).
- [ ] Crear cuenta en OSF (osf.io) para preregistros.
- [ ] Leer 3 textos núcleo: Seth & Bayne 2022 (revisión de teorías), COGITATE 2025 (Nature), Butlin et al. 2023 (indicadores en IA).

## Fase 1. Experimentos baratos y con control fuerte (mes 1-2)
- [x] E4 (IA, multi-instancia): demuestra cómo el "origen común" fabrica correlaciones que parecen campo. Coste 0 €. Es el control conceptual de todo lo demás. Corrido 2026-12-10 con Qwen 1.5B, Llama 1B y Gemma 1B (5.544 llamadas, CPU): sin auto-modelado general (lift solo en Gemma, +0,09; Qwen −0,23), la etiqueta del compañero sí cambia la respuesta (H3), T=0 todo coincide (H4). Pendiente: modelos ≥27B y condición humana.
- [x] E1 (RNG + intención): enmienda 1 hecha 2026-12-11 sobre datos públicos del GCP 1 (22 eventos preregistrados, 14 válidos): p empírico 0,16, BF10 1,47, no concluyente. GCP 2 no evaluable sin datos crudos (pedir a IONS). El RNG casero queda como opcional.

## Fase 1b. Validación con datos públicos (mes 2, 0 €, CPU)
- [ ] E3.0-A: pipeline de sincronía con UBM en díadas fNIRS públicas, pares reales vs falsos.
- [x] E3.0-A2: Enophones corrido (2026-12-10). Criterio C preregistrado no evaluable. Con la enmienda 1 (control de artefacto común validado) NO CUMPLE: no hay sincronía alfa más allá del artefacto. E3 usará la AEC parcial y dispositivos independientes.
- [x] E3.0-B: puerta de hardware cerrada (2026-12-10): muse4 VALE → 2× Muse S Athena.

## Fase 2. Experimentos con hardware (mes 2-4)
- [ ] E3 (sincronía interneuronal con 2 diademas EEG): solo si E1/E4 están cerrados y E3.0 da pipeline y hardware. Usa la capa UBM de [05 Experimentos](05-experimentos.md).
- [x] E6 con datos públicos (2026-12-11): inflexión del inicio del sueño ~7 min antes (cumple), sin ralentización crítica; experiencia vs nada no decodificable (nulo). Noches propias con Muse S: solo para vigilia/sueño e inflexión.
- [ ] E2 (Ganzfeld casero): requiere ~250 sesiones para tener potencia; decidir si merece la pena tras la fase 1.

## Fase 3. IA como laboratorio (continuo)
- [x] E5: replicar a pequeña escala el test de introspección por inyección de conceptos en un modelo de pesos abiertos. Hecho 2026-12-11 en Gemma3-27B Q3 en CPU: detección explicada por sesgo a "sí" (nulo corregido). Pendiente: barrido fino de α, probe y H2 con OLMo.
- [ ] Mantener [06 Índice vivo IA y labs](06-indice-vivo-ia-y-labs.md) (revisión mensual).

## Fase 3b. Hipótesis propias (H7-H13, desde 2026-12-10)
- [x] E8-A (CHSH con LLM): auditoría de pipeline, 0 €. Simulación hecha 2026-12-10: pipeline validado (repo `code/E8/`, `results/E8/`). Corrida real 2026-12-10: dos instancias de Qwen 1.5B, 10.000 ensayos, S = −0,38, juego 45 % (límite 75 %), auditoría limpia.
- [x] E7 (alineación de color por escala): hecho 2026-12-10 con Qwen2.5 0,5B-7B; alineación > azar desde 3B instruct, RSA crece con escala. Enmienda 1: el positivo sobrevive a controles de colorimetría, píxel y nombres de color; DINOv2 sin lenguaje también comparte estructura humana. GW 1000 permutaciones: CIELAB, Qwen 3B y 7B p ≤ 0,002. Enmienda 2 (2026-12-11): la geometría gradual se generaliza a objetos, olores y Morse (RSA parcial 0,23-0,39), no a consonantes; GW uno a uno solo en objetos con Qwen 7B. Pendiente: GW de controles de visión; siguiente, Gemma-4-26B-A4B en CPU y VLM.
- [x] E10 (ignición colectiva en agentes): hecho 2026-12-10 con modelos de 0,36-0,5B; nulo (0/18 celdas con umbral). Extensión 3-4B (2026-12-11): Qwen2.5-3B cumple H10a, Llama-3.2-3B no, Gemma-3-4B falla control; umbral en 95-100 % y sube con N (H10b no). Siguiente si hay cómputo: ≥ 7B o variar k.
- [ ] E9 (sinergia en díadas públicas).
- [x] E8-B sin participantes (2026-12-11): simulación humana, potencia, cliente offline con sellos e ingesta listos; enmienda 1 (ensayos sin límite de tiempo). Variante con agentes LLM 3B/7B que conocen el juego: 0/20 pactos > 75 %. Falta: piloto de preguntas y 25 parejas.
- [ ] E11 dentro de E3; E12 opcional.

## Fase 4. Síntesis (trimestral)
- [ ] Actualizar credencias con lo aprendido; escribir nota de síntesis por trimestre.

## Siguientes pasos inmediatos
1. Fijar credencias iniciales (10 min).
2. Elegir primer experimento: recomiendo E4 (gratis, rápido, enseña la trampa principal).
3. Hardware para E3: lo decide E3.0-B con un criterio fijado de antemano, no la preferencia.
4. Hardware por defecto si E3.0-B pasa: 2× Muse S Athena (~900 €) + OpenMuse (lectura cruda, LSL multi-dispositivo). Antes de E3: prueba de sincronía temporal entre diademas.
5. E5 necesita modelo ≥27B (Gemma3-27B-IT): corre en CPU con GGUF de 3 bits (4 CPU, 15 GB, ~22 s por ensayo). En ≤7B el resultado es nulo de forma consistente. Para E4/E7/E10 el siguiente punto de escala en CPU es Gemma-4-26B-A4B (3,8B activos; ver [06 Índice vivo IA y labs](06-indice-vivo-ia-y-labs.md)).
6. Vigilar (revisión mensual): resultados Ganzfeld multisitio (6 labs, datos cerrados dic 2026), COGITATE fase 2, INTREPID, GCP 2 de IONS.
7. Dependencias de E3.0: Python 3.12, `pip install universal-brain`, ~2 GB de datos; corre en CPU o Colab. Pesos CC BY-NC: solo uso no comercial.
