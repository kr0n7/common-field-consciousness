# E7 results · Unsupervised alignment of colour geometry (H7)

Run 2026-12-10, CPU (4 cores), bfloat16. Human data: Kawakita et al. 2024 (OSF 9xwr2), 426 neurotypical participants, 93 colours, mean 0-7 matrix without gaps (min. 8 judgements per pair; `code/E7/build_human.py`). Models: Qwen2.5 0.5B / 1.5B / 3B / 7B, base and instruct, 0-7 dissimilarity by expected value of logits. Entropic GW (POT), ε in logspace(-4, -2, 8), 6 starts; null: 50 permutations of the upper triangle (minimum p = 1/51 = 0.02).

| Matrix | top-1 | top-5 | RSA (Spearman) | p perm |
|---|---|---|---|---|
| Humans half A vs half B (ceiling control) | **76.3 %** | 98.9 % | 0.77 | 0.02 |
| CIELAB | 8.6 % | 43.0 % | 0.76 | 0.02 |
| RGB | 3.2 % | 26.9 % | 0.64 | 0.10 |
| Qwen2.5-0.5B base / instruct | 0 % / 2.2 % | 4.3 / 5.4 % | −0.03 / −0.02 | 1.0 / 0.29 |
| Qwen2.5-1.5B base / instruct | 1.1 % / 0 % | 7.5 / 5.4 % | −0.01 / 0.15 | 0.75 / 1.0 |
| Qwen2.5-3B base / instruct | 1.1 % / **15.1 %** | 2.2 / 54.8 % | 0.27 / 0.60 | 0.63 / **0.02** |
| Qwen2.5-7B instruct | **5.4 %** | 26.9 % | **0.70** | **0.02** |

Chance top-1 = 1/93 = 1.1 %. Published reference (Kawakita 2024): GPT-4 91.4 %, GPT-3.5 11.8 %, CIELAB 4.3 %.

## Reading

> Interpretation: AI draft, not signed ([Framework](../../docs/02-marco-de-trabajo.md) rule 13). Applies to this README and its amendments until a human sign-off (name or handle, date) is added here.
- **H1 (alignment > chance):** yes for 3B instruct and 7B instruct (p = 0.02, the minimum with 50 permutations); no for ≤ 1.5B or for 3B base.
- **H2 (scale):** RSA grows monotonically with size (rho = 1.0 in instruct and base; slope 0.68 per decade in instruct). Top-1 is not monotonic: 3B instruct (15 %) beats 7B instruct (5 %) even though 7B has higher RSA. Top-1 GW is sensitive to fine structure; the global geometry is already there, one-to-one matching not yet.
- **H3 (exploratory):** instruct > base at equal size (3B: 0.60 vs 0.27 RSA). 7B instruct is close to CIELAB in RSA (0.70 vs 0.76) but far from the human ceiling (76 % top-1) and from GPT-4 (91 %).
- Conclusion: there is relational structure shared with humans that emerges with scale between 1.5B and 3B, without reaching the level of large closed models. Consistent with H7, at small scale.

## Declared deviations
- A single deterministic readout (expected value of logits) instead of 3 repetitions at T=0.
- 1.5B, 3B and 7B: only order (a, b) with a < b (`--one-order`), due to CPU cost; 0.5B with both orders averaged.
- 7B base not run: 15 GB in bf16 does not fit in 16 GB of RAM with margin (~4 h estimated).
- Number of permutations (50) and ε grid fixed during the run, after seeing RSA for 0.5B-1.5B and before seeing GW for any model.
- Human control: half A (even-numbered participants) as reference, half B as target; 4 pairs without judgements in one half filled with the global mean.

## Amendment 1
Language and vision controls, partial RSA and GW with 1000 permutations: [enmienda1/README.md](enmienda1/README.md).

## Amendment 2
Generalisation to objects, odours, Morse and consonants with 5 models: [enmienda2/README.md](enmienda2/README.md).

## Publication
Preprint (Zenodo, 2026-12-14, CC BY 4.0): "Shared relational geometry between human and machine quality spaces: label-free alignment, language-free controls, and cross-domain generalisation". DOI [10.5281/zenodo.25212149](https://doi.org/10.5281/zenodo.25212149). It reports this folder, [amendment 1](enmienda1/README.md) and [amendment 2](enmienda2/README.md); every number in it was checked against `results.csv`, `enmienda1/*.csv` and `enmienda2/*.csv` on 2026-12-14.

Notes on the preprint:
- CIELAB 8.6 % here vs 4.3 % in Kawakita et al. 2024: the preprint (section 3.1) documents that their LAB matrix used the CIEDE2000 colour difference, while `code/E7/colorspace.py` (`dist_matrix`) uses Euclidean distance in CIELAB, and that the GW search grids differ. That contribution has not been isolated by recomputing a CIEDE2000 matrix in this pipeline.
- Rule D4 (amendment 2): the preprint says that Gemma-3-4B passes the partial-RSA criterion (D2) in objects and odours. Llama-3.2-3B also passes D2 in objects (partial RSA 0.15, Mantel p 0.0125; `enmienda2/rsa.csv`), as [enmienda2/README.md](enmienda2/README.md) states. This does not change D1, D3 or D4.

## Files
`results.csv`, `scaling.txt`, `matrices/*.npy` (symmetric and `_asym`).
