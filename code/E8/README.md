# E8: CHSH entre mentes separadas (H8)

Solo requiere Python ≥ 3.9 y numpy.

| Fichero | Qué hace |
|---|---|
| `chsh.py` | Análisis: correladores, S, IC bootstrap, z contra 2, BF10, juego CHSH (p binomial, válido con memoria), auditoría (no-señalización, ajustes, pérdidas, S > 2√2) y veredicto. CLI sobre CSV `a,b,x,y`. |
| `simulate.py` | E8-A simulado: 13 modelos de verdad conocida (locales, cuánticos, fugas, RNG sesgado, superdeterminismo, postselección) y curva de potencia. Escribe `results/E8/validacion.{md,json}`. |
| `llm_trials.py` | Plan de ensayos, prompts y puntuación para la corrida con dos instancias LLM. Incluye un stub determinista para prueba en seco. |
| `test_chsh.py` | Pruebas: `python test_chsh.py`. |
| `fase_b_sim.py` | E8-B sin participantes: 9 modelos humanos (sesgo, alternancia, pacto óptimo, feedback, efecto, fugas), lapsos y potencia por parejas × ensayos. Escribe `results/E8/faseB/`. |
| `humanos/cliente.html` | Cliente offline de un lado para fase B: ajuste local (CSPRNG), sin límite de tiempo, cadena de hashes y sello final. |
| `humanos/ingesta.py` | Verifica ficheros y sellos de cada pareja, une y analiza. Prueba: `python humanos/test_ingesta.py`. |
| `agentes_b.py` | Variante con agentes LLM que conocen el juego (sin pacto / con pacto). Requiere `llama-cpp-python` y un GGUF. |

```
cd code/E8
python test_chsh.py
python simulate.py --reps 1000          # ~1 min, semilla fija
python chsh.py ensayos.csv --n-plan 10000
python fase_b_sim.py --reps 500            # ~1,5 min
python humanos/ingesta.py carpeta_sesion --n-plan-pareja 400
python agentes_b.py --model ~/models/qwen2.5-7b.gguf --tag qwen2.5-7b   # ~15 min CPU
```

Formato CSV: `a`, `b` ∈ {0,1} (0 = a/b, 1 = a'/b'); `x`, `y` ∈ {+1, −1}, 0 = ensayo perdido. Convención S = E(a,b) − E(a,b') + E(a',b) + E(a',b').
