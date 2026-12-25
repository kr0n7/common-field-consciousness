# E7 · Amendment 1: common structure or inheritance from language?

Preregistration: [amendment 1](../../../preregistro/E7-alineacion-cualidades.md#amendment-1-2026-12-10-registered-before-computing-any-control-common-structure-or-inheritance-from-language) (commit b9b41c4, pushed before computing any control; frozen original in [preregistro/es/](../../../preregistro/es/E7-alineacion-cualidades.md)). Code: `code/E7/controls.py`, `controls_analysis.py`, `explor_rsa.py`. Matrices: `results/E7/controls/`.

New matrices: nearest XKCD names (87 distinct for 93 colours) → GloVe 300d and word2vec 300d; DINOv2-small/base (images only, self-supervised); ResNet-50 (ImageNet labels); CLIP ViT-B/32 (image trained with text); DINOv2-small with random weights.

## 1. RSA with humans and partial RSA (Spearman; Mantel p with 10,000 permutations, all p ≤ 0.0001 unless stated; 95 % CI bootstrap over colours)

| Matrix | RSA | partial \| CIELAB | partial \| CIELAB + names (GloVe / w2v) | RSA with CIELAB |
|---|---|---|---|---|
| CIELAB | 0.76 [0.72, 0.79] | — | — | 1 |
| RGB | 0.64 | 0.22 [0.11, 0.33] | — | — |
| GloVe names | 0.07 (p 0.006) | 0.07 (p 0.011; CI crosses 0) | — | 0.04 |
| word2vec names | 0.07 (p 0.006) | 0.09 (p 0.002) | — | 0.02 |
| CLIP (vision + language) | 0.45 | 0.23 [0.12, 0.33] | 0.22 / 0.21 | 0.42 |
| DINOv2-small (no language) | 0.56 | **0.40** [0.31, 0.47] | 0.39 / 0.39 | 0.44 |
| DINOv2-base (no language) | 0.51 | **0.36** [0.27, 0.45] | 0.35 / 0.35 | 0.39 |
| DINOv2-small random | 0.59 | 0.25 [0.17, 0.33] | 0.25 / 0.25 | 0.61 |
| ResNet-50 (labels) | 0.38 | 0.15 [0.03, 0.26] | 0.15 / 0.14 | 0.39 |
| Qwen2.5-3B instruct | 0.60 | **0.33** [0.20, 0.45] | 0.33 / 0.33 | 0.55 |
| Qwen2.5-7B instruct | 0.70 | **0.34** [0.24, 0.43] | 0.33 / 0.33 | 0.72 |

R3 (CLIP − DINOv2 in partial \| CIELAB, paired bootstrap): −0.17 [−0.25, −0.08] against small; −0.13 [−0.23, −0.03] against base.

### Exploratory (not preregistered; `rsa_parcial_exploratorio.csv`)
The partial \| CIELAB turned out to be not very specific: RGB and the random network also exceed it. We additionally control for RGB and random DINOv2 (trivial pixel geometry):

| Matrix | \| CIELAB+RGB+random | + GloVe + w2v | + trained DINOv2 s/b |
|---|---|---|---|
| DINOv2-small | 0.35 [0.26, 0.43] | 0.34 | — |
| DINOv2-base | 0.28 [0.19, 0.37] | 0.28 | — |
| CLIP | 0.20 [0.12, 0.29] | 0.19 | — |
| ResNet-50 | 0.13 [0.02, 0.23] | 0.12 | — |
| Qwen 3B instruct | 0.31 [0.19, 0.41] | 0.31 | 0.29 [0.18, 0.40] |
| Qwen 7B instruct | 0.33 [0.24, 0.41] | 0.32 | 0.27 [0.19, 0.36] |

## 2. GW with a null of up to 1000 permutations (Besag-Clifford, stopping at 20 exceedances)

| Matrix | top-1 | top-5 | permutations | p |
|---|---|---|---|---|
| CIELAB | 8.6 % | 43.0 % | 1000 (0 exceedances) | **0.001** |
| Qwen2.5-3B instruct | 15.1 % | 54.8 % | 1000 (0) | **0.001** |
| Qwen2.5-7B instruct | 5.4 % | 26.9 % | 1000 (1) | **0.002** |
| CLIP ViT-B/32 | 9.7 % | 22.6 % | 100 (0) | **0.0099** |
| GloVe (color names) | 4.3 % | 6.5 % | 100 (2) | **0.030** |
| DINOv2-small | 3.2 % | 3.2 % | 100 (5) | 0.059 |
| DINOv2-small, random weights | 3.2 % | 20.4 % | 100 (6) | 0.069 |
| RGB | 3.2 % | 26.9 % | 100 (7) | 0.079 |
| DINOv2-base | 3.2 % | 3.2 % | 100 (8) | 0.089 |
| word2vec (color names) | 1.1 % | 9.7 % | 37 (20) | 0.54 |
| ResNet-50 | 1.1 % | 6.5 % | 28 (20) | 0.71 |

Chance top-1 = 1.1 %. Controls: see addendum below. The null takes ~1.5 h per aligned matrix on 4 CPUs; `gw_1000.csv` is updated when each one finishes (resumable: `null_<matrix>.npy`).

### Addendum 2026-12-11: GW for the control matrices
Run with the same sequential procedure but capped at **100 permutations** instead of 1000 (deviation: ~25 min per matrix on 4 CPUs even with one BLAS thread per worker; the cap keeps the minimum attainable p at 0.0099, below α = 0.05, so the decision rules are unaffected; p values near 0.05 are less precise).

- **R1 (language-free route) by GW: not met.** DINOv2-small/base reach top-1 3.2 % (p 0.06 / 0.09), the same as their random-weight version (p 0.07) and RGB (p 0.08). R1 still holds by partial RSA (section 1), but not by one-to-one alignment.
- **CLIP aligns (top-1 9.7 %, p 0.0099)**, above DINOv2, CIELAB (8.6 %) and Qwen 7B (5.4 %); only Qwen 3B is higher (15.1 %). This reverses R3 at the GW level: by RSA, CLIP is less human than DINOv2 beyond CIELAB, but its fine structure supports item matching better. Language-trained vision matches human items better; language-free vision shares graded structure but not item identity.
- **Color-name embeddings:** GloVe reaches p 0.03 (top-1 4.3 %), word2vec is null. Name co-occurrence carries a weak item-level signal, far below Qwen 3B.
- Overall: one-to-one alignment above chance is found in CIELAB, Qwen 3B/7B, CLIP and GloVe; not in self-supervised vision, ImageNet ResNet or pixel space.

## Preregistered decisions

> Interpretation: AI draft, not signed ([Framework](../../../docs/02-marco-de-trabajo.md) rule 13). Applies to this README and its amendments until a human sign-off (name or handle, date) is added here.
- **R1, language-free route: YES (by RSA).** DINOv2 small/base, without any language, share with humans structure that CIELAB does not explain (0.40 / 0.36). It holds when additionally controlling for RGB and for the same network with random weights (0.35 / 0.28, exploratory). The random network also exceeds CIELAB (0.25): part of the signal is pixel geometry, but visual training adds +0.10-0.15. DINOv2 GW pending.
- **R2, inheritance from the language of names in the LLM: NO.** Adding GloVe or word2vec of names lowers Qwen's partial by < 2 % (0.33 → 0.33). The extra-colorimetric part of the LLM does not come from colour-name co-occurrence. And 0.27-0.29 remains even when controlling for trained DINOv2: Qwen and DINOv2 capture different parts of the human structure.
- **R3, language helps vision: NO, the opposite.** CLIP (image trained with text) is less human than DINOv2 beyond CIELAB (−0.13 to −0.17, CI excludes 0).
- **R4, does the LLM only imitate physics?: NO.** Qwen 7B resembles CIELAB (0.72) more than humans (0.70), but keeps 0.34 partial with humans; it is not just colorimetry learned from hex.
- **Joint reading:** the human-machine common part is not explained by colorimetry, by pixels or by the language of names; it appears both in a text-only model and in a vision-only model. It supports "common structure" over "inheritance of names". It does not rule out that the LLM learned it from human descriptions of colours in text (see Limits).

## Limits
- The linguistic control only covers the language of colour **names** (word co-occurrence). A text-only LLM may have learned hex → appearance from text written by humans; that broad inheritance cannot be separated with text LLMs. The test that separates it is language-free vision (DINOv2).
- The hex → name assignment uses CIELAB; 87 names for 93 colours.
- Uniform 224×224 patches without context; a single vector per colour (CLS / pooled).
