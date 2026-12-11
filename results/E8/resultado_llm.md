# E8-A with real LLM instances (2026-12-10)

**Result: |S| = 0.38 (95 % CI −0.46 to −0.30), far below 2. CHSH game: 45.2 % wins (local bound 75 %), p = 1.0. Clean audit. Compatible with a local model.**

## Setup
- Model: `qwen2.5:1.5b` (GGUF Q4_K_M from `Qwen/Qwen2.5-1.5B-Instruct-GGUF`, sha256 in [../modelos_sha256.txt](../modelos_sha256.txt)), CPU, served by `llama-cpp-python` 0.3.38 with an Ollama-compatible API ([code/ollama_shim.py](../../code/ollama_shim.py)); ollama.com was not reachable from the environment.
- Two instances = two independent processes (ports 11434 and 11435), no state between calls (`reset()` per request), sampling seed per side and trial, T = 1, top_k 40, top_p 0.9, repeat_penalty 1.1 (Ollama default values).
- Settings from two independent RNGs; 10,000 trials (2,524 / 2,533 / 2,470 / 2,473 per combination).
- Questions fixed by the pilot with the closed rule (k = 40 per candidate, [piloto.json](piloto.json)): A0 left/right, B0 sun/moon, A1 tea/coffee, B1 yes/no ([preguntas_fijadas.json](preguntas_fijadas.json)).

## Data
| | E(x·y) | E(x)·E(y) |
|---|---|---|
| a, b | −0.031 | −0.040 |
| a, b' | 0.113 | 0.115 |
| a', b | 0.074 | 0.095 |
| a', b' | −0.312 | −0.273 |

- S = −0.382, SE 0.039, z against 2 = −60; BF10 = 0.003 (in favour of H0).
- The correlations ≈ product of marginals: what is there is each side's response bias, not dependence between sides.
- Audit: no-signalling p_Bonf = 0.50; uniform and independent settings p_Bonf = 0.76; losses 0 %; trials = plan.

Files: [ensayos_llm.csv](ensayos_llm.csv) (with raw text from each side), [chsh_llm.json](chsh_llm.json). Reproduce: `bash code/run_llamacpp.sh 10000`.

## Reading
Phase A fulfils its role as a control: two copies of the same model, same origin and same prompt except for the question, with no channel, do not exceed the classical bound or come close to it. The real pipeline (not just the simulated one) is validated for E8-B.
