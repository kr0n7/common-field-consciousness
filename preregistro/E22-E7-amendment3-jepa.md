# Preregistration E22 · E7 amendment 3 (2026-12-15): does latent prediction of the world give a more human relational geometry than pixel reconstruction? (H24)

- **Status:** preregistered 2026-12-15. **Run 2026-12-24: H24 supported by J1** (Δ partial RSA I-JEPA − MAE: colour +0.4082 [0.2732, 0.5505]; objects +0.2581 [0.1063, 0.3959]; `ijepa_h` passes J3 in both domains, `mae_h` fails J3 in both at the preregistered readout). J2 positive only via MAE in colour. The run was executed after the explicit go from the human contributor that this preregistration required. See [results/E22](../results/E22/README.md).
- **Line:** B (AI and other minds vs human minds). Sub-line of E7 (H7); it does not open a new active line.
- **Base:** [E7-alineacion-cualidades.md](E7-alineacion-cualidades.md) (original and amendment 1) and [E7-enmienda2-dominios.md](E7-enmienda2-dominios.md). Same human data, same analysis code paths.

## Reason
E7 left one open question. Language-free self-supervised vision (DINOv2 small/base) shares graded structure with humans beyond colorimetry, pixels and a random network (partial RSA 0.28-0.40), but it does not align item to item by Gromov-Wasserstein (top-1 3.2 %, p 0.06-0.09, the same as its random-weight version). CLIP (vision trained with text) and Qwen2.5 3B/7B do align. So far nothing separates what in a language-free vision model produces the shared geometry: the training objective, the data, or the architecture.

Joint-embedding predictive architectures (JEPA) predict the representation of hidden parts of the input in latent space, with no language, no labels and no pixel reconstruction. Masked autoencoders (MAE) predict the hidden pixels. Two public checkpoints share architecture (ViT-H/14, 32 layers, width 1280, 224 px) and pretraining data (ImageNet-1k, no labels) and differ only in that objective. This gives a one-factor contrast.

## Hypothesis
- **H24:** a vision model trained to predict the world in latent space (I-JEPA) has a relational geometry closer to the human one than the same architecture trained on the same images to reconstruct pixels (MAE), beyond each domain's physical or lexical reference and beyond the untrained architecture.
- Prior credence (AI): 45-55 %. Reason: latent objectives discard pixel detail that humans also ignore, but MAE features are known to be less linearly semantic only before fine-tuning, and the colour domain may favour pixel-level models.

## Models (Hugging Face, open, not gated; weights hashed at download)
| Id | Checkpoint | Role |
|---|---|---|
| `ijepa_h` | `facebook/ijepa_vith14_1k` | latent prediction, ViT-H/14, ImageNet-1k |
| `mae_h` | `facebook/vit-mae-huge` | pixel reconstruction, ViT-H/14, ImageNet-1k |
| `vith_random` | ViT-H/14 with the `ijepa_vith14_1k` config, random weights, seed 0 | architecture control |
| `ijepa_g` | `facebook/ijepa_vitg16_22k` | exploratory: more data (ImageNet-22k) and larger model |
| `vitg_random` | ViT-g/16 with the `ijepa_vitg16_22k` config, random weights, seed 0 | architecture control for `ijepa_g` |

Already computed and reused as is (not re-run): CIELAB, RGB, GloVe, word2vec, DINOv2 small/base and random, CLIP, Qwen2.5 3B/7B instruct (colour); GloVe, word2vec, Qwen 3B/7B, Llama-3.2-3B, Gemma-3-4B (objects).

## Representation (fixed before data)
- Final layer output as returned by the Hugging Face model (`last_hidden_state`), **mean over patch tokens**; the MAE CLS token is excluded so that both models are read the same way. MAE is run with `mask_ratio = 0` (no masking at inference).
- Each model's own image processor (resize and normalisation) is used.
- Dissimilarity: 1 − cosine between item vectors.
- Exploratory only: every layer (layer curve of partial RSA), and MAE CLS token.

## Domains and stimuli
| Domain | Human matrix | Stimuli | n |
|---|---|---|---|
| Colour | Kawakita et al. 2024 (as in E7) | uniform 224 × 224 patch of each colour (same as amendment 1, `code/E7/controls.py`) | 93 |
| Objects | Hebart et al. 2020 `RDM48_triplet` (as in amendment 2) | the THINGS image of each concept used in the original study: `variables/im.mat` of OSF z2784 (150 × 150 px, one image per concept); concepts mapped with the authors' own rule (`intersect(words48, words, 'stable')`, first occurrence: `camera` → camera1, `file` → file1) | 48 |

