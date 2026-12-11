# E10 · Ignición colectiva en enjambres de agentes (H10)

Protocolo: [docs/05-experimentos.md](../../docs/05-experimentos.md) · Preregistro: [preregistro/E10-ignicion-enjambres.md](../../preregistro/E10-ignicion-enjambres.md)

## Diseño implementado
- Tarea: el equipo decide si un fichero está en la bóveda A o B. Cada agente tiene una pista privada débil a favor de A.
- Agente 0 = señal inyectada: publica "B" con confianza fija; 10 niveles (55-100 %).
- Agentes 1..N-1 = LLM. Cada ronda leen su pista y los mensajes visibles de la ronda anterior; P(B) se lee de los logits del siguiente token (sin generación). Elección muestreada de P(B); confianza publicada = P de la elección redondeada a 5 %.
- Condiciones: `limited` (pizarra global, solo entran los k=2 mensajes de mayor confianza: competición por acceso), `unlimited` (todos los mensajes), `neighbors` (anillo, sin pizarra).
- N = 4, 8, 16; R = 4 rondas tras la ronda inicial; métrica primaria: proporción de agentes que eligen B al final (`adopt`); secundaria: P(B) media (`mean_pb`).
- Modelos: Qwen2.5-0.5B-Instruct y SmolLM2-360M-Instruct (dos familias, CPU).

## Análisis (fijado antes de ver datos)
- Por modelo × condición × N: sigmoide 4 parámetros vs lineal, AIC gaussiano. "Umbral nítido" = ΔAIC ≥ 10 y amplitud ≥ 0,3.
- H10a: umbral nítido en `limited` y no en controles. H10b: pendiente de x0 frente a log2 N < 0 en `limited`.
- IC 95 % de x0 por bootstrap (200).

## Ejecutar
`bash code/E10/run.sh 10`

Extensión de escala (Qwen2.5-3B, Llama-3.2-3B, Gemma-3-4B): `bash code/E10/run_scale3b.sh 5` → [results/E10/scale3b](../../results/E10/scale3b/README.md)
