# E22 · E7 amendment 3: latent prediction vs pixel reconstruction (H24)

Preregistration: [preregistro/E22-E7-amendment3-jepa.md](../../../preregistro/E22-E7-amendment3-jepa.md)
Code: [code/E22](../../../code/E22/) · Run: 2026-12-24, after the explicit go from the human contributor that the preregistration required.
Question: does a vision model trained to predict the world in latent space (I-JEPA) have a relational geometry closer to the human one than the same architecture trained on the same images to reconstruct pixels (MAE), beyond each domain's physical or lexical reference and beyond the untrained architecture?

## Environment

Windows 11 Pro, Intel Core i7-14700K, NVIDIA GeForce RTX 4060 Ti (16 GB, driver 610.88), 64 GB RAM.
Python 3.13.1; torch 2.14.1+cu126 (CUDA 12.6); transformers 5.27.1; POT 0.9.7.post1; scipy 1.18.1; numpy 2.5.5.
Inference in float32, batches of 8. Analysis reuses the E7 toolkit unchanged (`code/E7/gw_align.py`, `code/E7/controls_analysis.py`, `code/E7/colorspace.py`; Holm as in `code/E7/dominios/analyze_dom.py`) and the human and reference matrices already computed for E7 (Kawakita et al. 2024 colour, n = 93, `code/E7/data/humano.npy`; Hebart et al. 2020 objects, n = 48, `code/E7/dominios/data/objetos_humano.npy`). No E7 model was re-run.

## Checkpoints (SHA256 at download time; full table in `checkpoints_sha256.json`)

| Id | Checkpoint | Weights file | SHA256 | Bytes |
|---|---|---|---|---|
| `ijepa_h` | `facebook/ijepa_vith14_1k` | model.safetensors | ad6c1f6e318ace5633bea4496bc5c76248f6dc59c9a0d8a010cf31ed9dee2da8 | 2,523,108,984 |
| `mae_h` | `facebook/vit-mae-huge` | pytorch_model.bin | 89404c28ea8289eaf371f926b9b947738e58135c4e094c2402b033c794414a68 | 2,628,551,461 |
| `ijepa_g` | `facebook/ijepa_vitg16_22k` | model.safetensors | 1eb25fdbbcbac89bce19da8ba74f677b6388864af934e470799f71ca3433ff3e | 4,045,549,448 |
| THINGS stimuli | OSF z2784 `variables/im.mat` | im.mat | e779801eee7da1ea008a513f4746c5706cad9f390682dabf9457b3e34f481f27 | 105,708,298 |

Random controls (`vith_random`, `vitg_random`) were built from the corresponding checkpoint's config with seed 0, as preregistered.

## Deviations and implementation notes (declared before the results)

1. **Seeds.** The preregistration fixes counts (Mantel 10,000; bootstrap 1,000; GW h = 20) but not seeds. This run used `numpy.random.default_rng(22)` for Mantel/bootstrap and GW seeds 2201+ per matrix. Random-weight models used seed 0, as preregistered.
2. **J3 covariate set for the random controls themselves.** A matrix cannot be partialled out of itself, so for `vith_random` and `vitg_random` the partial RSA uses the domain's reference covariates only (colour: CIELAB + RGB; objects: GloVe + word2vec). Every other model uses the full preregistered set (references + the corresponding random control).
3. **Hash timing.** SHA256 values were computed immediately after download and before any model was loaded. The first download script stopped on a missing directory before writing `hashes.json` (the THINGS files had not yet been fetched); a fixup script (`code/E22/download_assets_fixup.py`) completed the THINGS download and hashed every file, all before first use.
4. **MAE loading.** `facebook/vit-mae-huge` was loaded with `AutoModel` (encoder only); the checkpoint's decoder weights are unused (reported as UNEXPECTED by the loader) and `mask_ratio` was set to 0, as preregistered. The readout is the encoder's `last_hidden_state`.
5. **Exploratory layer curve.** The per-layer curve uses the encoder `hidden_states` (before the final layer norm), so its last point is not identical to the confirmatory `last_hidden_state` readout; the difference is largest for MAE (see Exploratory). The confirmatory readout is used for J1–J4.
6. **360°-JEPA exploratory pair: not run.** The addition fixed in advance applied (code and weights were published on 2026-12-18, before this run), but it could not be executed: the unadapted base backbone `facebook/dinov3-vitl16-pretrain-lvd1689m` is gated (HTTP 401, no token available), and the alternative base (MTPano-140k) is distributed only as a 7 GB pickle training checkpoint whose loading was stopped by an execution-risk check on third-party pickled code; the adapted checkpoints are likewise raw `.pth` pickles from a third-party repository and were not loaded. The adapted files were downloaded and hashed (`checkpoints_sha256.json`) but never executed. This pair never entered J1–J3, per the preregistration.
7. **GW cost.** The `mae_h` colour null ran the full 1,000 permutations (its top-1 is above zero, so the Besag-Clifford rule did not stop early); that single null took about 80 minutes on 16 workers. All other sequential nulls stopped at 20 exceedances.

