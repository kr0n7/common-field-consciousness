# Preregistration E25: can E7's human-machine alignment be manufactured? Adversarial controls (H27)

- **Status:** preregistered 2026-12-15, **not run**.
- **Line:** B (AI vs human minds), cross-substrate pillar (issue #70 item 6). Sub-line of E7 (H7). Separate from Line A.
- **Base:** E7 original, amendments 1-2 (same human matrices: Kawakita 2024 colour, n = 93; Hebart 2020 objects, n = 48; same RSA/partial RSA/GW code).

## 1. Question
E7 finds graded shared geometry (partial RSA 0.23-0.40) and some one-to-one GW alignment (Qwen 7B objects, CLIP colour). The line survives only if no control built to fake that alignment reproduces it.

## 2. Hypothesis
- **H27:** each real model's alignment with humans exceeds the alignment reached by all three adversarial controls below, for the same readout and analysis.
- Prior credence (AI): 55-70 %.

## 3. Controls (fixed now)
- **C1 shuffled-label training:** word2vec skip-gram (gensim, dim 300, window 5, 5 epochs, seed 0-4) trained on WikiText-103 (Hugging Face `Salesforce/wikitext`, `wikitext-103-raw-v1`) twice: (a) as is; (b) with the test-domain words (93 colour names; 48 object names) randomly permuted among themselves at every occurrence (a fixed permutation per seed). (a) − (b) measures how much of the alignment comes from the words' contexts; (b) is the null that word identity carries no human geometry.
- **C2 planted geometry:** a synthetic corpus (2 × 10⁷ tokens) generated from a random geometry: each test word gets a random point in ℝ⁸ (seed 0-4) and co-occurs with 200 context tokens with probability decreasing in distance. word2vec is trained on it with the same settings. C2 measures the pipeline's false-positive rate: alignment with humans here must be at chance; any excess is a pipeline artifact.
- **C3 domain-statistics-only:** a model that sees only the test domain's physical statistics: colour, a 2-layer MLP autoencoder (bottleneck 8) trained on 10⁶ uniform RGB samples rendered through the E7 patch pipeline; objects, a model trained only on the 48 THINGS images (`im.mat`, as in E22) with a SimCLR objective and augmentations (5 seeds). C3 bounds what the stimulus statistics alone give.

## 4. Analysis
For every real model already reported in E7 (reused, not re-run) and every control: RSA and partial RSA with humans (covariates as in E7 amendments 1-2), Mantel p (10,000), item bootstrap CI (1,000); GW top-1 with the same null and stopping rule. Control distributions are over the 5 seeds.

## 5. Decision rules (α = 0.05)
- **K1 (pipeline):** C2 partial RSA CI includes 0 and GW top-1 is not above the shuffle null in any seed. If K1 fails, E7's significance thresholds are recalibrated against C2 before any other reading, and that is reported as a correction to E7.
- **K2 (survival):** a real model survives if its partial RSA exceeds the maximum over seeds of C1(b) and of C3, with a paired item-bootstrap CI excluding 0. H27 is supported if the E7 headline models (Qwen2.5-7B, CLIP, DINOv2-base) survive in both domains.
- **K3 (refutation):** if any control reaches the headline model's partial RSA within CI in a domain, the alignment in that domain is declared manufacturable and E7's claim for that domain is withdrawn in the open.
- C1(a) is descriptive: alignment from text statistics alone at small scale.

## 6. Identifiability (rule 9)
C1(b) keeps all corpus statistics except word identity; C2 keeps the pipeline and removes any human structure; C3 keeps the stimulus and removes training on human culture. What remains confounded: scale (controls are small). A survival at large scale against small controls is weaker; this is stated.

## 7. Stopping rule (rule 12)
- **Closes E7 claims:** K3 in both domains.
- **Reopens:** n/a (this is a robustness gate on an active line).

## 8. Cost
CPU, under one day (word2vec on WikiText-103 ×10 runs dominates).
