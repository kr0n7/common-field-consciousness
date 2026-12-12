# Preregistration E7 · Amendment 2 (2026-12-11): does the human-LLM shared geometry generalise beyond colour?

> English translation. The frozen original (Spanish) is [es/E7-enmienda2-dominios.md](es/E7-enmienda2-dominios.md). If the two differ, the Spanish original is the record of what was fixed before data.

- **Status:** run 2026-12-11; results in [results/E7/enmienda2](../results/E7/enmienda2/README.md). D3 is not met (1 of 4 domains).

Registered before obtaining any model matrix in the new domains (only a pipeline test with Qwen2.5-0.5B on consonants, which is excluded from the analysis). Base: [E7-alineacion-cualidades.md](E7-alineacion-cualidades.md) (original and amendment 1).

## Reason
H7 is only positive in colour (Qwen2.5 3B/7B instruct, GW p 0.001-0.002; partial RSA | CIELAB + names 0.27-0.34). If H7 describes a common relational structure and not a peculiarity of colour, it should appear in other perceptual and conceptual domains, and in other model families.

## Domains and human data (public, not analysed before by this project)
| Domain | Source | n | Human matrix |
|---|---|---|---|
| Objects | Hebart et al. 2020 (THINGS), OSF z2784, `RDM48_triplet` | 48 | triplet dissimilarity, full matrix; `split1/2` halves for the ceiling |
| Odours | Dravnieks 1985 (pyrfume `dravnieks_1985`) | 40 | 1 − Pearson r between applicability profiles over 146 descriptors; high concentration; molecules with a trivial name (not IUPAC, CAS or SCHEMBL); 40 chosen with seed 0 out of 98 |
| Consonants (sound) | Miller and Nicely 1955 (CRAN `clue::Phonemes`, 6 flat-noise conditions aggregated) | 16 | 1 − S / max(off-diagonal S) |
| Morse (sound) | Rothkopf 1957 (CRAN `smacof::morse`, 598 subjects) | 36 | 1 − symmetric confusion (as is) |

Emotions: no public pairwise similarity matrix reachable from the environment's network was found; left out.
Code: `code/E7/dominios/build_domains.py`.

## Models (CPU, bf16, expected value of 0-7 logits, order a<b only)
Qwen2.5-1.5B-Instruct, Qwen2.5-3B-Instruct, Qwen2.5-7B-Instruct, Llama-3.2-3B-Instruct (unsloth mirror), Gemma-3-4B-it (unsloth mirror). Templates in `code/E7/dominios/ratings_dom.py` (item text: name of the object or odorant; syllable + example word; Morse pattern as "short/long", without the letter).

## Physical/formal references per domain (equivalent to CIELAB)
- Objects: cosine distance of GloVe 300d and word2vec 300d of the names.
- Odours: Tanimoto distance between Morgan fingerprints (radius 2, 2048 bits) of the structure (SMILES).
- Consonants: Hamming distance between Miller-Nicely features (voicing, nasality, frication, duration, place).
- Morse: Levenshtein distance between codes.

## Analysis (identical to amendment 1)
1. Entropic GW (POT), ε logspace(-4,-2,8), 6 starts; top-1 against a null from shuffling the upper triangle, up to 1000 permutations with Besag-Clifford stopping at 20 exceedances.
2. Spearman RSA and partial RSA | domain reference; p by Mantel (10,000 row/column permutations of the human matrix).
3. Human ceiling only for objects (halves).

## Decision rules (α = 0.05)
- **D1, alignment per domain:** a domain counts as positive if some model has GW top-1 p < 0.05 after Holm over the domain's 5 models.
- **D2, beyond the reference:** partial RSA (model, humans | reference) > 0 with Mantel p < 0.05.
- **D3, generalisation of H7:** H7 generalises if ≥ 2 of the 4 domains meet D1 and D2 in the same model. If 0 domains meet D1, the colour positive remains domain-specific and H7's credence drops.
- **D4, families:** H7 is not specific to a single family if at least one non-Qwen model meets D1 in some domain (including colour, if run).
- The references are analysed with the same procedure; if a reference beats all models in RSA, this is stated.
