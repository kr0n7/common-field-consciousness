# E8-B sin participantes (2026-12-11)

**Resultado: pipeline de fase B listo (cliente offline + ingesta con sellos), validado con 9 modelos humanos de verdad conocida. La potencia depende casi solo de los lapsos: con ≥ 1 % de ensayos sin respuesta contados como derrota, S = 2,1 es indetectable con cualquier N. Enmienda propuesta: ensayos sin límite de tiempo. Agentes LLM que conocen el juego: 0/20 pactos superan el 75 %; 17/20 juegan la peor estrategia (25 %).**

## 1. Simulación humana ([faseB/potencia.md](faseB/potencia.md), `code/E8/fase_b_sim.py`)
Diseño: 25 parejas × 400 ensayos = 10.000, 500 réplicas por modelo.
- Nulos locales (sesgo individual, alternancia, pacto óptimo, pacto con 5 % de errores, feedback con memoria): rechazo ≤ 5 %. Pacto óptimo sin error = frontera exacta S = 2: rechazo 3 %.
- Efecto S = 2,1 en todas las parejas, sin lapsos: potencia 0,88 (analítica 0,90). S = 2,2: 1,00.
- Fuga por llamada entre la pareja: INVÁLIDO por señalización en 99 %.
- Fuga tipo caja PR (B conoce a y x a tiempo en 30 % de ensayos): S = 2,6 "limpio" en 99 %. Solo la evita el diseño.

## 2. Potencia (test del juego, α 0,05 unilateral)
| Escenario | P(ganar) | N para 0,8 | N para 0,9 |
|---|---|---|---|
| S = 2,1, todas las parejas, sin lapsos | 0,7625 | 7.333 | 10.123 |
| S = 2,1, 1 % lapsos por lado, derrota (regla actual) | 0,7473 | ∞ | ∞ |
| S = 2,1, 1 % lapsos, moneda local | 0,7573 | 21.750 | 30.067 |
| S = 2,1, 2 % lapsos, moneda local | 0,7521 | 261.117 | 361.487 |
| S = 2,1, solo la mitad de las parejas | 0,7562 | 29.507 | 40.802 |
| S = 2,2, todas, sin lapsos | 0,7750 | 1.811 | 2.490 |

El margen sobre 3/4 con S = 2,1 es 0,0125; cada punto de lapso con derrota resta ~0,0076 por lado. Con moneda local (sigue siendo estrategia local, la cota 3/4 vale) resta ~0,0026. Monte Carlo coincide con la analítica (diferencias ≤ 0,01).

## 3. Pipeline para personas (`code/E8/humanos/`)
- `cliente.html`: un fichero, funciona sin red. Ajuste generado en el dispositivo (CSPRNG) al empezar cada ensayo, sin límite de tiempo, sin feedback, cadena de hashes SHA-256 por ensayo y sello final que cada lado envía antes de ver nada del otro.
- `ingesta.py`: verifica cadena, sello, nº de ensayos y orden; pareja que falla = INVÁLIDA y sus ensayos cuentan como derrota (sin postselección); une y corre `chsh.analyse`; heterogeneidad entre parejas como exploratorio.
- Probado: `test_ingesta.py` (6 parejas sintéticas, una manipulada tras el sello: detectada) y cliente real en Chromium headless (20 ensayos, cadena verificada por Python sin errores).

## 4. Agentes LLM que conocen el juego ([agentes/](agentes/), `code/E8/agentes_b.py`)
Dos copias de Qwen2.5 3B / 7B instruct (GGUF Q4_K_M, sha256 en [agentes/modelos_sha256.txt](agentes/modelos_sha256.txt)), reglas del juego CHSH estándar explícitas. Sin pacto: solo reglas. Pacto: el modelo redacta una estrategia antes de separarse (10 pactos = 10 "parejas"). Respuesta a T = 1 calculada exacta con logits de "0"/"1"; 10.000 ensayos por condición con RNG independientes por lado.

| Modelo | Condición | P(ganar) | S | Veredicto |
|---|---|---|---|---|
| Qwen2.5-3B | sin pacto | 0,404 | −0,77 | local |
| Qwen2.5-3B | pacto (10) | 0,351 (máx. 0,750) | −1,17 | local |
| Qwen2.5-7B | sin pacto | 0,258 | −1,97 | local |
| Qwen2.5-7B | pacto (10) | 0,295 (máx. 0,649) | −1,63 | local |

- 0/20 pactos superan 0,75. 2/10 pactos de 3B llegan al óptimo clásico (0,75), pero por accidente: el texto es contradictorio y la ejecución lo resuelve como "responde siempre 0". 7B no lo alcanza nunca (máx. 0,65).
- 17/20 pactos, y 7B sin pacto, juegan "responde tu entrada", que gana el 25 % (la peor estrategia). El modelo afirma en el texto que la estrategia cumple XOR = AND sin comprobarlo.
- Lectura: con pacto explícito (variable oculta local en texto) las copias coordinan bien la ejecución, pero el techo lo pone la estrategia local, nunca la "conexión" entre copias.

## Enmienda propuesta al preregistro
1. Fase B sin límite de tiempo por ensayo y respuesta forzada: elimina lapsos; el abandono sigue contando como derrota.
2. Muestra: 25 parejas × 400 ensayos (10.000) para S = 2,1 con potencia 0,90; parejas fijadas antes de empezar.
3. Sin feedback durante la sesión; sellos enviados antes del intercambio de ficheros.
