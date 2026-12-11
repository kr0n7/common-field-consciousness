# Preregistro E3-P / E9-P: acoplamiento y sinergia entre cerebros en reposo, con hiperescaneo EEG público

Línea A (campo común). Fase pública de [E3](E3-sincronia-eeg.md) (H1 débil, condición (c) "sin estímulo") y [E9](E9-sinergia-diadas.md) (H9a). Sustituye el hardware propio por dos datasets públicos de hiperescaneo. Aplica los controles de artefacto aprendidos en [E3.0](../results/E3.0/README.md) (artefacto compartido que imitaba acoplamiento).

- **Estado:** fijado 2026-12-11, antes de descargar ningún fichero de EEG. El SHA-256 de este fichero se publica con los resultados.
- **Datos vistos antes de fijar:** solo metadatos (README, `participants.tsv`, `*_eeg.json`, `*_channels.tsv`, un `events.tsv` de reposo de D2, listado de ficheros y tamaños). Ningún valor de EEG.

## 1. Pregunta y lógica
Si existe un acoplamiento entre mentes que no pasa por estímulos ni conducta (campo común), debería verse en personas que comparten espacio **en reposo**, sin tarea común: la actividad de los miembros de un grupo real debería parecerse más entre sí que la de miembros de grupos distintos (pseudo-grupos) y que la de la misma pareja desfasada en el tiempo. Un efecto así también lo producen fuentes comunes triviales (equipo de registro, red eléctrica, sala). Por eso cada resultado positivo debe sobrevivir a controles de artefacto fijados aquí, y se interpreta según el tipo de hardware.

## 2. Datos
| Código | Dataset | Grupos | Reposo | Hardware | Tarea (control positivo) |
|---|---|---|---|---|---|
| D1 | OpenNeuro ds008322 "Duorhythm" | 10 díadas (20 personas) | 2 min antes y 2 min después de la tarea, ojos abiertos, cruz de fijación | **un solo amplificador** BrainAmp para los dos gorros (64 + 64 canales, 1000 Hz, ref. FCz) | juego cooperativo rítmico, ensayos de 12 s "simultáneo", "alterno", "libre" |
| D2 | OpenNeuro ds007822 tríadas dilema del prisionero | 11 tríadas (33 personas) | `pdrest`, 3 × 60 s | 19 canales 10-20, 300 Hz, dispositivos separados sincronizados (según el artículo) | `pddecision` |

Lectura fijada de antemano: **D1 no puede dar evidencia de campo** aunque salga positivo (amplificador compartido); sirve para medir cuánto acoplamiento falso produce el hardware y para H-P2. **D2 es el test directo** (equipos separados), con el límite de que la sala sigue siendo común.

## 3. Hipótesis (unilaterales)
- **HP1 (D1, reposo pre + post):** acoplamiento real > pseudo-díadas y > desfase temporal.
- **HP2 (D1):** el exceso real (frente al desfase) es mayor en el reposo posterior a cooperar que en el previo.
- **HP3 (D2, reposo, test directo):** acoplamiento real > pseudo-tríadas y > desfase temporal.
- **HP4 (E9-P, sinergia):** la O-information entre personas de grupos reales es menor (más sinergia) que en pseudo-grupos, en reposo (D1 y D2 por separado).
- **HP0 (control positivo de sensibilidad):** en la tarea (D1 ensayos "simultáneo"; D2 `pddecision`) real > pseudo. Si HP0 falla en un dataset, sus nulos en reposo se declaran **no informativos**.

## 4. Preprocesado (igual en D1 y D2)
- Canales: los 19 del sistema 10-20 presentes en ambos datasets (Fp1, Fp2, F7, F3, Fz, F4, F8, T7/T3, C3, Cz, C4, T8/T4, P7/T5, P3, Pz, P4, P8/T6, O1, O2). En D1 se separan los dos gorros según los metadatos.
- D1 se remuestrea a 250 Hz con antialias; D2 se deja a 300 Hz.
- Canal malo: |z robusto del log-varianza| > 5 frente a los canales de la persona; se interpola por la media de sus vecinos 10-20 (o se excluye si hay > 4 malos: persona excluida).
- **Referencia media por persona** (quita todo lo que es común a todos los canales de una persona, incluida una referencia física compartida).
- Filtro FIR de fase cero 1-45 Hz. Épocas de 4 s sin solape. Época rechazada si el máximo pico a pico entre canales supera mediana + 3·MAD (×1,4826) de ese registro (criterio robusto de E3.0). Una época de pareja se usa solo si es válida en ambos miembros.
- Alineación temporal: D1 comparte reloj (alineación por muestra). D2: por inicio de registro; si las longitudes de los miembros de una tríada difieren > 1 s, por el primer evento común; si no se puede alinear, la tríada se excluye y se informa.
- Reposo D1: pre y post por separado (HP2) y juntos (HP1). Tarea D1: ensayos de 12 s, épocas de 4 s dentro de cada ensayo. Tarea D2: registro `pddecision` entero.