Using the original stimuli shown to participants avoids a stimulus mismatch. The THINGSplus CC0 image set is not used in the confirmatory analysis.

## Analysis (same procedures as amendments 1 and 2)
1. **Spearman RSA and partial RSA** with humans; p by Mantel test (10,000 joint row/column permutations of the human matrix); 95 % CI by bootstrap over items (1,000 resamples).
   - Covariates, colour: CIELAB + RGB + `vith_random` (for `ijepa_g`: + `vitg_random` instead).
   - Covariates, objects: GloVe + word2vec + `vith_random` (for `ijepa_g`: + `vitg_random`).
2. **Primary contrast:** Δ = partial RSA(`ijepa_h`) − partial RSA(`mae_h`), same covariate set, paired bootstrap over items (1,000 resamples), 95 % CI. One test per domain.
3. **Entropic GW** (POT), ε in logspace(-4, -2, 8), 6 starts; top-1 against a null from shuffling the upper triangle, Besag-Clifford sequential stopping at 20 exceedances, up to 1,000 permutations for `ijepa_h` and `mae_h`, up to 100 for the rest (minimum p 0.0099). Holm over the confirmatory models in each domain (`ijepa_h`, `mae_h`).
4. Descriptive: partial RSA of `ijepa_h` next to DINOv2, CLIP and Qwen 7B with the same covariates.

## Decision rules (α = 0.05)
- **J1 (H24, objective):** H24 is supported if Δ > 0 with a CI excluding 0 in at least one domain and Δ is not below 0 with a CI excluding 0 in the other. Refuted if Δ < 0 with a CI excluding 0 in at least one domain and not > 0 in the other. Otherwise (both CIs include 0, or opposite signs) the objective makes no detectable difference at n = 48/93: H24 not supported.
- **J2 (language-free item alignment):** if `ijepa_h` reaches GW top-1 Holm p < 0.05 in a domain, it is the first language-free model in E7 to align item to item; reported as a result for H7. If only `mae_h` reaches it, the same is reported for MAE.
- **J3 (beyond the architecture):** partial RSA > 0 with Mantel p < 0.05 for each model; a model that fails J3 cannot support J1.
- **J4 (exploratory, data and scale):** `ijepa_g` vs `ijepa_h`, paired bootstrap; no decision.
- **Credences:** H24 moves only by J1. H7 moves only if J2 is positive (language-free alignment found) or if every language-free model, including `ijepa_h` and `ijepa_g`, fails J3 in objects.

## Identifiability (framework rule 9)
- What varies between `ijepa_h` and `mae_h`: only the training objective (latent vs pixel prediction). Same architecture, same resolution, same patch size, same ImageNet-1k images, no labels, no text. Readout fixed identically for both.
- `vith_random` absorbs what the untrained ViT-H geometry gives on its own (pixel statistics through the architecture).
- What the design cannot separate: details of each recipe beyond the objective (masking strategy, augmentations, training length, EMA target in I-JEPA). The conclusion is "the I-JEPA recipe vs the MAE recipe", the closest available pair, not the objective in isolation.
- Readout risk: mean pooling may favour one model. The exploratory layer curve and MAE CLS readout are reported so that a J1 result driven only by the readout is visible.
- Colour risk: uniform patches are far from ImageNet statistics; a colour result is weaker evidence than an object result. This is stated in the reading whatever the outcome.

## Stopping rule (framework rule 12)
- **Closes the sub-line:** J1 not supported in both domains and J2 negative for `ijepa_h` and `ijepa_g`.
- **Reopens it:** release of models trained by latent prediction on physical-ray correspondences (for example 360°-JEPA weights, if published) or a public human similarity matrix for videos (to test V-JEPA 2 as a world model).

## Exploratory addition fixed in advance
If 360°-JEPA (Zhang et al. 2026, "Latent Prediction Is All You Need") publishes code and weights before this amendment is run, the adapted checkpoint and its unadapted base backbone are added as an exploratory pair with the same readout and covariates. They do not enter J1-J3.

## Cost
CPU only (4 cores, 16 GB). Five forward passes over 93 + 48 images plus the GW nulls; estimated under one day, dominated by the 1,000-permutation nulls.

## Declared before data
- The THINGS stimuli (`im.mat`) and the THINGSplus file list were downloaded to check that stimuli exist for all 48 concepts; no model has been run on them.
- Model configs (`config.json`) were read to confirm that `ijepa_vith14_1k` and `vit-mae-huge` share architecture; no weights were loaded.
