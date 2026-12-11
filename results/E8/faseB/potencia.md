# E8-B (humanos): simulación, auditoría y potencia sin participantes

Generado por `code/E8/fase_b_sim.py` (semilla 20261211, 500 réplicas).

## 1. Modelos humanos de verdad conocida (25 parejas × 400 ensayos = 10.000)

| Modelo | Lapsos | Política | S medio | Rechazo juego (α 0,05) | Veredicto dominante | Esperado |
|---|---|---|---|---|---|---|
| sesgo_individual | 0.0 | moneda | -0.004 | 0.000 | compatible con modelo local (99%) | local |
| sesgo_individual | 0.02 | moneda | -0.001 | 0.000 | compatible con modelo local (99%) | local |
| sesgo_individual | 0.02 | derrota | -0.001 | 0.000 | compatible con modelo local (96%) | local |
| alternancia | 0.0 | moneda | 0.000 | 0.000 | compatible con modelo local (99%) | local |
| alternancia | 0.02 | moneda | -0.001 | 0.000 | compatible con modelo local (98%) | local |
| alternancia | 0.02 | derrota | 0.000 | 0.000 | compatible con modelo local (98%) | local |
| pacto_optimo_sin_error | 0.0 | moneda | 2.000 | 0.030 | compatible con modelo local (99%) | local (frontera) |
| pacto_optimo_sin_error | 0.02 | moneda | 1.921 | 0.000 | compatible con modelo local (99%) | local (frontera) |
| pacto_optimo_sin_error | 0.02 | derrota | 2.000 | 0.000 | compatible con modelo local (98%) | local (frontera) |
| pacto_optimo_err5 | 0.0 | moneda | 1.620 | 0.000 | compatible con modelo local (97%) | local |
| pacto_optimo_err5 | 0.02 | moneda | 1.557 | 0.000 | compatible con modelo local (98%) | local |
| pacto_optimo_err5 | 0.02 | derrota | 1.620 | 0.000 | compatible con modelo local (95%) | local |
| feedback_memoria | 0.0 | moneda | 0.834 | 0.000 | compatible con modelo local (98%) | local |
| feedback_memoria | 0.02 | moneda | 0.804 | 0.000 | compatible con modelo local (98%) | local |
| feedback_memoria | 0.02 | derrota | 0.833 | 0.000 | compatible con modelo local (98%) | local |
| efecto_S2.1 | 0.0 | moneda | 2.100 | 0.876 | S>2 con pipeline limpio (85%) | S>2 |
| efecto_S2.1 | 0.02 | moneda | 2.016 | 0.114 | compatible con modelo local (86%) | S>2 |
| efecto_S2.1 | 0.02 | derrota | 2.103 | 0.000 | compatible con modelo local (97%) | S>2 |
| efecto_S2.2 | 0.0 | moneda | 2.199 | 1.000 | S>2 con pipeline limpio (97%) | S>2 |
| efecto_S2.2 | 0.02 | moneda | 2.112 | 0.948 | S>2 con pipeline limpio (93%) | S>2 |
| efecto_S2.2 | 0.02 | derrota | 2.201 | 0.002 | compatible con modelo local (96%) | S>2 |
| fuga_llamada | 0.0 | moneda | 0.593 | 0.000 | FUGA/INVÁLIDO: SEÑALIZACIÓN (99%) | SEÑALIZACIÓN |
| fuga_llamada | 0.02 | moneda | 0.572 | 0.000 | FUGA/INVÁLIDO: SEÑALIZACIÓN (99%) | SEÑALIZACIÓN |
| fuga_llamada | 0.02 | derrota | 0.590 | 0.000 | FUGA/INVÁLIDO: SEÑALIZACIÓN (99%) | SEÑALIZACIÓN |
| fuga_PR_30 | 0.0 | moneda | 2.600 | 1.000 | S>2 con pipeline limpio (99%) | S>2 (invisible: solo diseño) |
| fuga_PR_30 | 0.02 | moneda | 2.496 | 1.000 | S>2 con pipeline limpio (99%) | S>2 (invisible: solo diseño) |
| fuga_PR_30 | 0.02 | derrota | 2.600 | 1.000 | S>2 con pipeline limpio (97%) | S>2 (invisible: solo diseño) |

## 2. Ensayos totales necesarios (test del juego, unilateral α 0,05)

f = fracción de parejas con efecto (resto en la frontera local); L = tasa de lapso por lado.

