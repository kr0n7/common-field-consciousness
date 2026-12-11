# Preregistro E1, enmienda 1: análisis confirmatorio sobre datos públicos del GCP

Enmienda de [E1-rng-intencion.md](E1-rng-intencion.md). Sustituye el RNG propio por los datos públicos de la red de RNG del Global Consciousness Project (GCP 1, `global-mind.org/data/eggsummary/`). Se fija entera antes de descargar ningún dato.

- **Estado:** fijado 2026-12-11, antes de descargar datos. El hash SHA-256 de este fichero se publica con los resultados.
- **Protocolo de referencia:** [docs/05-experimentos.md](../docs/05-experimentos.md#e1-rng--intención-mini-gcp-casero)
- **Datos vistos antes de fijar:** solo el índice de directorios (qué días existen: GCP 1 tiene ficheros diarios `basketdata-AAAA-MM-DD.csv.gz` hasta 2025-10-31) y el tamaño de un fichero. Ningún valor de huevo.

## 1. Hipótesis
- **H1-GCP (confirmatoria, unilateral):** durante eventos de atención masiva programados, la varianza de la red (Stouffer Z por segundo, al cuadrado) supera su valor esperado. Es la hipótesis "formal" del GCP, aplicada a eventos no analizados en su serie formal (cerrada en 2015).
- Efecto de referencia (serie formal GCP 1998-2015, ~500 eventos, Z ≈ 7,3): δ ≈ 0,33 de Z por evento.

## 2. Eventos (fijados ahora, regla objetiva)
Regla: eventos con hora de inicio fijada de antemano, audiencia mundial en directo masiva, entre 2016-01-01 y 2025-10-31 (cobertura de datos), ventana fija desde la hora programada. Sin eventos no programados (atentados, desastres, elecciones), porque su inicio y ventana serían elección a posteriori.

| # | Evento | Ventana UTC |
|---|---|---|
| 1-10 | Año nuevo 2016 a 2025 | Para cada huso entero UTC−10 … UTC+12 (23 husos): medianoche local ± 5 min (600 s). 13.800 s por año |
| 11 | Final Mundial 2018 (Moscú) | 2018-07-15 15:00-17:00 |
| 12 | Final Mundial 2022 (Lusail) | 2022-12-18 15:00-17:00 |
| 13 | Inauguración JJOO Río 2016 | 2016-08-05 23:00 - 08-06 02:00 |
| 14 | Inauguración JJOO invierno PyeongChang 2018 | 2018-02-09 11:00-14:00 |
| 15 | Inauguración JJOO Tokio 2020 | 2021-07-23 11:00-14:00 |
| 16 | Inauguración JJOO invierno Pekín 2022 | 2022-02-04 12:00-15:00 |
| 17 | Inauguración JJOO París 2024 | 2024-07-26 17:30-20:30 |
| 18 | Funeral de Isabel II | 2022-09-19 10:00-12:00 |
| 19 | Coronación de Carlos III | 2023-05-06 10:00-12:00 |
| 20 | Funeral del papa Francisco | 2025-04-26 08:00-10:00 |
| 21 | Eclipse total EE. UU. 2017 | 2017-08-21 17:25-19:25 (máximo ± 1 h) |
| 22 | Eclipse total Norteamérica 2024 | 2024-04-08 17:17-19:17 (máximo ± 1 h) |

Inauguraciones: 3 h desde la hora programada. Finales, funerales, coronación: 2 h.

## 3. Datos y limpieza
- Fuente: ficheros diarios GCP 1. Fila de datos = segundo; valor de cada huevo = suma de 200 bits (esperado 100, varianza 50).
- Valor válido: entero en [0, 200]; si no, se descarta ese huevo-segundo.
- Huevo podrido (por huevo y día, calculado sobre el día entero, no la ventana): se excluye el huevo ese día si |z de su media| > 5 o |z de su varianza| > 5 (varianza muestral frente a 50, z = (s²/50 − 1)·√((n−1)/2)), o si tiene < 3.600 segundos válidos.
- Segundo válido: ≥ 10 huevos válidos.
- Falta de datos: un evento con < 50 % de segundos válidos se excluye y se informa.

## 4. Estadístico
- Por segundo: z_i = (x_i − 100)/√50; Zs = Σz_i/√N.
- Por evento: Z_e = Σ_t (Zs² − 1) / √(2T), T = segundos válidos.
- Combinado: Z_comb = ΣZ_e/√E (Stouffer, pesos iguales).

## 5. Controles y prueba primaria
- **Ventanas de control:** misma estructura horaria UTC desplazada ±7k días, k = 1…10 (20 por evento; mismo día de la semana). Se descarta el control que cae a ≤ 1 día de cualquier evento de la lista o sin datos suficientes (misma regla del punto 3).
- **Prueba primaria (una sola):** p empírico = fracción de 10.000 combinaciones nulas (para cada evento, una de sus ventanas de control al azar; semilla 20261211) con Z_comb_nulo ≥ Z_comb observado. α = 0,05 unilateral. Calibra cualquier desviación de la varianza teórica o ciclo diario/semanal.
- **Control positivo del pipeline:** sobre ventanas de control, inyectar un sesgo que dé δ = 0,33 por evento y comprobar que se recupera (potencia empírica).
- **Potencia declarada:** con E = 22 y δ = 0,33, E[Z_comb] ≈ 1,55; potencia ≈ 0,46 a α = 0,05. Un nulo no excluye un efecto del tamaño GCP; se cuantifica con el Bayes factor.

## 6. Bayes factor
- Sobre Z_cal = (Z_comb − media_nula)/de_nula, con media y desviación de las 10.000 combinaciones nulas.
- H0: δ = 0. H1: δ ~ Normal(0,33; 0,10²) truncada a δ > 0 (prior de replicación tomado de la serie formal GCP). Z_cal ~ Normal(δ·√E, 1).
- Lectura: BF10 > 3 apoya H1; BF10 < 1/3 apoya H0; entre medias, no concluyente.

## 7. Decisión
- p_emp < 0,05 → replicación del efecto GCP en eventos nuevos.
- p_emp ≥ 0,05 y BF10 < 1/3 → evidencia contra un efecto del tamaño GCP.
- Otro caso → no concluyente.

## 8. Secundario y exploratorio
- **GCP 2 (IONS, gcp2.net):** solo si ofrece datos crudos por segundo y dispositivo para eventos 2-22 posteriores a su arranque; mismo análisis, informado aparte. Si solo publica "coherencia" derivada, se declara no evaluable.
- Exploratorio (se reporta como tal): Z_e por evento y por categoría; p teórico de Z_comb; sensibilidad a mínimo de 20 huevos por segundo; estadístico de correlación entre pares de huevos.

## 9. Publicación
- Script `code/E1/`, lista de ficheros descargados con SHA-256, resultados por evento y nulos en `results/E1/`, hash de este preregistro.
