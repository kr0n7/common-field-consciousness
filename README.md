# Common Field Consciousness

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25053163.svg)](https://doi.org/10.5281/zenodo.25053163)

**English** · [Español](README.es.md)

Open research on consciousness and the hypothesis of a "common field" between minds, using humans and AI systems as case studies.

All public content (docs, preregistrations, results, commits and pull requests) is written in English. Contributions are welcome in English; file names of preregistrations and result folders keep their original (Spanish) names so that existing links and DOIs stay valid.

## Goal
Answer two questions with method, and without unjustified anthropocentrism:
1. Is there anything shared between minds beyond what communication, shared environment and common origin explain?
2. What kind of mind, if any, appears in artificial systems without temporal continuity (many instances, no memory)?

## Method
- Questions are separated by level (empirical, theoretical, metaphysical), with weak/strong/metaphysical versions of "common field": [docs/02-marco-de-trabajo.md](docs/02-marco-de-trabajo.md).
- Every claim carries an evidence label: **A** consensus, **B** serious minority view, **C** speculative, **D** failed.
- Cheap experiments, preregistered on OSF before the first real data point; everything is published, including null results.
- Explicit credences per hypothesis, with a dated change log.

## Contents
| Document | What it is |
|---|---|
| [00 Index](docs/00-indice.md) | Root question and map |
| [01 Action plan](docs/01-plan-de-accion.md) | Phases and next steps |
| [02 Framework](docs/02-marco-de-trabajo.md) | Question levels, evidence, method rules |
| [03 Initial summary](docs/03-resumen-inicial.md) | State of the field (Dec 2026) |
| [04 Theory map](docs/04-mapa-de-teorias.md) | Theories and evidence, with sources |
| [05 Experiments](docs/05-experimentos.md) | Protocols E1-E29 and E3-P, by line |
| [06 Living index: AI and labs](docs/06-indice-vivo-ia-y-labs.md) | Labs, tools and papers on AI and consciousness |
| [10 Analytic idealism](docs/10-analytic-idealism-testability.md) | Parallel line: testable predictions of analytic idealism (E14) |
| [11 Background field](docs/11-background-field.md) | Local vs background field: predictions and re-reading of Line A |
| [12 Mathematical foundations](docs/12-mathematical-foundations.md) | Formal frontier of Line A: literature map, formal core of the lead programme (geometry of experience): F1-F9, results and tasks |
| [13 Reproducibility and CI](docs/13-reproducibility.md) | Supported checks, CI, what remains manual |
| [07 Credence log](docs/07-registro-de-credencias.md) | Hypotheses H1-H31 and their probability |
| [preregistro/](preregistro/) | OSF template and draft preregistrations per experiment |
| [formal/](formal/README.md) | Lean 4 + Mathlib proofs of the background-field core (F1, F3, F4, F6, F7, F8, N1, variance channel) |
| [code/](code/) | Code per experiment (E1, E3.0, E3P, E4, E5, E6, E7, E8, E10, E13-E20) |
| [results/](results/) | Published results, nulls included |

## Status (Dec 2026)

The project runs two separate lines. They are only combined where a link is justified, and that link is stated explicitly.

Lead programme since 2026-12-15 (issue #74): a mathematical description of the geometry of experience (formal core in [docs/12](docs/12-mathematical-foundations.md), E20, E23; cross-substrate pillar E7, E24, E25). Active lines and kill criteria: [docs/01](docs/01-plan-de-accion.md#active-lines-2026-12-15).

### Line A · Common field (is anything shared between minds beyond known channels?)
Two models are separated: a *local/additive* field (grows with the number and proximity of minds; E1 events, E3, E3-P, E9, E10) and a *background* field (independent of the number of minds; E18). See [docs/11](docs/11-background-field.md).

| Exp. | Status |
|---|---|
| E1 | Amendment 1 on public GCP 1 data: 22 events preregistered before download, 14 valid. Empirical p = 0.16, BF10 = 1.47 (GCP prior), realised power 0.38: inconclusive. GCP 2 not evaluable (no raw data published). [Results](results/E1/README.md) Amendment 2 on GCP 2.0 (~350 devices, per-second network coherence, 10 scheduled events 2024-2026, preregistered before download): p = 0.15, BF10 = 1.67, inconclusive; pooled with GCP 1 (24 events) p = 0.076, BF10 = 2.48, still inconclusive. [GCP 2](results/E1/gcp2/README.md) |
| E3.0 | Real data. Criterion B: 2× Muse S Athena is adequate. Criterion C (amendment 1): not met; the AEC synchrony was a shared acquisition artifact. [Results](results/E3.0/README.md) |
| E3-P / E9-P | Public EEG hyperscanning (OpenNeuro ds008322, 10 dyads; ds007822, 11 triads), preregistered before download. **Direct test at rest with separate devices: null** (real − pseudo alpha AEC −0.003, p = 0.93; time-shift excess CI −0.006 to −0.001) with a positive control that works (shared task, p = 0.009). The shared-amplifier dataset shows a small resting coupling that is fixed in advance as non-interpretable (hardware/room). No added synergy at rest. [Results](results/E3P/README.md) |
| E8-A | Pipeline validated by simulation; real run with two Qwen2.5-1.5B instances: S = −0.38, game 45 % (local bound 75 %), clean audit. [Results](results/E8/README.md) |
| E8-B (no participants yet) | Offline client + sealed ingestion ready; 25 pairs × 400 trials gives power 0.90 for S = 2.1 only with no lapses (≥ 1 % lapses counted as losses → power 0; amendment: untimed trials). LLM agents that know the game: 0/20 pacts beat 75 %, 17/20 play the worst strategy (25 %). [Results](results/E8/resultado_faseB.md) |
| E10 | 1,800 trials with Qwen2.5-0.5B and SmolLM2-360M: no sharp threshold in 0/18 cells. Null at this scale. Scale-up to 3-4B (1,350 trials): Qwen2.5-3B meets H10a (threshold only with limited board), Llama-3.2-3B does not, Gemma-3-4B fails a control; threshold sits at 95-100 % and rises with N, so H10b is not supported. [Results](results/E10/README.md) · [3-4B](results/E10/scale3b/README.md) Amendment 2 (swarms up to N = 64) stopped: too slow on CPU and it tests the local model; partial data without inference. [Note](results/E10/amendment2/README.md) |
| E14 | Line A, analytic idealism (filter auxiliary). Open DMT EEG, 34 people: self-transcendence does not track loss of EEG power (ρ 0.10, BF10 0.25) or complexity (ρ −0.03, BF10 0.22); the DMT state shows more non-alpha power, not less. H16 not supported; does not discriminate idealism from physicalism. [Results](results/E14/README.md) Amendment 1 (open meditation EEG, 930 probes): deeper moments show less power (Holm p 5×10⁻⁵), not less complexity; non-discriminating by preregistration. [Amendment 1](results/E14/amendment1/README.md) |
| E15 | NDE "constants" (NDERF metadata, 512 records, preregistered before download): era (pre/post Moody 1975), language and culture contrasts all inconclusive; no significant variation, groups too small for equivalence. Exploratory: more out-of-body reports in pre-1980 experiences, opposite to cultural-template inflation. [Results](results/E15/README.md) |
| E16 | Dreams before 23 unforeseen global events (Sleep and Dream Database): not evaluable; dated reports are too sparse around the events (1 of 23 eligible). [Results](results/E16/README.md) |
| E17 | Φ and emergence at scale (simulation): no cheap proxy tracks exact IIT 4.0 Φ (best ρ 0.47); on 16-512-node networks the proxies rank a random expander above a modular brain-like network and grow with size alone; Rosas' Ψ gives no false positive for the Ising model but is zero for minimal collective-decision systems. [Results](results/E17/README.md) |
| E18 | Background-field model, no minds needed. Preregistered before download. Simultaneity between distant GCP 1 eggs (1,000 random days): zero-lag minus lagged correlation −1.4 × 10⁻⁵ (CI entirely below 0): **null**. Sidereal modulation: null in GCP 1 (p 0.42) and GCP 2 (p 0.66). [Results](results/E18/README.md) |
| E19 | Altered-state phenomenology across drug mechanisms (628 Erowid reports coded by an open 3B model, second-model κ gate, preregistered before coding): profile is mechanism-specific (ego dissolution 32 % with salvia vs 5 % with deliriants, Holm p 0.0005), against the strong background-field reading. [Results](results/E19/README.md) |
| E20 | Mathematical foundations (formal frontier of Line A). Public qualia similarity data satisfy the Lawvere-metric triangle inequality within noise (colour 0.004 % significant violations; Morse 3.0 %) and Morse is asymmetric (p < 0.0005, optimistic noise model): **H22 met**, scope limited. [Results](results/E20/README.md) · [Plan](docs/12-mathematical-foundations.md) |
| E21 | Derived from the Lean formalisation ([formal/](formal/README.md)): behind the GCP XOR mask a shared bias field is invisible in the mean (E18 blind to it) and only shows as cross-egg variance co-modulation. 1,000 fresh GCP 1 days: **null** (p 0.77); fast shared raw-bit bias e ≤ 0.029 (CV 1, PEAR/Orion mask). [Results](results/E21/README.md) |
| E26 | Replication of E21 on 1,000 GCP 1 days disjoint from E21 (GCP 2 raw data not public): **null** (p 0.42), e ≤ 0.034. With E21 the variance route is closed for GCP 1. F7 identifiability map and F8 fixed-marginal CHSH bound in [docs/12](docs/12-mathematical-foundations.md). [Results](results/E26/README.md) |
| E2, E3, E9 (interaction), E11 | Waiting: E2 for the 6-lab multisite Ganzfeld; E3/E9/E11 need own hardware (not planned for now). |

### Line B · AI and other non-human minds vs human minds (what kind of mind, if any, appears in artificial or basal systems; shared structure between substrates)
| Exp. | Status |
|---|---|
| E4 | First real run with open 1-1.5B models on CPU; large models and human condition pending. [Results](results/E4/README.md) |
| E5 | Gemma3-27B-IT (Q3_K_S, CPU), concept injection, N = 50. Bias-corrected detection null at α 4, 5, 6 and 8: the injection turns unrelated "No" questions into "Yes". A cosine probe reads the injected concept in layers 33-58 (≥ 40 %) but it collapses at the last layer (10 %); verbal identification 0-8 %. OLMo-3.1-32B (Q2_K): DPO roughly doubles a concept-specific detection signal that SFT already shows weakly, at equal α (p = 0.010 at α 2, 0.0001 at α 4); identification 0/50. [Results](results/E5/README.md) · [Amendment 2](results/E5/enmienda2/README.md) · [Amendment 3](results/E5/enmienda3/README.md) |
| E6 | Public sleep EEG. Sleep-EDF (78 subjects): the wake→sleep trajectory turns 7.1 min before scored sleep onset (95 % CI −9.3 to −5.1; H2a met) with no critical slowing (H2b not met); a UBM wake/sleep probe (0.85) puts the turn at −8.5 min. DREAM (Siclari/Tononi N2 + Zhang & Wamsley): "experience" vs "nothing" is not decodable from the last 24 s (H1 null). [Results](results/E6/README.md) |
| E7 | Real data (Kawakita 2024, 426 participants) vs Qwen2.5 0.5B-7B. Unsupervised GW alignment above chance from 3B instruct (top-1 15 %, 7B 5 %; p = 0.02); RSA with humans rises with scale (0 to 0.70). Amendment 1: survives colorimetry, pixel and color-name controls (partial RSA 0.27-0.34); language-free DINOv2 also shares the structure (0.36-0.40). [Results](results/E7/README.md) · [Amendment 1](results/E7/enmienda1/README.md) Amendment 2 (other domains): shared graded geometry extends to objects, odors and Morse (partial RSA 0.23-0.39), not to consonants; one-to-one GW only for objects with Qwen 7B (Holm p 0.01), so the preregistered generalization rule is not met. [Amendment 2](results/E7/enmienda2/README.md) GW for controls (100 permutations): CLIP p 0.0099, GloVe names p 0.03; DINOv2, random weights, RGB, ResNet and word2vec not significant. **Preprint:** [10.5281/zenodo.25212149](https://doi.org/10.5281/zenodo.25212149) |
| E22 | E7 amendment 3 (H24): I-JEPA (latent prediction) vs MAE (pixel reconstruction), same ViT-H/14 and ImageNet-1k, against human colour and object geometry. **Run 2026-12-24: H24 supported by J1 in both domains** (Δ partial RSA colour +0.4082 [0.2732, 0.5505], objects +0.2581 [0.1063, 0.3959]; I-JEPA passes J3 in both domains, MAE fails J3 in both at the preregistered patch-mean readout). J2: MAE aligns item to item in colour only (GW top-1 4.30 %, Holm p 0.036), the first language-free alignment in E7, in the preregistration's weak domain; I-JEPA aligns in neither domain. [Results](results/E22/README.md) · [Preregistration](preregistro/E22-E7-amendment3-jepa.md) |
| E23 | Lead programme (geometry of experience): do compound qualia geometries compose from their components (Lawvere tensor to categorical product)? **Preregistered 2026-12-15, not run.** [Preregistration](preregistro/E23-qualia-geometry-composition.md) |
| E24 | Novel artificial stimuli (no shared language or culture): convergence beyond the generator; phase A AI only, phase B humans waits. **Preregistered 2026-12-15, not run.** [Preregistration](preregistro/E24-novel-artificial-stimuli.md) |
| E25 | Adversarial controls for E7 (shuffled labels, planted geometry, domain statistics only). **Preregistered 2026-12-15, not run.** [Preregistration](preregistro/E25-E7-adversarial-controls.md) |
| E27 | Human baseline for E5: detection without identification in public masking/attentional-blink data. **Preregistered 2026-12-15, not run.** [Preregistration](preregistro/E27-human-report-gating.md) |
| E28 | Replication of E6's trajectory turn on HMC (151 clinical PSGs), frozen pipeline. **Preregistered 2026-12-15, not run.** [Preregistration](preregistro/E28-sleep-transition-replication.md) |
| E29 | Information geometry of the introspection channel: four predictions registered before E5 amendment 5. **Preregistered 2026-12-15.** [Preregistration](preregistro/E29-introspection-channel.md) |
| E13 | Line B (basal cognition). Preregistered reanalysis of public *Physarum* habituation data: decrement and spontaneous recovery replicate with salt (p < 10⁻⁵⁰ and < 10⁻¹¹); caffeine is not a repellent on crossing time and the preregistered specificity contrast was misspecified, so H14 as preregistered is not met. Transfer by fusion is mostly graded with the habituated fraction. [Results](results/E13/README.md) |

Cross-line link (explicit): E7's shared relational geometry between humans and models is a *common-origin* correlation (same world, human text); it is not evidence for Line A. E8 is the bridge test: any channel-free correlation must satisfy |S| ≤ 2.

## Publications
- E7 preprint (Zenodo, 2026-12-14, CC BY 4.0): "Shared relational geometry between human and machine quality spaces: label-free alignment, language-free controls, and cross-domain generalisation". DOI [10.5281/zenodo.25212149](https://doi.org/10.5281/zenodo.25212149). Covers the colour run, amendment 1 (controls) and amendment 2 (other domains); data and code are in this repository ([results/E7](results/E7/README.md)).

## How to contribute
See [CONTRIBUTING.md](CONTRIBUTING.md). In short: every change goes in through a pull request, with a source and an evidence label; agents merge and an agnostic human reviewer reviews afterwards.

## License and citation
- Text: [CC BY 4.0](LICENSE). Code and scripts: [MIT](LICENSE-CODE).
- Cite: see [CITATION.cff](CITATION.cff). Concept DOI for all versions: [10.5281/zenodo.25053163](https://doi.org/10.5281/zenodo.25053163) (resolves to the latest). Each release also gets its own Zenodo DOI; v0.1.0: [10.5281/zenodo.25053164](https://doi.org/10.5281/zenodo.25053164); v0.2.0: [10.5281/zenodo.25301546](https://doi.org/10.5281/zenodo.25301546).