## 5. Métrica primaria
- **AEC alfa** (8-13 Hz): envolvente de Hilbert, correlación de Pearson por época entre cada canal de A y cada canal de B (19 × 19 pares), Fisher z, media sobre pares y épocas = Z de la pareja. En tríadas, media de las 3 parejas.
- Secundarias: theta 4-8, beta 13-30, gamma 30-45 Hz (informadas, sin decisión).

## 6. Nulos (ambos obligatorios)
- **Pseudo-grupos:** miembros de grupos distintos, mismo dataset y misma condición, alineados por inicio y recortados a la longitud común. Estadístico: media real − media de pseudo. p por permutación: 10.000 emparejamientos aleatorios sin ningún grupo real (en D1, emparejamientos de "persona 1" con "persona 2" de otra díada; en D2, tríadas con una persona de cada posición S01/S02/S03 de tríadas distintas). p = (1 + nº ≥ real)/(1 + 10.000).
- **Desfase temporal:** misma pareja con B desplazado circularmente en múltiplos de 4 s entre 12 s y longitud − 12 s; exceso de la pareja = real − media de desfases. Test: Wilcoxon de una muestra > 0 sobre grupos.

## 7. Controles de artefacto (puerta: el efecto solo cuenta si pasa los tres)
- **C1 ortogonalizada:** AEC alfa ortogonalizada (Hipp 2012, simétrica) entre personas. Quita cualquier componente común con desfase cero (equipo, red, referencia). Debe seguir real > pseudo (p < 0,05).
- **C2 forma de onda:** correlación de la señal cruda filtrada 1-45 Hz (no la envolvente) entre personas, media de |r| sobre pares canal-canal. Dos cerebros no comparten forma de onda a desfase cero; un artefacto sí.
- **C3 red eléctrica:** AEC en 58-62 Hz (señal antes del filtro 1-45). Puerta: el exceso alfa real − pseudo debe seguir > 0 (p < 0,05 por permutación) tras regresar, a nivel de pareja, la AEC alfa sobre C2 y C3.
- Se informa además la correlación entre el exceso alfa y C2/C3 por pareja.

## 8. E9-P: sinergia (HP4)
- Variables: envolvente alfa media en 5 regiones por persona (frontal: Fp1 Fp2 F7 F3 Fz F4 F8; central: C3 Cz C4; temporal: T7 T8 P7 P8; parietal: P3 Pz P4; occipital: O1 O2), en log, submuestreada a 4 Hz, z por persona, solo épocas válidas.
- O-information con estimador gaussiano (Rosas 2019). Estadístico del grupo: ΔO = O(todas) − Σ O(cada persona). ΔO < 0 = la unión añade sinergia.
- Nulo: pseudo-grupos con el mismo esquema de permutación (unilateral, real < pseudo).

## 9. Decisión
- α = 0,05 unilateral por hipótesis; Holm sobre HP1-HP4 informado aparte.
- **"Acoplamiento en reposo" en un dataset** = HP1/HP3 con p < 0,05 en los dos nulos **y** puerta C1-C3 superada.
- **"Candidato a campo común"** = solo si se cumple en **D2** (equipos separados) y HP0 se cumple en D2. Aun así queda el confusor de sala compartida (luz, sonido, ventilación, movimiento visible); se declara y se pide replicación en E3 con personas en salas separadas.
- Si HP3 sale nulo con HP0 positivo: dato en contra de un campo común detectable con EEG de superficie en reposo a esta escala (N pequeño: solo detecta efectos grandes; se informa el IC del exceso).

## 10. Potencia y límites
- D1 N = 10 díadas, D2 N = 11 tríadas. El test de permutación con 10-11 grupos tiene resolución p mínima ≈ 1/10.000 pero potencia solo para efectos grandes (d ≳ 0,8). Se informa tamaño del efecto e IC bootstrap (2.000) del exceso.
- Reposo corto (D1 2 min, D2 3 min) → ~30-45 épocas por registro.

## 11. Exploratorio (declarado, sin decisión)
- D1 tarea: "simultáneo" vs "alterno" vs "libre". Relación del exceso con `acquaintance_length` (D1).
- Mismo análisis con covariables E11 (hora de registro si está en metadatos).