## Results

### Partial RSA with the preregistered covariate set (J3 gate) — `rsa_parcial.csv`

| Domain | Model | RSA | Partial RSA | Mantel p (partial) | Bootstrap 95 % CI |
|---|---|---|---|---|---|
| colour | ijepa_h | 0.7067 | **0.2982** | 0.0001 | [0.2006, 0.4055] |
| colour | mae_h | 0.5762 | −0.1101 | 1.0 | [−0.1956, −0.0071] |
| colour | vith_random | 0.5848 | 0.1563 | 0.0001 | [0.0353, 0.2709] |
| colour | ijepa_g | 0.6444 | 0.2286 | 0.0001 | [0.1411, 0.3268] |
| colour | vitg_random | 0.5949 | 0.1380 | 0.0001 | [0.0273, 0.2494] |
| objects | ijepa_h | 0.3166 | **0.3095** | 0.0001 | [0.1744, 0.4442] |
| objects | mae_h | 0.0647 | 0.0514 | 0.15268 | [−0.0554, 0.1664] |
| objects | vith_random | 0.0427 | 0.0539 | 0.11219 | [−0.0584, 0.1907] |
| objects | ijepa_g | 0.2725 | 0.2692 | 0.0001 | [0.1366, 0.3980] |
| objects | vitg_random | 0.0432 | 0.0531 | 0.10149 | [−0.0642, 0.1893] |

J3 (partial RSA > 0 with Mantel p < 0.05): `ijepa_h` passes in both domains; `ijepa_g` passes in both; `mae_h` fails in both (colour: the partial RSA is negative; objects: indistinguishable from zero); the random controls pass in colour and fail in objects.

### Primary contrast (J1) — `delta.csv`

Δ = partial RSA(`ijepa_h`) − partial RSA(`mae_h`), same covariate set, paired bootstrap over items (1,000 resamples):

| Domain | Δ | 95 % CI |
|---|---|---|
| colour | **+0.4082** | [0.2732, 0.5505] |
| objects | **+0.2581** | [0.1063, 0.3959] |

Δ > 0 with the CI excluding 0 in **both** domains, and Δ is not below 0 in either. **J1 is met: H24 is supported.** The winning model also passes its J3 gate in both domains. Part of the size of Δ is that MAE's patch-mean readout does not clear the architecture/reference bar at all (J3 fail in both domains); the contrast is therefore "the I-JEPA recipe vs the MAE recipe" at the preregistered readout, exactly the identifiability limit the preregistration declared.

### GW item-to-item alignment (J2) — `gw.csv`

Entropic GW, ε ∈ logspace(−4, −2, 8), 6 starts; Besag-Clifford null (h = 20), up to 1,000 permutations for the confirmatory pair, up to 100 for the rest; Holm over the confirmatory pair (`ijepa_h`, `mae_h`) per domain.

| Domain | Model | top-1 | top-5 | p | Holm p (confirmatory) |
|---|---|---|---|---|---|
| colour | ijepa_h | 0.0000 | 0.0000 | 1.0 | 1.0 |
| colour | mae_h | 0.0430 | 0.1398 | 0.01798 (1,000 perms, 17 exceedances) | **0.03596** |
| colour | vith_random | 0.0000 | 0.0000 | 1.0 | — |
| colour | ijepa_g | 0.0000 | 0.0000 | 1.0 | — |
| colour | vitg_random | 0.0000 | 0.0000 | 1.0 | — |
| objects | ijepa_h | 0.0417 | 0.1250 | 0.32787 | 0.65574 |
| objects | mae_h | 0.0000 | 0.1042 | 1.0 | 1.0 |
| objects | vith_random | 0.0208 | 0.1667 | 0.66667 | — |
| objects | ijepa_g | 0.0000 | 0.1458 | 1.0 | — |
| objects | vitg_random | 0.0417 | 0.2083 | 0.24691 | — |

