# OSF preregistration: E10 Collective ignition in agent swarms (H10)

> English translation. The original (Spanish) is [es/E10-ignicion-colectiva.md](es/E10-ignicion-colectiva.md). The version used for the run is [E10-ignicion-enjambres.md](E10-ignicion-enjambres.md).

Based on [plantilla-osf.md](plantilla-osf.md) and on [docs/05-experimentos.md](../docs/05-experimentos.md).

- **Status:** draft, superseded before the run by [E10-ignicion-enjambres.md](E10-ignicion-enjambres.md), the version used for the run. E10 was run 2026-12-10, with a scale extension on 2026-12-11 (Qwen2.5-3B, Llama-3.2-3B, Gemma-3-4B). Results: [results/E10](../results/E10/README.md).

## Hypotheses
- H10a: with a limited-capacity board, adoption of an injected signal follows a sigmoid (ΔAIC ≥ 10 against linear).
- H10b: the threshold drops as N grows (4, 8, 16).

## Design
- Signal strength at 10 levels; fixed R rounds; controls with no board and with an unlimited board.
- ≥2 model families.

## Analysis
- Sigmoid vs linear fit per condition; threshold~N slope.
- **TO BE FIXED:** models, k, R, repetitions per level.
