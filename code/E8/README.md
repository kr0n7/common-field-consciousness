# E8: CHSH between separated minds (H8)

Only requires Python ≥ 3.9 and numpy.

| File | What it does |
|---|---|
| `chsh.py` | Analysis: correlators, S, bootstrap CI, z against 2, BF10, CHSH game (binomial p, valid with memory), audit (no-signalling, settings, losses, S > 2√2) and verdict. CLI over a CSV `a,b,x,y`. |
| `simulate.py` | Simulated E8-A: 13 ground-truth models (local, quantum, leaks, biased RNG, superdeterminism, postselection) and power curve. Writes `results/E8/validacion.{md,json}`. |
| `llm_trials.py` | Trial plan, prompts and scoring for the run with two LLM instances. Includes a deterministic stub for a dry run. |
| `test_chsh.py` | Tests: `python test_chsh.py`. |
| `fase_b_sim.py` | E8-B without participants: 9 human models (bias, alternation, optimal pact, feedback, effect, leaks), lapses and power by pairs × trials. Writes `results/E8/faseB/`. |
| `humanos/cliente.html` | Offline one-side client for phase B: local setting (CSPRNG), no time limit, hash chain and final seal. |
| `humanos/ingesta.py` | Verifies each pair's files and seals, merges and analyses. Test: `python humanos/test_ingesta.py`. |
| `agentes_b.py` | Variant with LLM agents that know the game (no pact / with pact). Requires `llama-cpp-python` and a GGUF. |

```
cd code/E8
python test_chsh.py
python simulate.py --reps 1000          # ~1 min, fixed seed
python chsh.py ensayos.csv --n-plan 10000
python fase_b_sim.py --reps 500            # ~1.5 min
python humanos/ingesta.py carpeta_sesion --n-plan-pareja 400
python agentes_b.py --model ~/models/qwen2.5-7b.gguf --tag qwen2.5-7b   # ~15 min CPU
```

CSV format: `a`, `b` ∈ {0,1} (0 = a/b, 1 = a'/b'); `x`, `y` ∈ {+1, −1}, 0 = lost trial. Convention S = E(a,b) − E(a,b') + E(a',b) + E(a',b').

Note: `simulate.py` and `fase_b_sim.py` still print verdicts in Spanish; the translated tables are in `results/E8/`.
