# Resultados E7 · Alineación no supervisada de la geometría del color (H7)

Corrida 2026-12-10, CPU (4 núcleos), bfloat16. Datos humanos: Kawakita et al. 2024 (OSF 9xwr2), 426 participantes neurotípicos, 93 colores, matriz media 0-7 sin huecos (mín. 8 juicios por par; `code/E7/build_human.py`). Modelos: Qwen2.5 0,5B / 1,5B / 3B / 7B, base e instruct, disimilitud 0-7 por valor esperado de logits. GW entrópico (POT), ε en logspace(-4, -2, 8), 6 inicios; nulo: 50 permutaciones del triángulo superior (p mínimo = 1/51 = 0,02).

| Matriz | top-1 | top-5 | RSA (Spearman) | p perm |
|---|---|---|---|---|
| Humanos mitad A vs mitad B (control techo) | **76,3 %** | 98,9 % | 0,77 | 0,02 |
| CIELAB | 8,6 % | 43,0 % | 0,76 | 0,02 |
| RGB | 3,2 % | 26,9 % | 0,64 | 0,10 |
| Qwen2.5-0.5B base / instruct | 0 % / 2,2 % | 4,3 / 5,4 % | −0,03 / −0,02 | 1,0 / 0,29 |
| Qwen2.5-1.5B base / instruct | 1,1 % / 0 % | 7,5 / 5,4 % | −0,01 / 0,15 | 0,75 / 1,0 |
| Qwen2.5-3B base / instruct | 1,1 % / **15,1 %** | 2,2 / 54,8 % | 0,27 / 0,60 | 0,63 / **0,02** |
| Qwen2.5-7B instruct | **5,4 %** | 26,9 % | **0,70** | **0,02** |

Azar top-1 = 1/93 = 1,1 %. Referencia publicada (Kawakita 2024): GPT-4 91,4 %, GPT-3.5 11,8 %, CIELAB 4,3 %.

## Lectura
- **H1 (alineación > azar):** sí para 3B instruct y 7B instruct (p = 0,02, el mínimo con 50 permutaciones); no para ≤ 1,5B ni para 3B base.
- **H2 (escala):** RSA crece de forma monótona con el tamaño (rho = 1,0 en instruct y base; pendiente 0,68 por década en instruct). Top-1 no es monótono: 3B instruct (15 %) supera a 7B instruct (5 %) aunque 7B tiene más RSA. La GW de top-1 es sensible a la estructura fina; la geometría global ya está, el emparejamiento uno a uno todavía no.
- **H3 (exploratoria):** instruct > base a igual tamaño (3B: 0,60 vs 0,27 RSA). 7B instruct queda cerca de CIELAB en RSA (0,70 vs 0,76) pero lejos del techo humano (76 % top-1) y de GPT-4 (91 %).
- Conclusión: hay estructura relacional compartida con humanos que emerge con escala entre 1,5B y 3B, sin llegar al nivel de los modelos grandes cerrados. Consistente con H7, a escala pequeña.

## Desviaciones declaradas
- Una sola lectura determinista (valor esperado de logits) en vez de 3 repeticiones a T=0.
- 1,5B, 3B y 7B: solo orden (a, b) con a < b (`--one-order`), por coste en CPU; 0,5B con ambos órdenes promediados.
- 7B base no corrido: 15 GB en bf16 no caben en 16 GB de RAM con margen (~4 h estimadas).
- Nº de permutaciones (50) y rejilla de ε fijados durante la corrida, después de ver RSA de 0,5B-1,5B y antes de ver GW de cualquier modelo.
- Control humano: mitad A (participantes pares) como referencia, mitad B como objetivo; 4 pares sin juicios en alguna mitad rellenados con la media global.

## Enmienda 1
Controles de lenguaje y visión, RSA parcial y GW con 1000 permutaciones: [enmienda1/README.md](enmienda1/README.md).

## Enmienda 2
Generalización a objetos, olores, Morse y consonantes con 5 modelos: [enmienda2/README.md](enmienda2/README.md).

## Ficheros
`results.csv`, `scaling.txt`, `matrices/*.npy` (simétrica y `_asym`).
