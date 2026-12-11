# E7 · Enmienda 2: generalización a otros dominios (2026-12-11)

Preregistro: [E7-enmienda2-dominios.md](../../../preregistro/E7-enmienda2-dominios.md) (fusionado en PR 20 antes de correr modelos). Código: [code/E7/dominios](../../../code/E7/dominios/). CPU 4 núcleos, bf16, valor esperado de logits 0-7, orden a<b. GW entrópico con nulo secuencial (hasta 1000 permutaciones, parada a 20 excedencias); RSA Spearman y parcial con Mantel (10 000).

## GW top-1 (alineación sin etiquetas)
| Dominio (n, azar) | Qwen 1,5B | Qwen 3B | Qwen 7B | Llama 3B | Gemma 4B | Referencia |
|---|---|---|---|---|---|---|
| Objetos THINGS (48, 2,1 %) | 0 % | 2,1 % | **12,5 % (p 0,002; Holm 0,01)** | 4,2 % | 2,1 % | GloVe/word2vec 0 % |
| Olores Dravnieks (40, 2,5 %) | 0 % | 0 % | 0 % | 0 % | 7,5 % (p 0,13) | **Morgan 15 % (p 0,002)** |
| Morse Rothkopf (36, 2,8 %) | 0 % | 8,3 % (p 0,11) | 11,1 % (p 0,016; Holm 0,08) | 0 % | 0 % | Levenshtein 0 % |
| Consonantes Miller-Nicely (16, 6,3 %) | 0 % | 0 % | 12,5 % (p 0,22) | 0 % | 6,3 % | rasgos 0 % |

Techo humano en objetos (mitad 1 vs mitad 2): top-1 100 %, RSA 0,90.

## RSA con humanos (parcial | referencia del dominio)
| Dominio | Qwen 1,5B | Qwen 3B | Qwen 7B | Llama 3B | Gemma 4B | Referencia sola |
|---|---|---|---|---|---|---|
| Objetos (| GloVe + word2vec) | 0,03 (0,06) | 0,36 (**0,32**) | 0,32 (**0,28**) | 0,18 (0,15*) | 0,31 (**0,26**) | 0,24 / 0,28 |
| Olores (| Morgan) | 0,20 (0,19*) | 0,25 (**0,23**) | 0,40 (**0,39**) | 0,15 (0,13 ns) | 0,28 (**0,24**) | 0,14 |
| Morse (| Levenshtein) | 0,07 (−0,17) | 0,55 (**0,36**) | 0,62 (**0,36**) | 0,00 (−0,25) | 0,33 (0,07 ns) | 0,60 |
| Consonantes (| rasgos) | −0,23 | −0,02 | −0,18 | 0,00 | −0,24 | 0,56 |

Negrita: p Mantel ≤ 0,002; * p < 0,05; ns no significativo. Tablas completas: `gw.csv`, `rsa.csv`.

## Reglas preregistradas
- **D1 (GW por dominio, Holm):** solo objetos (Qwen 7B, p Holm 0,01). Morse queda en 0,08.
- **D2 (RSA parcial > 0):** objetos, olores y Morse sí (Qwen 3B/7B; Gemma en objetos y olores; Llama solo objetos). Consonantes no.
- **D3 (generalización: ≥ 2 dominios con D1 + D2 en el mismo modelo):** **no se cumple** (1 de 4: objetos con Qwen 7B).
- **D4 (familias):** ningún modelo no-Qwen pasa D1. Gemma 4B sí pasa D2 en objetos y olores.

## Lectura
- La geometría gradual (RSA) compartida con humanos aparece en 3 de 4 dominios nuevos y sobrevive a la referencia física o léxica de cada uno; crece con escala en olores (0,19 → 0,39) y Morse.
- El emparejamiento uno a uno sin etiquetas (GW) solo sale en color (enmienda 1) y objetos, y solo con Qwen 7B en objetos: a esta escala la estructura fina no basta para identificar ítems fuera del color.
- Olores: la química (Morgan) alinea por GW mejor que cualquier LLM, aunque los LLM capturan más varianza perceptiva (RSA) que la química.
- Consonantes: ningún LLM capta la confusión acústica de Miller-Nicely (RSA ≤ 0); el texto no lleva esa geometría a esta escala.
- H7: la versión fuerte (alineación uno a uno general) no se confirma; la versión débil (geometría relacional parcial común, más allá de referencias) sí, en 4 de 5 dominios contando el color.

## Desviaciones
- Emociones previstas en el encargo, pero sin matriz pública de similitud accesible desde la red del entorno; fuera.
- Prueba de tubería con Qwen2.5-0.5B en consonantes antes de fijar el preregistro (excluida).
- Holm aplicado por dominio sobre los 5 modelos, como estaba preregistrado; el techo humano solo se calcula en objetos.
