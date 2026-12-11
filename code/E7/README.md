# E7 · Unsupervised alignment of colour geometry (H7)

Protocol: [docs/05-experimentos.md](../../docs/05-experimentos.md) · Preregistration: [preregistro/E7-alineacion-cualidades.md](../../preregistro/E7-alineacion-cualidades.md)

## Status
Run 2026-12-10: results in [results/E7](../../results/E7/README.md). Human matrix already built in `data/`. Amendments 1 and 2 in `results/E7/enmienda1` and `enmienda2`.

To rebuild the human data: download the whole OSF project (`https://files.osf.io/v1/resources/9xwr2/providers/osfstorage/?zip=`; api.osf.io is not needed), unzip `data/data_final.zip` and
`python build_human.py "<path>/data 2/color_neurotypical/participant_matrices" data`.

## Files
- `gw_align.py`: entropic Gromov-Wasserstein (POT), ε sweep, top-k accuracy, null by shuffling the upper triangle, RSA (Spearman).
- `colorspace.py`: RGB and CIELAB reference distances from hex.
- `llm_ratings.py`: pairwise 0-7 dissimilarity from an open LLM; expected value over the digits 0-7 (deterministic), mean of both orders.
- `build_human.py`: mean human matrix (and two halves) from the per-participant matrices.
- `run_models.sh`: queue of Qwen2.5 models (variables `E7_THREADS`, `E7_DTYPE`; `HF_HUB_DISABLE_XET=1` if the proxy blocks Xet).
- `run_analysis.py`: humans vs models and references; `results.csv` and `scaling.txt` in `results/E7/`.

## Running
```bash
pip install POT scipy torch transformers
python llm_ratings.py Qwen/Qwen2.5-0.5B colores.txt qwen2.5__0.5__base.npy
python llm_ratings.py Qwen/Qwen2.5-0.5B-Instruct colores.txt qwen2.5__0.5__instruct.npy --chat
python run_analysis.py humano.npy colores.txt *.npy --perm 100 --out ../../results/E7
```

## Differences from the original
- Kawakita 2024 used GPT-3.5/GPT-4 with sampling (T=0.7, 5 trials). Here: open models and expected value of logits (no sampling variance). Deviation declared in the preregistration.
- Published reference: GPT-4 top-1 = 91.4 %, GPT-3.5 = 11.8 %, CIELAB = 4.3 %, chance = 1.08 %.

## Amendment 1 (controls)
```bash
python controls.py data/colores.txt ../../results/E7/controls   # GloVe, word2vec, DINOv2, CLIP, ResNet, random
python controls_analysis.py                                        # partial RSA + GW 1000 (resumable)
python explor_rsa.py                                               # exploratory
```

## Amendment 2 (other domains)
```bash
python dominios/build_domains.py <downloads> dominios/data   # THINGS-48, Dravnieks, Miller-Nicely, Rothkopf
python dominios/refs_dom.py                                   # references: GloVe/word2vec, Morgan, features, Levenshtein
bash dominios/run_dominios.sh /tmp/modelos                    # 5 models x 4 domains (~10 min per 3-4B model)
python dominios/analyze_dom.py /tmp/modelos --out ../../results/E7/enmienda2
```
Results: [results/E7/enmienda2](../../results/E7/enmienda2/README.md).