| S | f | L | Política | P(ganar) | N (potencia 0,8) | N (0,9) |
|---|---|---|---|---|---|---|
| 2.05 | 1.0 | 0.0 | moneda | 0.7562 | 29.507 | 40.802 |
| 2.05 | 1.0 | 0.0 | derrota | 0.7562 | 29.507 | 40.802 |
| 2.05 | 1.0 | 0.01 | moneda | 0.7511 | 874.681 | 1.211.204 |
| 2.05 | 1.0 | 0.01 | derrota | 0.7412 | ∞ | ∞ |
| 2.05 | 1.0 | 0.02 | moneda | 0.7461 | ∞ | ∞ |
| 2.05 | 1.0 | 0.02 | derrota | 0.7263 | ∞ | ∞ |
| 2.05 | 1.0 | 0.05 | moneda | 0.7313 | ∞ | ∞ |
| 2.05 | 1.0 | 0.05 | derrota | 0.6825 | ∞ | ∞ |
| 2.05 | 0.5 | 0.0 | moneda | 0.7531 | 118.368 | 163.822 |
| 2.05 | 0.5 | 0.0 | derrota | 0.7531 | 118.368 | 163.822 |
| 2.05 | 0.5 | 0.01 | moneda | 0.7481 | ∞ | ∞ |
| 2.05 | 0.5 | 0.01 | derrota | 0.7381 | ∞ | ∞ |
| 2.05 | 0.5 | 0.02 | moneda | 0.7431 | ∞ | ∞ |
| 2.05 | 0.5 | 0.02 | derrota | 0.7233 | ∞ | ∞ |
| 2.05 | 0.5 | 0.05 | moneda | 0.7285 | ∞ | ∞ |
| 2.05 | 0.5 | 0.05 | derrota | 0.6797 | ∞ | ∞ |
| 2.05 | 0.2 | 0.0 | moneda | 0.7512 | 741.068 | 1.026.158 |
| 2.05 | 0.2 | 0.0 | derrota | 0.7512 | 741.068 | 1.026.158 |
| 2.05 | 0.2 | 0.01 | moneda | 0.7462 | ∞ | ∞ |
| 2.05 | 0.2 | 0.01 | derrota | 0.7363 | ∞ | ∞ |
| 2.05 | 0.2 | 0.02 | moneda | 0.7413 | ∞ | ∞ |
| 2.05 | 0.2 | 0.02 | derrota | 0.7215 | ∞ | ∞ |
| 2.05 | 0.2 | 0.05 | moneda | 0.7268 | ∞ | ∞ |
| 2.05 | 0.2 | 0.05 | derrota | 0.6780 | ∞ | ∞ |
| 2.1 | 1.0 | 0.0 | moneda | 0.7625 | 7.333 | 10.123 |
| 2.1 | 1.0 | 0.0 | derrota | 0.7625 | 7.333 | 10.123 |
| 2.1 | 1.0 | 0.01 | moneda | 0.7573 | 21.750 | 30.067 |
| 2.1 | 1.0 | 0.01 | derrota | 0.7473 | ∞ | ∞ |
| 2.1 | 1.0 | 0.02 | moneda | 0.7521 | 261.117 | 361.487 |
| 2.1 | 1.0 | 0.02 | derrota | 0.7323 | ∞ | ∞ |
| 2.1 | 1.0 | 0.05 | moneda | 0.7369 | ∞ | ∞ |
| 2.1 | 1.0 | 0.05 | derrota | 0.6882 | ∞ | ∞ |
| 2.1 | 0.5 | 0.0 | moneda | 0.7562 | 29.507 | 40.802 |
| 2.1 | 0.5 | 0.0 | derrota | 0.7562 | 29.507 | 40.802 |
| 2.1 | 0.5 | 0.01 | moneda | 0.7511 | 874.681 | 1.211.204 |
| 2.1 | 0.5 | 0.01 | derrota | 0.7412 | ∞ | ∞ |
| 2.1 | 0.5 | 0.02 | moneda | 0.7461 | ∞ | ∞ |
| 2.1 | 0.5 | 0.02 | derrota | 0.7263 | ∞ | ∞ |
| 2.1 | 0.5 | 0.05 | moneda | 0.7313 | ∞ | ∞ |
| 2.1 | 0.5 | 0.05 | derrota | 0.6825 | ∞ | ∞ |
| 2.1 | 0.2 | 0.0 | moneda | 0.7525 | 185.056 | 256.161 |
| 2.1 | 0.2 | 0.0 | derrota | 0.7525 | 185.056 | 256.161 |
| 2.1 | 0.2 | 0.01 | moneda | 0.7475 | ∞ | ∞ |
| 2.1 | 0.2 | 0.01 | derrota | 0.7375 | ∞ | ∞ |
| 2.1 | 0.2 | 0.02 | moneda | 0.7425 | ∞ | ∞ |
| 2.1 | 0.2 | 0.02 | derrota | 0.7227 | ∞ | ∞ |
| 2.1 | 0.2 | 0.05 | moneda | 0.7279 | ∞ | ∞ |
| 2.1 | 0.2 | 0.05 | derrota | 0.6791 | ∞ | ∞ |
| 2.2 | 1.0 | 0.0 | moneda | 0.7750 | 1.811 | 2.490 |
| 2.2 | 1.0 | 0.0 | derrota | 0.7750 | 1.811 | 2.490 |
| 2.2 | 1.0 | 0.01 | moneda | 0.7695 | 2.984 | 4.111 |
| 2.2 | 1.0 | 0.01 | derrota | 0.7596 | 12.526 | 17.305 |
| 2.2 | 1.0 | 0.02 | moneda | 0.7641 | 5.746 | 7.928 |
| 2.2 | 1.0 | 0.02 | derrota | 0.7443 | ∞ | ∞ |
| 2.2 | 1.0 | 0.05 | moneda | 0.7482 | ∞ | ∞ |
| 2.2 | 1.0 | 0.05 | derrota | 0.6994 | ∞ | ∞ |
| 2.2 | 0.5 | 0.0 | moneda | 0.7625 | 7.333 | 10.123 |
| 2.2 | 0.5 | 0.0 | derrota | 0.7625 | 7.333 | 10.123 |
| 2.2 | 0.5 | 0.01 | moneda | 0.7573 | 21.750 | 30.067 |
| 2.2 | 0.5 | 0.01 | derrota | 0.7473 | ∞ | ∞ |
| 2.2 | 0.5 | 0.02 | moneda | 0.7521 | 261.117 | 361.487 |
| 2.2 | 0.5 | 0.02 | derrota | 0.7323 | ∞ | ∞ |
| 2.2 | 0.5 | 0.05 | moneda | 0.7369 | ∞ | ∞ |
| 2.2 | 0.5 | 0.05 | derrota | 0.6882 | ∞ | ∞ |
| 2.2 | 0.2 | 0.0 | moneda | 0.7550 | 46.158 | 63.850 |
| 2.2 | 0.2 | 0.0 | derrota | 0.7550 | 46.158 | 63.850 |
| 2.2 | 0.2 | 0.01 | moneda | 0.7499 | ∞ | ∞ |
| 2.2 | 0.2 | 0.01 | derrota | 0.7400 | ∞ | ∞ |
| 2.2 | 0.2 | 0.02 | moneda | 0.7449 | ∞ | ∞ |
| 2.2 | 0.2 | 0.02 | derrota | 0.7251 | ∞ | ∞ |
| 2.2 | 0.2 | 0.05 | moneda | 0.7301 | ∞ | ∞ |
| 2.2 | 0.2 | 0.05 | derrota | 0.6814 | ∞ | ∞ |
| 2.4 | 1.0 | 0.0 | moneda | 0.8000 | 441 | 601 |
| 2.4 | 1.0 | 0.0 | derrota | 0.8000 | 441 | 601 |
| 2.4 | 1.0 | 0.01 | moneda | 0.7940 | 572 | 782 |
| 2.4 | 1.0 | 0.01 | derrota | 0.7841 | 965 | 1.323 |
| 2.4 | 1.0 | 0.02 | moneda | 0.7881 | 768 | 1.052 |
| 2.4 | 1.0 | 0.02 | derrota | 0.7683 | 3.395 | 4.678 |
| 2.4 | 1.0 | 0.05 | moneda | 0.7708 | 2.640 | 3.635 |
| 2.4 | 1.0 | 0.05 | derrota | 0.7220 | ∞ | ∞ |
| 2.4 | 0.5 | 0.0 | moneda | 0.7750 | 1.811 | 2.490 |
| 2.4 | 0.5 | 0.0 | derrota | 0.7750 | 1.811 | 2.490 |
| 2.4 | 0.5 | 0.01 | moneda | 0.7695 | 2.984 | 4.111 |
| 2.4 | 0.5 | 0.01 | derrota | 0.7596 | 12.526 | 17.305 |
| 2.4 | 0.5 | 0.02 | moneda | 0.7641 | 5.746 | 7.928 |
| 2.4 | 0.5 | 0.02 | derrota | 0.7443 | ∞ | ∞ |
| 2.4 | 0.5 | 0.05 | moneda | 0.7482 | ∞ | ∞ |
| 2.4 | 0.5 | 0.05 | derrota | 0.6994 | ∞ | ∞ |
| 2.4 | 0.2 | 0.0 | moneda | 0.7600 | 11.486 | 15.866 |
| 2.4 | 0.2 | 0.0 | derrota | 0.7600 | 11.486 | 15.866 |
| 2.4 | 0.2 | 0.01 | moneda | 0.7548 | 49.554 | 68.551 |
| 2.4 | 0.2 | 0.01 | derrota | 0.7449 | ∞ | ∞ |
| 2.4 | 0.2 | 0.02 | moneda | 0.7497 | ∞ | ∞ |
| 2.4 | 0.2 | 0.02 | derrota | 0.7299 | ∞ | ∞ |
| 2.4 | 0.2 | 0.05 | moneda | 0.7347 | ∞ | ∞ |
| 2.4 | 0.2 | 0.05 | derrota | 0.6859 | ∞ | ∞ |

## 3. Comprobación Monte Carlo de la potencia analítica

| Escenario | Potencia MC | Analítica |
|---|---|---|
| S=2.1 · f=1.0 · L=0.0 · moneda · 25x400 | 0.892 | 0.897 |
| S=2.1 · f=1.0 · L=0.01 · moneda · 30x400 | 0.570 | 0.578 |
| S=2.1 · f=1.0 · L=0.02 · derrota · 25x400 | 0.000 | 0.000 |
| S=2.2 · f=0.5 · L=0.01 · moneda · 25x400 | 0.514 | 0.514 |
| S=2.0 · f=1.0 · L=0.0 · moneda · 25x400 | 0.050 | 0.050 |
