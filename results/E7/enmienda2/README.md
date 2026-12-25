# E7 · Amendment 2: generalisation to other domains (2026-12-11)

Preregistration: [E7-enmienda2-dominios.md](../../../preregistro/E7-enmienda2-dominios.md) (merged in PR 20 before running models; frozen original in [preregistro/es/](../../../preregistro/es/E7-enmienda2-dominios.md)). Code: [code/E7/dominios](../../../code/E7/dominios/). CPU 4 cores, bf16, expected value of 0-7 logits, order a<b. Entropic GW with sequential null (up to 1000 permutations, stopping at 20 exceedances); Spearman and partial RSA with Mantel (10,000).

## GW top-1 (label-free alignment)
| Domain (n, chance) | Qwen 1.5B | Qwen 3B | Qwen 7B | Llama 3B | Gemma 4B | Reference |
|---|---|---|---|---|---|---|
| THINGS objects (48, 2.1 %) | 0 % | 2.1 % | **12.5 % (p 0.002; Holm 0.01)** | 4.2 % | 2.1 % | GloVe/word2vec 0 % |
| Dravnieks odours (40, 2.5 %) | 0 % | 0 % | 0 % | 0 % | 7.5 % (p 0.13) | **Morgan 15 % (p 0.002)** |
| Rothkopf Morse (36, 2.8 %) | 0 % | 8.3 % (p 0.11) | 11.1 % (p 0.016; Holm 0.08) | 0 % | 0 % | Levenshtein 0 % |
| Miller-Nicely consonants (16, 6.3 %) | 0 % | 0 % | 12.5 % (p 0.22) | 0 % | 6.3 % | features 0 % |

Human ceiling for objects (half 1 vs half 2): top-1 100 %, RSA 0.90.

## RSA with humans (partial | domain reference)
| Domain | Qwen 1.5B | Qwen 3B | Qwen 7B | Llama 3B | Gemma 4B | Reference alone |
|---|---|---|---|---|---|---|
| Objects (| GloVe + word2vec) | 0.03 (0.06) | 0.36 (**0.32**) | 0.32 (**0.28**) | 0.18 (0.15*) | 0.31 (**0.26**) | 0.24 / 0.28 |
| Odours (| Morgan) | 0.20 (0.19*) | 0.25 (**0.23**) | 0.40 (**0.39**) | 0.15 (0.13 ns) | 0.28 (**0.24**) | 0.14 |
| Morse (| Levenshtein) | 0.07 (−0.17) | 0.55 (**0.36**) | 0.62 (**0.36**) | 0.00 (−0.25) | 0.33 (0.07 ns) | 0.60 |
| Consonants (| features) | −0.23 | −0.02 | −0.18 | 0.00 | −0.24 | 0.56 |

Bold: Mantel p ≤ 0.002; * p < 0.05; ns not significant. Full tables: `gw.csv`, `rsa.csv`.

## Preregistered rules
- **D1 (GW per domain, Holm):** only objects (Qwen 7B, Holm p 0.01). Morse stays at 0.08.
- **D2 (partial RSA > 0):** objects, odours and Morse yes (Qwen 3B/7B; Gemma in objects and odours; Llama only objects). Consonants no.
- **D3 (generalisation: ≥ 2 domains with D1 + D2 in the same model):** **not met** (1 of 4: objects with Qwen 7B).
- **D4 (families):** no non-Qwen model passes D1. Gemma 4B does pass D2 in objects and odours.

## Reading

> Interpretation: AI draft, not signed ([Framework](../../../docs/02-marco-de-trabajo.md) rule 13). Applies to this README and its amendments until a human sign-off (name or handle, date) is added here.
- The graded geometry (RSA) shared with humans appears in 3 of 4 new domains and survives each domain's physical or lexical reference; it grows with scale in odours (0.19 → 0.39) and Morse.
- Label-free one-to-one matching (GW) only emerges in colour (amendment 1) and objects, and only with Qwen 7B in objects: at this scale the fine structure is not enough to identify items outside colour.
- Odours: chemistry (Morgan) aligns by GW better than any LLM, although the LLMs capture more perceptual variance (RSA) than chemistry.
- Consonants: no LLM captures Miller-Nicely acoustic confusion (RSA ≤ 0); text does not carry that geometry at this scale.
- H7: the strong version (general one-to-one alignment) is not confirmed; the weak version (partial common relational geometry, beyond references) is, in 4 of 5 domains counting colour.

## Deviations
- Emotions were planned in the brief, but no public similarity matrix was accessible from the environment's network; left out.
- Pipeline test with Qwen2.5-0.5B on consonants before fixing the preregistration (excluded).
- Holm applied per domain over the 5 models, as preregistered; the human ceiling is only computed for objects.