J2: `ijepa_h` does not align item-to-item in either domain (colour top-1 = 0 %; objects 4.17 %, p = 0.33) — the DINOv2 pattern of graded shared geometry without item alignment extends to I-JEPA. `mae_h` **does** reach GW alignment in colour (top-1 4.30 %, Holm p = 0.036): per the preregistration's J2 rule this is reported for MAE as a result for H7 — the first language-free model in E7 to align item-to-item, in the colour domain. The preregistration's own colour-risk caveat applies with full force: uniform patches are far from ImageNet statistics, and a pixel-reconstruction model aligning on flat colour patches is the weakest-evidence case for item alignment; no alignment was found for MAE in objects.

### Exploratory (no decisions)

- **J4, data and scale** (`j4_exploratory.csv`): partial RSA(`ijepa_g`) − partial RSA(`ijepa_h`), paired bootstrap: colour −0.0696 [−0.1364, −0.0086]; objects −0.0403 [−0.1362, 0.0524]. More data and a larger model did not help; in colour the ViT-g model sits slightly below the ViT-H model.
- **Descriptive** (`descriptive.csv`): under the E22 covariate set, stored E7 matrices give partial RSA — colour: DINOv2-small 0.3402, DINOv2-base 0.2826, CLIP 0.2144, Qwen2.5-7B-instruct 0.3340, against `ijepa_h` 0.2982; objects: Qwen2.5-7B 0.2790, Qwen2.5-3B 0.3138, Llama-3.2-3B 0.1501, Gemma-3-4B 0.2605, against `ijepa_h` 0.3095. I-JEPA sits inside the pack of models that share graded geometry with humans, not above it.
- **Layer curve and MAE CLS readout** (`layer_curve.csv`): I-JEPA's partial RSA peaks mid-network (colour: layer 7, 0.3590; objects: layer 17, 0.2916) and its final hidden state is lower (see note 5). MAE's patch-mean curve peaks at layer 3 in colour (0.4481) and falls to −0.1101 at the confirmatory readout, while its **CLS-token readout** — exploratory, not the preregistered one — gives partial RSA 0.3057 (colour) and 0.1785 (objects). The readout risk named in the preregistration is real and large for MAE: at the CLS readout the J1 contrast would shrink substantially. J1 is scored at the preregistered patch-mean readout, as fixed before data; the CLS numbers are reported so that a result driven by the readout is visible, which is what the preregistration asked of them.

## Decision rules and credences

> Interpretation: AI draft, not signed ([Framework](../../docs/02-marco-de-trabajo.md) rule 13). Applies to this README and its amendments until a human sign-off (name or handle, date) is added here.

- **J1 (H24): supported** (Δ > 0, CI excluding 0, in both domains; `ijepa_h` passes J3 in both). H24's credence moves up from its prior of 45–55 %.
- **J2 (H7): positive via MAE in colour** (Holm p = 0.036), negative for I-JEPA in both domains and for every model in objects. H7's credence moves only by this rule: language-free item alignment was found, by the pixel-reconstruction model and only in the domain where the preregistration itself warns the evidence is weakest.
- **Stopping rule:** the sub-line closes only if J1 is not supported in both domains **and** J2 is negative for `ijepa_h` and `ijepa_g`. Neither condition holds (J1 is supported), so the sub-line does not close.
- Symmetric reach: a positive J1 shows that, at this readout and at n = 48/93, the latent-prediction recipe's geometry is closer to the human one than the pixel-reconstruction recipe's; it does not show that the objective in isolation (rather than the full recipe) is the cause, and it does not bear on any common field.

## Files

- `rsa_parcial.csv` — RSA and partial RSA per model and domain (J3).
- `delta.csv` — the J1 primary contrast per domain.
- `gw.csv` — GW top-1/top-5, sequential-null p, Holm p for the confirmatory pair (J2).
- `j4_exploratory.csv`, `descriptive.csv`, `layer_curve.csv` — exploratory outputs.
- `null_<domain>__<model>.npy` — GW null distributions (resumable checkpoints, as in E7).
- `checkpoints_sha256.json` — SHA256 and size of every downloaded file.
- `objects_words48.json` — the 48 THINGS concepts in matrix order.
