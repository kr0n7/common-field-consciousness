# Preregistration E24: shared geometry on novel artificial stimuli without shared language or culture (H26)

- **Status:** preregistered 2026-12-15, **not run**. No stimulus has been generated with the final seed; no model has been run.
- **Line:** B (AI and other minds vs human minds), cross-substrate pillar of the "geometry of experience" programme (issues #75, #74). Separate from Line A: a positive result supports representational convergence between different physical systems; it does not show that machines feel and does not require a common field.
- **Base:** E7 toolkit (`code/E7/gw_align.py`, RSA/partial RSA, entropic GW).

## 1. Question
E7's main confound is common origin: models trained on human text or human-curated images may inherit human geometry through words and culture. Can a system recover a perceptual structure it never received, directly or indirectly?

## 2. Hypothesis
- **H26:** on a universe of novel artificial visual stimuli (no names, no linguistic descriptions, no cultural referents), the relational geometry of (i) models trained only on these stimuli and (ii) pretrained vision models converges with each other **beyond the generator's own parameter geometry**, and (phase B) with human judgements.
- Prior credence (AI): 30-45 %.

## 3. Stimuli (fixed now)
- **Generator G1 (primary):** procedural 2D textures from a random 4-layer CPPN (compositional pattern-producing network), 256 latent seeds, 64 × 64 px greyscale, generated with NumPy seed 20261215. Items: 64 stimuli drawn by farthest-point sampling in G1's latent space.
- **Generator G2 (control, different family):** superpositions of 3-6 Gabor and radial-basis components with random parameters (same seed rule).
- **Generator G3 (control):** G1 latents passed through a random fixed nonlinear warp of the output image (elastic deformation, σ = 4 px), so that pixel statistics change and latent geometry is preserved.
- Stimuli, generator code and seeds are committed before any model is run (`code/E24/generate.py`).

## 4. Systems
| Id | System | Role |
|---|---|---|
| `own_ae` | small convolutional autoencoder trained only on 50,000 G1 samples (excluding the 64 test items), 3 seeds | trained only on the stimulus universe |
| `own_simclr` | same encoder, contrastive objective, 3 seeds | different objective |
| `dinov2_s` | `facebook/dinov2-small` | pretrained, language-free |
| `clip_b` | `openai/clip-vit-base-patch32` (image tower) | pretrained, language-supervised |
| `vit_random` | ViT-S random weights, seed 0 | architecture control |
| `pixels` | raw pixel distance | low-level control |
| `latent` | G1 latent Euclidean distance | **generator control** |

Readout: final-layer mean over tokens (or the bottleneck for own models); dissimilarity 1 − cosine.

## 5. Analysis (phase A: AI only, runnable now)
1. Pairwise Spearman RSA between all systems; partial RSA controlling for `latent` and `pixels` (and `vit_random` for pretrained ViTs). p by Mantel (10,000 permutations); CI by item bootstrap (1,000).
2. Entropic GW between systems as in E7 (ε logspace(−4, −2, 8), 6 starts, shuffle null with Besag-Clifford stopping, up to 1,000 permutations).
3. **Generator transfer:** repeat 1-2 on G2 and G3 with the same systems (own models retrained on each generator).

## 6. Decision rules (α = 0.05, Holm within each family)
- **A1 (convergence beyond the generator):** partial RSA(`own_ae`, `dinov2_s` | latent, pixels) > 0 with Mantel p < 0.05 on G1 **and** on at least one of G2/G3.
- **A2 (item alignment):** GW top-1 between `own_ae` and `dinov2_s` above the shuffle null on G1.
- **Generator-leakage flag:** if A1 holds on G1 only, the result is reported as generator-specific and does not support H26.
- Phase B (humans) decides H26 for the human part: **B1** partial RSA(human, `dinov2_s` | latent, pixels) > 0 and **B2** same for `own_ae`.
- H26 supported for AI-AI convergence by A1; for human-AI convergence only by B1 and B2.

## 7. Identifiability (rule 9)
The generator's latent geometry is a common cause of everything computed on its outputs. Partial RSA on `latent` removes its linear-rank part; G2/G3 test whether convergence survives a change of generator family and of pixel statistics. What remains confounded: inductive biases shared by all convolutional/ViT architectures (natural-image priors in pretrained models). This is stated in any reading.

## 8. Phase B (human judgements, waits)
Needs participants and ethics approval; not started under the current no-hardware/public-data criterion. Design fixed now: online triplet task (odd-one-out), 64 G1 items, ≥ 60 participants, ≥ 2,000 triplets each split, machine randomisation, no stimulus names. A factorial 4 × 4 sub-block (texture scale × contrast) is embedded so that E23 can test composition on the same data. Power analysis and ethics text are written before recruitment.

## 9. Stopping rule (rule 12)
- **Closes:** A1 fails on G1 (no convergence even within one generator) or holds only on G1.
- **Reopens:** a public human similarity dataset on procedurally generated stimuli.

## 10. Cost
Phase A: CPU, a few hours (own models are small). Phase B: participant time; not budgeted yet.
