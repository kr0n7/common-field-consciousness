# E3.0 · Resultados con datos reales (2026-12-10)

Código: [code/E3.0](../../code/E3.0/README.md) · Preregistro: [preregistro/E3.0-validacion-ubm.md](../../preregistro/E3.0-validacion-ubm.md)

Entorno: CPU, Python 3.13, MNE 1.13.2, universal-brain 0.1.1, UBM tiny revisión `ff11aae548ba58e318f041e2aed581ee69f85383`. Hashes de los datos en `sha256_datos.txt`.

## Criterio B (puerta de hardware) · MNE sample, 289 ensayos, 4 clases, azar 0,25
Exactitud balanceada (IC 95 % bootstrap). Punto medio = (0,25 + full)/2.

| Método | full | muse4 | openbci8 | Punto medio |
|---|---|---|---|---|
| Línea base (ERP 25 Hz + LR) | 0,630 (0,574-0,683) | 0,471 (0,413-0,525) | 0,664 (0,614-0,715) | 0,440 |
| UBM tiny congelado | 0,353 (0,299-0,410) | 0,346 (0,293-0,399) | 0,391 (0,336-0,448) | 0,301 |

**Decisión preregistrada:** muse4 VALE (no falla con ningún método), openbci8 VALE → **2× Muse S Athena**.
Matices: muse4 pierde 16 puntos frente a full con la línea base (su IC sí queda bajo full); openbci8 iguala a full. UBM tiny rinde mucho peor que la línea base (0,35 vs 0,63): no usarlo como método principal en E3.

## Criterio C (sincronía AEC) · Enophones, 16 díadas × 4 tareas × 2 modalidades
- **Preregistrado (sin re-referencia, umbral fijo 150 µV pico a pico): NO EVALUABLE.** No pasa ninguna época: señal cruda de electrodos secos, mediana pico a pico 1-40 Hz ≈ 900 µV. `aec_resumen.json`.
- **Exploratorio (no preregistrado, añadido tras ver datos):** umbral robusto por registro (mediana + 3·MAD).
  - Re-referencia a orejas (`exploratorio_ears_robust/`): interacción alfa real z = 0,40 vs pseudo 0,003 (p_pseudo < 0,001, p_shift < 0,001); tras covariable 50 Hz z = 0,26. Reposo z = 0,71; online z = 0,49; presencial z = 0,30. Spearman AEC-hora en pseudo ρ = -0,01.
  - Sin re-referencia (`exploratorio_noref_robust/`): mismo patrón (interacción 0,48, reposo 0,90).
  - **Interpretación: artefacto técnico compartido, no acoplamiento cerebral.** Los canales de oreja de los dos miembros (personas distintas, también online) correlacionan en banda ancha hasta |r| = 0,82; el efecto es mayor en reposo que en interacción y mayor online que presencial; z = 0,9 (r ≈ 0,7) es inverosímil entre cerebros. El nulo de pseudo-díadas y el de desplazamiento no controlan una fuente común de adquisición.
- **Conclusión C:** pipeline NO listo para E3. Falta un control de artefacto común: correlación entre canales de referencia (oreja) de ambos miembros como covariable y criterio de exclusión, y comprobar en E3 que los dos dispositivos no comparten receptor/host/alimentación.

## Ficheros
`criterio_b.json`, `criterio_b_log.txt`, `aec_resumen.json`, `aec_pares.csv`, `aec_log.txt`, `inventario_enophones.txt`, `sha256_datos.txt`, `exploratorio_*/`.
