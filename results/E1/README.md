# E1 enmienda 1: resultados sobre datos públicos del GCP 1

Preregistro: [preregistro/E1-enmienda1-gcp.md](../../preregistro/E1-enmienda1-gcp.md) (SHA-256 `d3e7aab103dc9ace48e8787d0806fe0df0ed9e71292fad6aedcfcf264b627d74`, fusionado en PR #19 antes de descargar datos). Código: [code/E1/gcp_e1.py](../../code/E1/gcp_e1.py). Datos: `global-mind.org/data/eggsummary/`, descargados 2026-12-11; hashes en `ficheros_sha256.txt`.

## Primaria
| | Valor |
|---|---|
| Eventos válidos (E) | 14 de 22 |
| Z combinado (Stouffer) | 0,62 |
| p empírico (10.000 combinaciones de controles) | **0,16** |
| Media / DE del nulo empírico | −0,28 / 0,92 |
| Z calibrado | 0,98 |
| BF10 (prior δ ~ N(0,33; 0,10)) | **1,47** |
| Potencia real (δ = 0,33 inyectado, E = 14) | 0,38 |
| Decisión preregistrada | **No concluyente** |

No replica el efecto GCP a α = 0,05; tampoco hay evidencia contra él (BF10 entre 1/3 y 3).

## Exclusiones (reglas preregistradas)
- 6 años nuevos: faltan los ficheros del 31 de diciembre (2015, 2018, 2020-2023) en el servidor → < 50 % de segundos.
- París 2024 y eclipse 2024: la red tenía 8-9 huevos (< 10 por segundo).
- Huecos de datos en el servidor: 54 días de 644 (sobre todo nov-dic 2018, 2021, 2023).

## Por evento
| Evento | Categoría | Segundos | Z_e | Controles | Media controles |
|---|---|---|---|---|---|
| NY2017 | año nuevo | 13800 | 0,26 | 20 | 0,14 |
| NY2018 | año nuevo | 13800 | −0,49 | 20 | −0,07 |
| NY2020 | año nuevo | 13800 | −0,19 | 20 | 0,13 |
| NY2025 | año nuevo | 13800 | −0,17 | 19 | −0,27 |
| WC2018 | mundial | 7200 | 0,43 | 19 | −0,45 |
| WC2022 | mundial | 7200 | 1,32 | 19 | −0,26 |
| OG2016 | olimpiadas | 10800 | −1,23 | 20 | 0,22 |
| OW2018 | olimpiadas | 10800 | 0,93 | 20 | −0,16 |
| OG2020 | olimpiadas | 10800 | 0,56 | 20 | 0,12 |
| OW2022 | olimpiadas | 10800 | −0,33 | 14 | −0,26 |
| FUN_ISABEL2 | ceremonia | 7200 | 0,60 | 20 | −0,23 |
| CORON_CARLOS3 | ceremonia | 7200 | 0,54 | 20 | 0,20 |
| FUN_FRANCISCO | ceremonia | 7200 | −0,14 | 16 | −0,06 |
| ECL2017 | eclipse | 7200 | 0,19 | 20 | −0,10 |

Excluidos: NY2016, NY2019, NY2021-NY2024, OG2024, ECL2024. Detalle completo en `resultado.json`.

## Exploratorio
- Mínimo 20 huevos por segundo (`resultado_min20.json`): solo 7 eventos válidos; Z = −0,03, p_emp = 0,48, BF10 = 0,72.
- Por categoría (sin prueba): ceremonias y mundiales positivos, años nuevos y olimpiadas mezclados. Con 2-4 eventos por categoría no es interpretable.
- La red GCP 1 se ha reducido (≈ 25 huevos en 2018, ≈ 9-12 en 2024-2025): los análisis futuros sobre GCP 1 pierden potencia.

## Secundario: GCP 2 (IONS)
No evaluable. `gcp2.net` solo publica "coherencia" por minuto (ventana móvil de 3.600 s) por dispositivo y por red, no datos crudos por segundo (ver `gcp2.net/docs/data_download_calculations.pdf`). Contactar con IONS para datos crudos sería el siguiente paso.

## Reproducir
```
cd code/E1 && python gcp_e1.py --data data --out ../../results/E1
```
Descarga ~1,2 GB (589 ficheros diarios); ~2,5 min en 4 CPU.
