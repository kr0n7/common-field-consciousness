---
tipo: registro
proyecto: Consciencia - Campo común
creado: 2026-12-08
---
# Registro de credencias

Cada contribuidor humano rellena sus valores iniciales (0-100 %) antes de leer el resto, en una columna propia o un fichero aparte. Columna IA = propuesta inicial de la interfaz AI, justificada en [03 Resumen inicial](03-resumen-inicial.md).

| Hipótesis | Humano (inicio) | IA (inicio) | Fecha | Cambio y motivo |
|---|---|---|---|---|
| H1 Campo común fuerte (correlación entre mentes sin canal) | | 2-5 % | 2026-12-08 | 2026-12-11 E1 enmienda 1 (GCP 1, 14 eventos preregistrados): p 0,16, BF10 1,47, no concluyente. Se mantiene 2-5 % |
| H2 Campo común débil (acoplamiento por canales conocidos) | | >95 % | 2026-12-08 | |
| H3 La conciencia es fundamental (panpsiquismo/idealismo) | | 15-30 % (no testable) | 2026-12-08 | |
| H4 Algún LLM actual tiene alguna forma de experiencia | | 5-20 % | 2026-12-08 | |
| H5 Puede existir conciencia "discreta" sin continuidad temporal | | 40-60 % (conceptualmente coherente; sin método de prueba) | 2026-12-08 | |
| H6 LLMs grandes (≥27B) tienen acceso funcional parcial y causal a sus propios estados internos | | 50-65 % | 2026-12-11 | Baja por E5 propio: en Gemma3-27B Q3 la detección se explica entera por sesgo a "sí" (corregida p = 0,35; identificación 6 %). Se mantiene >50 % por Macar 2026 y réplicas en bf16; el nuestro es 3 bits y una sola capa/fuerza |
| H7 Mentes de sustratos distintos comparten la geometría relacional de cualidades (alineación no supervisada > azar, crece con escala) | | 60-70 % → 65-75 % → 70-80 % → 65-75 % | 2026-12-11 | E7: Qwen2.5 3B/7B instruct alinean > azar (top-1 15 %/5 %, p 0,02); RSA con humanos sube monótona con escala (0 → 0,70). ≤1,5B en azar. Enmienda 1: sobrevive a CIELAB, RGB, red aleatoria y nombres de color (parcial 0,27-0,34); DINOv2 sin lenguaje también (0,36-0,40); CLIP < DINOv2. Enmienda 2 (otros dominios): RSA parcial > 0 en objetos, olores y Morse, nulo en consonantes; GW uno a uno solo en objetos con Qwen 7B (p Holm 0,01); D3 de generalización no se cumple (1 de 4) |
| H8 Toda correlación sin canal entre mentes cumple \|S\| ≤ 2 (CHSH) | | >99,5 % | 2026-12-10 | Nueva. Equivale a H1 ≤0,5 % en su forma no local fuerte |
| H9a Sinergia entre cerebros en interacción > pseudo-díadas | | 40-50 % | 2026-12-10 | Nueva |
| H9b Integración de la díada supera la individual (sujeto de grupo IIT) | | <2 % | 2026-12-10 | Nueva |
| H10 Enjambres de agentes LLM con pizarra limitada muestran ignición colectiva | | 45-55 % → 40-50 % | 2026-12-10 | E10 con 0,36-0,5B: sin umbral (0/18 celdas); los agentes pequeños no responden a la confianza ajena. Nulo poco informativo a esta escala. 2026-12-11 extensión 3-4B: 1/3 familias cumple H10a (Qwen), umbral mecánico (competición por la pizarra) y sube con N; H10b contradicha. Se mantiene 40-50 % |
| H11 Acoplamiento EM directo entre cerebros | | <0,1 % | 2026-12-10 | Nueva. Descartada por cálculo de órdenes de magnitud |
| H12 Conductores exógenos producen sincronía detectable entre cerebros separados en EEG doméstico | | 5-15 % | 2026-12-10 | Nueva. Valor principal: control |
| H13 Physarum cumple criterios UAL | | 5-10 % (anticipación replica: ~50 %) | 2026-12-10 | Nueva |

## Revisión 2026-12-10
- H1: sin cambio (2-5 %). Ningún positivo nuevo preregistrado; los de 2025-2026 son post hoc. Revisar al publicarse el Ganzfeld multisitio.
- H2: sin cambio. Añade matiz: más sincronía ≠ mejor interacción.
- H4: sin cambio (5-20 %). Introspección funcional real pero estrecha; posiciones escépticas reforzadas (Seth BBS, Klein & Barron, Lerchner).
- H5: sin cambio (40-60 %). El sueño como bifurcación abrupta da un modelo empírico de discontinuidad (E6); Hoel argumenta contra la versión sin aprendizaje continuo.

Nota: las cifras de la IA son juicio propio, no datos. Sirven para tener un punto de partida explícito que se pueda corregir.
- H8: E8-A (simulación) valida el pipeline; credencia sin cambios hasta E8-B.
- H1: reformulada con H8. Si E8-B da \|S\| ≤ 2, el campo fuerte solo sobrevive como correlación clásica, explicable por origen común.
- H1 (vía E4, datos 2026-12-10): sin cambio (2-5 %). La coincidencia entre copias de modelos de 1B es origen común (T=0 = 1) y depende del contexto (la etiqueta del compañero la cambia), no del compañero real.
- H8 (vía E8-A con LLM real, 2026-12-10): sin cambio (>99,5 %). S = −0,38 con 10.000 ensayos; era el resultado esperado del control.
- H8 (vía E8-B sin participantes, 2026-12-11): sin cambio (>99,5 %). Agentes con reglas y pacto: 0/20 > 75 %. La fase B humana solo tiene potencia sin lapsos (enmienda 1).
- H2/H12 (vía E3.0, 2026-12-10): sin cambio. Enophones da AEC real ≫ pseudo solo con análisis exploratorio y explicable por artefacto técnico compartido (canales de oreja correlacionados entre personas, más en reposo y online): ejemplo directo de conductor exógeno (H12) que imita sincronía.
- H9a (vía E3.0 enmienda 1, 2026-12-10): de 40-50 % a 35-45 %. En Enophones, una vez quitado el artefacto común, la AEC alfa real no supera a las pseudo-díadas en interacción (4 canales secos: poca sensibilidad, sin descartar). H12: sin cambio en la cifra; el artefacto confirma su papel de control.
- H5 (vía E6, 2026-12-11): sin cambio (40-60 %). La caída en el sueño tiene un punto de giro minutos antes del sueño puntuado, pero sin ralentización crítica y sin firma EEG de "experiencia vs nada" decodificable antes del despertar (Tononi + Zhang, nulo). La discontinuidad existe como transición de estado; su contenido no se ve en el EEG de cuero cabelludo.
- H1/H3 (via Burgos-Salcedo 2026, Zenodo 19984346, 2026-12-11): no change. Theoretical framework without data; one of its pillars (Strømme 2025) is retracted. Its prediction closest to this project (microtubule correlations in paired meditators) cannot be measured with EEG. Nothing to preregister with public data.
