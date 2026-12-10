# E8-A con instancias LLM reales (2026-12-10)

**Resultado: |S| = 0,38 (IC 95 % −0,46 a −0,30), muy por debajo de 2. Juego CHSH: 45,2 % de victorias (límite local 75 %), p = 1,0. Auditoría limpia. Compatible con modelo local.**

## Montaje
- Modelo: `qwen2.5:1.5b` (GGUF Q4_K_M de `Qwen/Qwen2.5-1.5B-Instruct-GGUF`, sha256 en [../modelos_sha256.txt](../modelos_sha256.txt)), CPU, servido por `llama-cpp-python` 0.3.38 con API compatible con Ollama ([code/ollama_shim.py](../../code/ollama_shim.py)); ollama.com no era accesible desde el entorno.
- Dos instancias = dos procesos independientes (puertos 11434 y 11435), sin estado entre llamadas (`reset()` por petición), semilla de muestreo por lado y ensayo, T = 1, top_k 40, top_p 0,9, repeat_penalty 1,1 (valores por defecto de Ollama).
- Ajustes de dos RNG independientes; 10.000 ensayos (2.524 / 2.533 / 2.470 / 2.473 por combinación).
- Preguntas fijadas por el piloto con la regla cerrada (k = 40 por candidato, [piloto.json](piloto.json)): A0 left/right, B0 sun/moon, A1 tea/coffee, B1 yes/no ([preguntas_fijadas.json](preguntas_fijadas.json)).

## Datos
| | E(x·y) | E(x)·E(y) |
|---|---|---|
| a, b | −0,031 | −0,040 |
| a, b' | 0,113 | 0,115 |
| a', b | 0,074 | 0,095 |
| a', b' | −0,312 | −0,273 |

- S = −0,382, SE 0,039, z frente a 2 = −60; BF10 = 0,003 (a favor de H0).
- Las correlaciones ≈ producto de marginales: lo que hay es sesgo de respuesta de cada lado, no dependencia entre lados.
- Auditoría: no-señalización p_Bonf = 0,50; ajustes uniformes e independientes p_Bonf = 0,76; pérdidas 0 %; ensayos = plan.

Ficheros: [ensayos_llm.csv](ensayos_llm.csv) (con texto crudo de cada lado), [chsh_llm.json](chsh_llm.json). Reproducir: `bash code/run_llamacpp.sh 10000`.

## Lectura
Fase A cumple su papel de control: dos copias del mismo modelo, mismo origen y mismo prompt salvo la pregunta, sin canal, no superan el límite clásico ni se acercan. El pipeline real (no solo el simulado) queda validado para E8-B.
