# Preregistro E7 · Enmienda 2 (2026-12-11): ¿la geometría compartida humanos-LLM se generaliza fuera del color?

- **Estado:** ejecutado 2026-12-11; resultados en [results/E7/enmienda2](../results/E7/enmienda2/README.md). D3 no se cumple (1 de 4 dominios).

Registrada antes de obtener ninguna matriz de modelo en los dominios nuevos (solo una prueba de tubería con Qwen2.5-0.5B en consonantes, que se excluye del análisis). Base: [E7-alineacion-cualidades.md](E7-alineacion-cualidades.md) (original y enmienda 1).

## Motivo
H7 solo tiene positivo en color (Qwen2.5 3B/7B instruct, GW p 0,001-0,002; RSA parcial | CIELAB + nombres 0,27-0,34). Si H7 describe una estructura relacional común y no una peculiaridad del color, debe aparecer en otros dominios perceptivos y conceptuales, y en otras familias de modelos.

## Dominios y datos humanos (públicos, no analizados antes por este proyecto)
| Dominio | Fuente | n | Matriz humana |
|---|---|---|---|
| Objetos | Hebart et al. 2020 (THINGS), OSF z2784, `RDM48_triplet` | 48 | disimilitud por tripletes, matriz completa; mitades `split1/2` para techo |
| Olores | Dravnieks 1985 (pyrfume `dravnieks_1985`) | 40 | 1 − r de Pearson entre perfiles de aplicabilidad de 146 descriptores; concentración alta; moléculas con nombre trivial (no IUPAC, CAS ni SCHEMBL); 40 elegidas con semilla 0 entre 98 |
| Consonantes (sonido) | Miller y Nicely 1955 (CRAN `clue::Phonemes`, 6 condiciones de ruido plano agregadas) | 16 | 1 − S / máx(S fuera de la diagonal) |
| Morse (sonido) | Rothkopf 1957 (CRAN `smacof::morse`, 598 sujetos) | 36 | 1 − confusión simétrica (tal cual) |

Emociones: no se encontró una matriz pública de similitud por pares accesible desde la red del entorno; queda fuera.
Código: `code/E7/dominios/build_domains.py`.

## Modelos (CPU, bf16, valor esperado de logits 0-7, solo orden a<b)
Qwen2.5-1.5B-Instruct, Qwen2.5-3B-Instruct, Qwen2.5-7B-Instruct, Llama-3.2-3B-Instruct (espejo unsloth), Gemma-3-4B-it (espejo unsloth). Plantillas en `code/E7/dominios/ratings_dom.py` (texto del ítem: nombre del objeto o del odorante; sílaba + palabra de ejemplo; patrón Morse como "short/long", sin la letra).

## Referencias físicas/formales por dominio (equivalente a CIELAB)
- Objetos: distancia coseno de GloVe 300d y word2vec 300d de los nombres.
- Olores: distancia de Tanimoto entre huellas Morgan (radio 2, 2048 bits) de la estructura (SMILES).
- Consonantes: distancia de Hamming entre rasgos de Miller-Nicely (sonoridad, nasalidad, fricación, duración, lugar).
- Morse: distancia de Levenshtein entre códigos.

## Análisis (idéntico a enmienda 1)
1. GW entrópico (POT), ε logspace(-4,-2,8), 6 inicios; top-1 frente a nulo por barajado del triángulo superior, hasta 1000 permutaciones con parada de Besag-Clifford a 20 excedencias.
2. RSA Spearman y RSA parcial | referencia del dominio; p por Mantel (10 000 permutaciones de filas/columnas de la matriz humana).
3. Techo humano solo en objetos (mitades).

## Reglas de decisión (α = 0,05)
- **D1, alineación por dominio:** un dominio cuenta como positivo si algún modelo tiene GW top-1 p < 0,05 tras Holm sobre los 5 modelos del dominio.
- **D2, más allá de la referencia:** RSA parcial (modelo, humanos | referencia) > 0 con p Mantel < 0,05.
- **D3, generalización de H7:** H7 se generaliza si ≥ 2 de los 4 dominios cumplen D1 y D2 en el mismo modelo. Si 0 dominios cumplen D1, el positivo del color queda como específico del dominio y H7 baja de credencia.
- **D4, familias:** H7 no es de una sola familia si al menos un modelo no-Qwen cumple D1 en algún dominio (incluido color, si se corre).
- Las referencias se analizan con el mismo procedimiento; si una referencia supera a todos los modelos en RSA, se dice.
