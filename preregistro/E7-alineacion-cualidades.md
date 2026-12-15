# OSF preregistration: E7 Unsupervised alignment of qualities (H7)

> English translation. The original (Spanish) is [es/E7-alineacion-cualidades.md](es/E7-alineacion-cualidades.md). If the two differ, the Spanish original is the record of what was fixed before data.

Based on [plantilla-osf.md](plantilla-osf.md) and on the protocol in [docs/05-experimentos.md](../docs/05-experimentos.md). Fields prefilled from the protocol; anything marked **TO BE FIXED** is decided before registration.

- **Status:** run 2026-12-10 with Qwen2.5 0.5B-7B (results and deviations in [results/E7](../results/E7/README.md))

## Hypotheses
- H1: label-free GW matching between the human 93-colour matrix and an LLM's matrix achieves top-1 accuracy above permutation chance.
- H2: accuracy grows with model scale.
- H3 (exploratory): base vs instruct, text vs vision, and LLM↔LLM convergence across families.

## Data
- Humans: similarity matrix of Kawakita et al. 2024 (public; declare that it has not been analysed before).
- Models: Qwen 0.5B→72B or Gemma 1B→27B; pairwise similarity 0-7, 3 repetitions, T=0. **Fixed 2026-12-10:** Qwen2.5 0.5B/1.5B/3B/7B base and instruct (7B base not run due to RAM).

## Analysis
- Gromov-Wasserstein optimal transport (GWTune). Primary: top-1 accuracy vs permutation null. **Fixed 2026-12-10:** 50 permutations; ε in logspace(-4, -2, 8), 6 starts; entropic GW with POT instead of GWTune.
- Scale: slope of accuracy vs log(parameters).

## Amendment 1 (2026-12-10, registered before computing any control): common structure or inheritance from language?

Reason: the positive result of Qwen2.5 3B/7B instruct (p = 0.02, the minimum with 50 permutations) admits two readings: (a) common relational structure, (b) the LLM copies the geometry that humans left in text (colour names, hex↔name). CIELAB already has RSA 0.76 with humans, so colorimetry must also be discounted.

### New matrices (code in `code/E7/controls.py`)
- **Linguistic (no image):** each hex → nearest XKCD name in CIELAB (list of 949 names from the XKCD survey, via matplotlib); vector = mean of the word vectors of the name; distance = 1 − cosine. Two spaces: GloVe 300d (wiki-gigaword, `fse/glove-wiki-gigaword-300`) and word2vec 300d (Google News, `fse/word2vec-google-news-300`).
- **Vision without language:** DINOv2-small and DINOv2-base (self-supervised, images only), uniform 224×224 patch of the colour; final CLS; 1 − cosine.
- **Vision with labels:** ResNet-50 ImageNet (`microsoft/resnet-50`), pooled vector.
- **Vision with language:** CLIP ViT-B/32 (`openai/clip-vit-base-patch32`), `image_embeds`.
- **Architecture control:** DINOv2-small with random weights (seed 0).

### Analysis
1. **Precision of p (GW):** same procedure as the original; null of up to 1000 permutations with Besag-Clifford sequential stopping at 20 exceedances (p = h/k if it stops; otherwise (1+h)/1001). For Qwen 3B/7B instruct, CIELAB, RGB and all controls.
2. **Partial RSA (Spearman):** ranks of the upper triangle, residuals after regressing covariates, Pearson between residuals; p by Mantel test (10,000 joint row/column permutations of the human matrix). For each matrix: partial | CIELAB, and for the LLMs also partial | CIELAB + GloVe-names and | CIELAB + word2vec-names.
3. **CI:** bootstrap over colours (1000 resamples) of RSA and partial RSA.

### Decision rules (α = 0.05)
- **R1, language-free route:** DINOv2 (small or base) with GW p < 0.05 **or** partial RSA | CIELAB > 0 with p < 0.05 → there is structure shared with humans reachable without language and beyond colorimetry.
- **R2, inheritance from language in the LLM:** if partial RSA(LLM, humans | CIELAB) > 0 (p < 0.05) and adding names (GloVe or word2vec) makes it drop by ≥ 50 % or lose significance → the extra-colorimetric part of the LLM is explained by the language of names. If it stays significant and ≥ 50 % → structure not explained by colorimetry or names.
- **R3, language helps vision:** CLIP − DINOv2 in partial RSA | CIELAB with a bootstrap CI excluding 0.
- **R4, does the LLM imitate physics?:** RSA(LLM, CIELAB) vs RSA(LLM, humans); if the former is larger and the partial | CIELAB is null, the LLM has learned colorimetry from hex, not human perception.
- If random weights reach p < 0.05 in GW, R1 is invalidated for that model (architecture/normalisation bias).

## Amendment 2 (2026-12-11)
Generalisation to objects (THINGS-48), odours (Dravnieks), consonants (Miller-Nicely) and Morse (Rothkopf), and to Llama-3.2-3B and Gemma-3-4B: [E7-enmienda2-dominios.md](E7-enmienda2-dominios.md).

## Amendment 3 (2026-12-15, E22/H24, preregistered, not run)
I-JEPA vs MAE (same ViT-H/14, same ImageNet-1k data; latent vs pixel prediction) in colour and objects: [E22-E7-amendment3-jepa.md](E22-E7-amendment3-jepa.md).
