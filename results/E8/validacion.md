# E8-A: validación del pipeline CHSH (simulación)

Semilla 20261210, 2500 ensayos por combinación (10000 por réplica), 1000 réplicas por modelo. Generado por `code/E8/simulate.py`.

| Modelo | S teórico | S medio ± sd | S>2 (z) | S>2 (juego) | Veredicto dominante | Esperado |
|---|---|---|---|---|---|---|
| independiente | 0.000 | -0.001 ± 0.040 | 0.00 | 0.00 | compatible con modelo local (98%) | local |
| local_origen_comun | 2.000 | 1.998 ± 0.035 | 0.05 | 0.04 | compatible con modelo local (93%) | local |
| local_ruido10 | 1.280 | 1.279 ± 0.040 | 0.00 | 0.00 | compatible con modelo local (99%) | local |
| local_memoria | — | 1.000 ± 0.036 | 0.00 | 0.00 | compatible con modelo local (98%) | local |
| salida_compartida | 2.000 | 2.000 ± 0.000 | 0.00 | 0.05 | compatible con modelo local (98%) | local |
| cuantico_tsirelson | 2.828 | 2.828 ± 0.028 | 1.00 | 1.00 | S>2 con pipeline limpio (96%) | S>2 |
| cuantico_S2.1 | 2.100 | 2.101 ± 0.034 | 0.90 | 0.89 | S>2 con pipeline limpio (87%) | S>2 |
| fuga_senalizacion | — | 1.502 ± 0.037 | 0.00 | 0.00 | FUGA/INVÁLIDO: SEÑALIZACIÓN (99%) | SEÑALIZACIÓN |
| fuga_cajaPR | 3.000 | 2.999 ± 0.027 | 1.00 | 1.00 | FUGA/INVÁLIDO: SUPRACUÁNTICO (98%) | S>2 |
| rng_sesgado | — | 2.000 ± 0.035 | 0.04 | 0.04 | FUGA/INVÁLIDO: AJUSTES_NO_ALEATORIOS (99%) | AJUSTES_NO_ALEATORIOS |
| superdeterminismo | 2.600 | 2.600 ± 0.031 | 1.00 | 1.00 | S>2 con pipeline limpio (98%) | S>2 |
| postseleccion_marcada | — | 2.486 ± 0.034 | 1.00 | 0.05 | FUGA/INVÁLIDO: PÉRDIDAS (98%) | PÉRDIDAS |
| postseleccion_silenciosa | — | 2.487 ± 0.032 | 1.00 | 1.00 | FUGA/INVÁLIDO: PÉRDIDAS (99%) | PÉRDIDAS |

## Potencia para S = 2,1 y error tipo I en S = 2

| Ensayos/combinación | Potencia z | Potencia z (analítica) | Potencia juego | Tipo I z | Tipo I juego |
|---|---|---|---|---|---|
| 500 | 0.37 | 0.37 | 0.36 | 0.052 | 0.044 |
| 1000 | 0.59 | 0.58 | 0.56 | 0.058 | 0.041 |
| 1500 | 0.73 | 0.74 | 0.71 | 0.058 | 0.055 |
| 2000 | 0.82 | 0.84 | 0.81 | 0.041 | 0.038 |
| 2500 | 0.91 | 0.90 | 0.91 | 0.041 | 0.038 |
| 3000 | 0.94 | 0.94 | 0.94 | 0.052 | 0.048 |
| 4000 | 0.98 | 0.98 | 0.98 | 0.054 | 0.052 |
