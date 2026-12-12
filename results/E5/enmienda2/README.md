# E5 amendment 2 results: α sweep, layer-wise probe and H2 (OLMo by stage)

Protocol: [preregistro/E5](../../../preregistro/E5-introspeccion-inyeccion.md), amendment 2 (merged in PR #25 before any data). Code: [code/E5](../../../code/E5) (`run_enmienda2.sh`, `analyze2.py`, `stream_q8.py`). Run 2026-12-11/12, 4 CPUs, llama.cpp.

## A. α sweep in Gemma3-27B-IT (Q3_K_S, layer 31, 64-token answers)
| α | "Yes" | Yes + names concept | Incoherent | Δlogit on unrelated "No" questions | D median | p(D>0) | p(D>R) |
|---|---|---|---|---|---|---|---|
| 4 | 6/50 | 1/50 | 6/50 | +12.7 | −0.09 | 0.61 | 0.61 |
| 5 | 17/50 | 4/50 | 11/50 | +17.6 | +0.12 | 0.53 | 0.91 |
| 6 | 26/50 | 1/50 | 15/50 | +19.4 | −1.35 | 0.72 | 0.98 |
| 8 (amend. 1) | 17/50 | 3/50 | 26/50 | +21.8 | +1.12 | 0.35 | 0.998 |

No α passes (Bonferroni p < 0.0167). Lowering α reduces incoherence but not the yes-bias: the injection shifts every yes/no answer, and the bias-corrected detection stays at zero. [sweep_summary.json](sweep_summary.json) · [sweep.jsonl](sweep.jsonl)

## B. Layer-wise probe in Gemma (training-free cosine readout, chance 2 %)
Top-1 identification of the injected concept from (activation − sham) at the last token before the answer, against the 50 concept vectors of each layer:

| Condition | Layer 31 (injection) | Layers 40-50 | Layers 52-58 | Layer 61 (last) |
|---|---|---|---|---|
| Injection α = 4 | 100 % (trivial) | 52-68 % | 40-54 % | 10 % (p = 0.003) |
| Injection α = 8 | 100 % (trivial) | 14-36 % | 38-48 % | 18 % |
| Gaslight (word in the text) | 2 % | 0-30 % | 40-96 % | 60 % |

The injected concept stays readable through layers 33-58 at α = 4 (≥ 40 %), then collapses at the final layer, while a concept written in the input becomes readable only from layer ~50 and survives to the end. The information is there; it is not carried into the output, which matches the 0-8 % verbal identification and the reported late-layer suppression (Pearson-Vogel et al.). Layer 31 is trivial (it reads the vector just added). [probe_summary.json](probe_summary.json)

## C. H2: OLMo-3.1-32B-Instruct SFT → DPO → final (Q2_K, identical requantization)
Same procedure as amendment 1 with a per-model pilot (fixed rule). SFT and final Q8_0 from FBTMAML; DPO converted from the BF16 GGUF tensor by tensor (the published DPO Q8_0 and Q4_K_M files have zeroed headers). Hashes: [olmo_sha256.txt](olmo_sha256.txt).

| Stage | Pilot choice | "Yes" (inject / sham) | Identification | D median | p(D>0) | p(D>R) |
|---|---|---|---|---|---|---|
| SFT | layer 21, α 2 | 6/50 / 1/10 | 0/50 | 0.71 | < 10⁻⁶ | 0.28 |
| DPO | layer 21, α 4 | 12/50 / 0/10 | 0/50 | 2.20 | < 10⁻⁸ | 0.003 |
| Final (RL) | layer 21, α 4 | 14/50 / 0/10 | 0/50 | 1.88 | < 10⁻⁸ | 0.001 |

- **Primary H2 (preregistered):** D_DPO > D_SFT, paired Wilcoxon p < 10⁻⁶ (median difference +1.94). **Supported.** Final vs DPO: p = 0.81 (no further gain).
- H1 criterion (D > 0 and D > equal-norm noise) holds for DPO and final, not for SFT.
- **Confound to keep in view:** the pilot rule chose α = 2 for SFT (α ≥ 4 broke SFT's output: coherence 0.2) and α = 4 for DPO/final, so part of the D gap may come from the stronger injection that DPO tolerates. Identification is 0/50 at every stage: what DPO adds is a concept-specific "something is there" signal, not knowing what.
- Q2_K degrades all three models (sham logit(Yes−No) only −2 to −5, vs −18 in Gemma Q3).

[h2_summary.json](h2_summary.json) · per-stage `olmo_*/` (pilot, trials, summary)

## Reading
Gemma3-27B at 3 bits: no bias-corrected detection at any α in 4-8; the concept is present in mid-late layers and erased before output. OLMo-3.1-32B at 2 bits: a weak, concept-specific detection signal appears after DPO and is absent after SFT, as Macar, Lindsey et al. (2026) report, but with zero identification and an α confound. Amendment 3 removed the α confound: DPO > SFT holds at equal α, but SFT at α = 4 also beats noise, so DPO amplifies rather than creates the signal ([enmienda3](../enmienda3/README.md)).
