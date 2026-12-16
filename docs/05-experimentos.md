---
type: protocols
project: Consciousness - Common field
created: 2026-12-08
---
# Home experiments

Common rules: [02 Framework](02-marco-de-trabajo.md) §5. All are preregistered on OSF before the first real data point. Pilots are marked as pilots and do not count.

Research lines: **A · Common field** = E1, E2, E3.0, E3, E3-P, E8, E9, E10, E11, E14, E15, E16, E17, E18, E19, E20, E21. **B · AI and other non-human minds vs human minds** = E4, E5, E6, E7 (+E22), E12, E13. See [00 Index](00-indice.md).

## E1. RNG + intention (home mini-GCP)
- **Hypothesis:** directed intention shifts the mean of a physical random generator.
- **Material:** hardware TRNG (e.g. a USB noise generator) or, as control, the operating system RNG. Python script that records bits with a timestamp.
- **Design:** 1-min blocks; order "high intention / low intention / no intention" assigned by machine and revealed only at the start of each block. Control runs with nobody present, same schedule.
- **Analysis:** cumulative z per condition; high-low difference; Bayes factor with a narrow prior centred on 0.
- **Power (honest):** detecting 50.05 % vs 50 % needs ~6.2 million bits per condition (α=0.05 one-sided, power 0.8). Feasible in bits, not in hours of attention: define N in bits, not in sessions.
- **Trap to avoid:** choosing windows or events post hoc (exactly what Bancel identifies in the GCP). The 2025-2026 positives (Radin New Year, HeartMath/Dispenza) are post hoc with many metrics: the exact counterexample.
- **Fix in the preregistration:** a single test (cumulative z), a stopping criterion, and declare the minimum detectable effect (~0.0006 in proportion with 6.2 M bits). Publish raw data and the preregistration hash.
- **Realistic expectation:** null. Its value is learning to build a clean pipeline.
- **Amendment 1 (2026-12-11):** instead of our own RNG, confirmatory analysis on public GCP 1 data (2016-2025): 22 scheduled events fixed before looking at data (10 New Years, 2 World Cup finals, 5 Olympic openings, 3 State/Church ceremonies, 2 total eclipses), GCP formal statistic (Stouffer Z² per second), primary test against 20 control windows per event (±7k days), BF with replication prior δ ~ N(0.33; 0.10). Power ≈ 0.46. Preregistration: `preregistro/E1-enmienda1-gcp.md`. GCP 2 only if it publishes raw data.
- **Amendment 1 result (2026-12-11, `results/E1/`, €0):** 14/22 valid events (31-Dec files missing for 6 years; in 2024 the network had < 10 eggs). Combined Z 0.62, empirical p 0.16, BF10 1.47 (GCP prior), realised power 0.38 → **inconclusive**: it neither replicates nor refutes an effect of GCP size. With ≥ 20 eggs (exploratory): 7 events, Z −0.03. GCP 2 not evaluable (it only publishes derived per-minute coherence, not raw data). The GCP 1 network is shrinking (≈ 9-12 eggs in 2024-2025): little future mileage with these data.
- **Amendment 2 (2026-12-11, GCP 2.0, `results/E1/gcp2/`, €0):** the GCP 2 site does publish per-second Global Network coherence (~350 devices × 4 RNGs, from March 2024). Same preregistered analysis on 12 scheduled events (Dec 2023 - Nov 2026), fixed before download: 10 valid (NY2024 outside coverage; Paris 2024 inside a server data gap). Z_comb 0.66, empirical p 0.15, BF10 1.67 → **inconclusive**. Pooled with GCP 1 (E = 24): Z 1.43, p 0.076, BF10 2.48. A 30× larger network does not give clearer effects (per-event Z vs devices ρ −0.20).

## E2. Home Ganzfeld
- **Hypothesis:** the receiver identifies the target above 25 % (4 options).
- **Material:** halved ping-pong balls, red light, pink noise in headphones; pool of 4 images per session chosen by script; sender in another room with no acoustic line (check with a phone recording).
- **Blinding:** the script chooses the target; the sender sees it only in their room; the receiver (or an independent judge) ranks the 4 images without contact with the sender or the experimenter who knows the target.
- **Power:** 32 % vs 25 % → ~250 sessions. 28 % vs 25 % → ~1,320. With fewer sessions, inconclusive by design.
- **Expectation:** probably null; if positive, first suspicion = sensory leakage or faulty randomisation.
- **Decision:** do not start before the 6-lab multisite Ganzfeld publishes (data closed Dec 2026). If it is null with large N, a home E2 loses almost all its value; if positive, copy its exact protocol.

## E3.0 Prior validation with UBM and public data (€0, CPU)
- **Goal:** settle two unknowns of E3 before buying hardware, using the Universal Brain Model (UBM, Meta, Dec 2026) and open data.
- **Step A (dyad pipeline):** reproduce `fnirs_decoding.ipynb` (InterGenSynchrony, 31 dyads, OpenNeuro ds008192). Add: similarity between the embeddings of the two members of each dyad, window by window, against fake pairs (members of different dyads, same task segment). It is the dress rehearsal of the E3 analysis.
- **Step B (hardware gate):** with `eeg_meg_decoding.ipynb` (MNE sample, 60 EEG channels), repeat the decoding keeping only the 4 electrodes closest to a Muse montage (AF7, AF8, TP9, TP10). Criterion fixed now: if 4-channel accuracy falls below the midpoint between chance and the 60-channel accuracy, discard Muse and move to OpenBCI (8-16 channels).
- **Step A2 (4-channel EEG dyads):** Enophones (16 pairs, 4 dry electrodes A1/A2/C3/C4, 250 Hz, rest/puzzle/dominoes, in person and online, CC0): https://doi.org/10.6084/m9.figshare.c.7062272. Alternative with a full montage to reduce to 4: EMBRACE (36 dyads, CC BY): https://zenodo.org/records/17471748.
- **Revised criterion B (2026-12-10):** compare a real Muse-equivalent subset (not zeroing channels at random) against the full montage, same dataset and task; balanced accuracy with 95 % bootstrap CI; discard Muse only if the whole CI lies below the midpoint. Always with a simple baseline (EEGNet or coherence + logistic regression): NeuralBench shows that foundation models add little over task models. If another FM is used, a channel-flexible one (UBM, REVE), not LaBraM/CBraMod (they drop almost to chance with few channels).
- **Criterion C (synchrony):** in Enophones, the AEC of real pairs must exceed pseudo-dyads. Otherwise the pipeline is not ready for E3.
- **Note:** OpenBCI only pays off with ≥8 channels per person (2 Cyton boards >$2,500). With 4 channels it has the same problem as Muse.
- **Output:** hardware decision and analysis script ready for E3.
- **Status (2026-12-10, real data):** results in `results/E3.0/` of the repo.
  - **B:** baseline full 0.63, muse4 0.47 (CI 0.41-0.53), openbci8 0.66; midpoint 0.44. UBM tiny: full 0.35, muse4 0.35, openbci8 0.39. muse4 ADEQUATE and openbci8 ADEQUATE → **2× Muse S Athena**. UBM tiny well below the baseline: in E3 use the baseline as the main method.
  - **Preregistered C: NOT EVALUABLE** (the fixed 150 µV threshold rejects 100 % of epochs; dry electrodes, median ≈ 900 µV peak to peak).
  - **Exploratory C** (robust threshold median + 3·MAD): real ≫ pseudo (interaction z 0.40; rest 0.71; online 0.49), but it is a **shared technical artifact**: ear channels of different people correlate up to |r| 0.82, larger effect at rest and online. Pipeline not ready for E3.
  - **Amendment 1 (post hoc, fixed before running; `results/E3.0/enmienda1/`):** partial AEC (C3/C4 alpha envelopes without the ear envelope of both members), exclusion with |r ears| > 0.3 and interaction − rest contrast. **Amended criterion C: NOT MET.** Real interaction z -0.003 against pseudo 0.001 (p 0.92). The ear correlation is 0.39 in real pairs against 0.04 in pseudo. A small remainder is left at rest (z 0.035) and it is not specific to interaction (p 0.99). The positive control with coupling injected only in C3/C4 preserves it: the control is valid.
  - **Requirements for E3:** partial AEC as the primary analysis, with one reference channel per person; devices with no shared receiver, host or power supply; a session with a dummy head or saline solution to measure the artifact floor. Step A (fNIRS) not run.

## E3. Brain synchrony between two people ("weak" common field)
- **Hypothesis:** EEG synchrony between two people exceeds that of fake pairs only when they interact, not when they are separated.
- **Material:** 2 consumer EEG headbands. Default 2× Muse S Athena (€449.99 each, EU store) with OpenMuse (https://github.com/DominiqueMakowski/OpenMuse; 4 EEG at 256 Hz, multi-device LSL; time synchrony not validated). Reference: Lipping et al. 2026, 5 pairs with Muse-S, two-player Tetris vs rest, inter-subject coherence alone 79 % on test (very small N): https://arxiv.org/abs/2609.03404.
- **Mandatory prior test:** a common event recorded by both headbands (e.g. tap/flash) to measure the offset between clocks.
- **Conditions:** (a) face-to-face interaction, (b) same video in separate rooms, (c) separate rooms with no common stimulus, (d) separation + "intention to connect".
- **Key control:** fake pairs (mixing segments from different sessions) and phase-randomised surrogates. If (b) ≈ (a), synchrony comes from the shared stimulus, not from a field.
- **Mandatory reading:** Burgess 2013 on spurious synchrony (https://pmc.ncbi.nlm.nih.gov/articles/PMC3870947) and the work on arbitrary methodological decisions (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12290587/).
- **Real interest:** (d) vs (c) is the only comparison that tests the strong version.
- **UBM layer (added 2026-12-10):**
  - Preprocessing as per UBM: resample to 200 Hz, 0.1-75 Hz filter, 50 Hz notch, 8 s windows, MNI electrode positions.
  - **Shared-stimulus control (rule 6):** in (b) UBM can predict video features from each person's EEG. Residual synchrony = coupling between people after removing what the stimulus predicts. If the residual of (b) ≈ 0 and that of (a) > 0, the coupling in (a) comes from the interaction, not from the content.
  - **Primary metric (decided 2026-12-10):** amplitude envelope correlation (AEC) in a single fixed band. Phase metrics (PLV) give false synchrony if the two brains have different frequency peaks (Avendano-Diaz, Hari, Parkkonen et al., PLOS ONE 2026). UBM embeddings = exploratory. Epochs ≥3 s (1 s epochs inflate synchrony; Zimmermann et al. 2024).
  - **Nulls:** pseudo-pairs + time shift + condition (c). In (c)/(d) no shared stimulus, clock or signal. Caution: alpha from a similar state (eyes closed, relaxation) is enough for spurious correlation: match instructions in (c) and (d).
  - **Context:** more synchrony does not imply better cooperation (fNIRS, 33 pairs, Tetris: more prefrontal synchrony ↔ worse complex play; Tan, Leuk and Teo, NeuroImage 2026). Only 25 % of fMRI hyperscanning studies meet real-interaction criteria (Berni et al., SCAN 2026).
  - **New confound:** embeddings also capture artifacts (blinks, jaw, movement). In (a), talking or laughing at the same time generates false "synchrony". Mandatory covariates: headband accelerometer and PPG; exclude windows with speech from the primary analysis.
  - **Power:** 8 s windows give ~450 samples per hour and person. Compute the number of sessions from the E3.0-A effect size, not by eye.

## E3-P. Between-brain coupling at rest with public hyperscanning data (Line A, H1/H9a, €0)
- **Why:** no own hardware for now; the direct test of a common field that public data allow is people sharing a room **at rest**, with no task or common stimulus.
- **Data:** OpenNeuro ds008322 (Duorhythm, 10 dyads, one shared amplifier, 2 × 2 min rest) and ds007822 (11 triads, separate devices, 3 min rest). Preregistered before download: [preregistro/E3P-E9P-hiperescaneo-publico.md](../preregistro/E3P-E9P-hiperescaneo-publico.md).
- **Analysis:** alpha AEC 19 × 19 channels, per-person average reference, robust epoch rejection; nulls = pseudo-groups (10,000 matchings) + time shift; artifact gate = orthogonalized AEC + waveform + mains regression (lessons from E3.0); positive control = shared task; E9-P synergy = Gaussian O-information over 5 regions per person.
- **Result (2026-12-11, `results/E3P/`):** direct test (separate devices) **null**: real − pseudo −0.003 (p 0.93), time-shift excess −0.004 (CI −0.006 to −0.001), while the shared task is detected (p 0.009). Shared-amplifier dataset: small resting coupling (+0.006, p 0.014; post > pre, p 0.03) that survives the gate but tracks the raw-waveform excess (ρ 0.45); fixed in advance as hardware/room, not field. Synergy null in both. Nothing survives Holm.

## E4. Multi-instance AI: common origin vs common field (cost €0)
- **Idea:** several instances of the same model, without communication, agree far more than chance (Schelling points). That looks like "telepathy" and is fully explained by shared weights.
- **Design:** N instances receive the same task ("pick a number from 1 to 100", "pick a word another instance will also pick"); compare with instances of different models and with humans.
- **Already published (do not repeat):** Tan et al., "More than Independent" (arXiv 2611.39412, Dec 2026): identical copies collude 17 % (2 copies) → 56 % (128); mixtures of models collude less than the weighted mean. No humans or code.
- **E4's own contribution:** (1) human condition with the classic Schelling corpus (numbers, places, focal points); (2) temperature T=0 vs T=1 to separate self-modelling from determinism; (3) false label ("you are coordinating with GPT" while being Claude): Anthropic (Nov 2026) saw that pro-family bias follows the label, not the real model; (4) metric: agreement rate per pair vs marginal-distribution baseline (expected agreement if each instance draws from its own distribution).
- **Status (2026-12-10):** code in `code/E4/` of the repo (12 items, conditions solo / coord_self / coord_label / coord_human, T=0 and T=1, Anthropic, OpenAI-compatible and Ollama backends) and human condition designed (`code/E4/human/protocolo.md`, N=120). Preregistration completed. **Data (2026-12-10, `results/E4/resultado_ollama_cpu.md`):** Qwen 2.5 1.5B, Llama 3.2 1B and Gemma 3 1B on CPU (GGUF from Hugging Face, llama.cpp), 20 replicates per cell at T=1 and 2 at T=0, 5,544 calls. H1 only in Gemma (lift +0.09, CI 0.05-0.15); Llama ≈0; Qwen −0.23 (the instruction to coordinate disperses it). Gemma's lift concentrates the answer but does not bring it to the human focal point (split 50→75). H2: copies > pairs of different models except Llama. H3: the partner label changes the distribution in 11/12 cases even though the real partner is a copy. H4: at T=0 agreement is 1 everywhere. Next: ≥27B and human condition.
- **Value:** it shows with data the main confound of any common-field study: when two minds share an origin (genetics, culture, training), channel-free correlation is not evidence of a field. It also serves the Nora/Severance hypothesis (H5): many memoryless instances share "character" without sharing experience.

## E5. Introspection in an open-weights model
- **Idea:** replicate at small scale Anthropic's "concept injection" (https://anthropic.com/research/introspection): extract a concept vector, inject it into the activations and ask the model whether it notices anything.
- **Material:** model ≥27B: Gemma3-27B-IT (recommended: Gemma Scope 2 transcoders and Anthropic's code), Qwen2.5-32B or Llama-3.1-70B. At ≤7B the effect is null in all replications (Ferrara 2026, AUROC ≈0.50; Qwen 0.5-7B replication, 0 %). Compare base vs instruct/DPO with OLMo-3.1-32B (it publishes per-stage checkpoints): the capability appears with DPO, not with SFT (Macar, Lindsey et al. 2026). Independent convergence (2026-12-14): Berg & Kaiser 2026 (arXiv 2609.35591, 24 Nov) induce valence by steering in 7 open-weight models from 5 families; choices follow it even when only the KV cache differs; in the base model the dependence is nearly absent and it emerges during DPO. Consistent with E5 amendments 3-4 (DPO amplifies a signal already present after SFT). https://arxiv.org/pdf/2609.35591. Rented GPU ≥48 GB or 4-bit. Extension (2026-12-11): dense Gemma-4-31B (Apache 2.0, Apr 2026) as a second ≥27B point; Gemma-4-26B-A4B (MoE, 25.2B total, 3.8B active, no gating) only as an intermediate point, it does not count towards the dense ≥27B threshold. Source: https://huggingface.co/google/gemma-4-26B-A4B-it
- **Starting code:** https://github.com/safety-research/introspection-mechanisms · https://github.com/acsresearch/latent-introspection-code · https://github.com/neevparikh/introspection · OWMI (huggingface.co/emilioferrara/owmi). They use PyTorch hooks on HF; porting to nnsight is straightforward.
- **Controls:** sham without injection; random perturbation of equal norm; input-level "gaslight" control (Singh, Linzen, Ravfogel 2026: models do not distinguish text from steering); unrelated yes/no questions to measure "yes" bias (Hahami et al.: binary detection explained by a global bias, r=0.999); linear probe as an upper bound on available information; per-layer logit lens (the signal is in middle layers and is suppressed at the end: Pearson-Vogel et al.); blind judge that only sees the text.
- **Separate metrics:** detection, identification of the concept (beware of "apple"-type confabulations, Lederman & Mahowald) and localisation of the injected sentence (up to 88 % in Llama-8B with early injection). Localisation already appears at 4-12B (66 % among 10 positions in Gemma-3-12B, Zou et al. 2026) and reporting depends on a component separable from detection: also measure localisation in OLMo-3.1-32B, where identification is 0 %.
- **Variant:** suppression of the refusal direction (abliteration): according to Macar et al. it raises detection.
- **Reading:** it measures functional access to internal states, not experience. It serves the framework's "mechanistic evidence, not self-report" criterion.
- **Result (2026-12-11, repo `results/E5/`, €0):** Gemma3-27B-IT Q3_K_S on CPU (llama.cpp), N = 50 concepts, 350 trials; layer 31 of 62 and α = 8 fixed by pilot with a prior rule. "Yes" 17/50 with injection, 0/50 sham, 2/50 equal-norm noise (Fisher p < 10⁻⁴). But the same injection turns into "Yes" unrelated questions whose answer is "No" (41/50; logit Yes−No −16 → +6). Bias-corrected detection: p = 0.35 (D vs noise p = 0.998). **H1 not supported.** Identification 3/50 (dust, boulders, snow); 26/50 incoherent answers. Gaslight: 0/50 false "Yes". It reproduces Hahami's objection (global "yes" bias). Limits: 3 bits, a single layer/strength, 24 tokens. Next: α 4-6 at layer 31 with more tokens, linear probe and OLMo-3.1-32B by stages (H2).
- **Amendment 2 (2026-12-11/12, `results/E5/enmienda2/`, preregistered before data):** (A) Gemma α 4/5/6 with 64-token answers: bias-corrected detection null at every α (p ≥ 0.53; unrelated "No" questions shift +12.7 to +19.4 logits); identification 1-4/50. (B) Training-free cosine probe: the injected concept is readable in layers 33-58 at α = 4 (≥ 40 %, chance 2 %) and collapses at the last layer (10 %); a concept written in the input is readable from layer ~50 and stays at 60 % at the end. The information exists but is not carried to the output. (C) H2 with OLMo-3.1-32B-Instruct SFT/DPO/final (Q2_K, same requantization): D_DPO > D_SFT (p < 10⁻⁶) and detection beyond equal-norm noise only after DPO (p = 0.003) and in the final model (p = 0.001); SFT p = 0.28. **H2 supported**, with 0/50 identification at every stage and a confound: the pilot chose α = 2 for SFT (α ≥ 4 breaks it) and α = 4 for DPO/final. Next: SFT vs DPO at the same α (exploratory) and 4-bit on ≥ 24 GB RAM.
- **Amendment 3 (2026-12-12, `results/E5/enmienda3/`, preregistered):** SFT vs DPO at equal α (layer 21, logits only, same files): D_DPO > D_SFT at α = 2 (p = 0.010) and α = 4 (p = 0.0001), both past Bonferroni. Stage effect supported without the α confound. But SFT at α = 4 also beats equal-norm noise (p = 0.015): DPO amplifies an existing signal (≈ 2× D) rather than creating it. Next: 4-bit run when hardware with ≥ 24 GB RAM is available.
- **Amendment 4 (2026-12-12, `results/E5/enmienda4/`, preregistered in PR #56):** 4-bit (Q4_K_M) OLMo-3.1-32B SFT and DPO on a 16 GB GPU with partial offload. D_DPO > D_SFT at α = 4 (p = 0.0035) but not at α = 2 (DPO shows no signal at α = 2, p = 0.15): the stage effect is α-dependent at 4 bits, weaker than at Q2_K. SFT detects beyond equal-norm noise at both α (p = 0.021, 0.003); identification 1/200. Localisation among ten sentences: both models answer the same letter on every trial (10 %, chance), so the output test fails; an exploratory sham-corrected readout favours noise over concept (presence, not content). Next: none launched; candidate options are a localisation readout from activations and more layers.

## E6. Consciousness transitions in sleep (optional, linked to H5)
- **Idea:** sleep onset is a daily loss of consciousness and REM sleep a return without connection to the outside: a natural case of discontinuous consciousness (H5, Severance/Nora).
- **Basis:** NeuralBench includes EEG tasks `sleep_stage` and `sleep_onset`; train a linear probe on UBM with those public data.
- **Hardware extension:** if E3.0 yields Muse S, record own nights and apply the probe. Dream diary on waking as phenomenological data blind to stage.
- **Testable question:** do "there was nothing" vs "I was dreaming" reports separate in embedding space before waking? This is Q1 (correlates), not Q4.
- **Measurable targets (2026-12-10):** bifurcation point of sleep onset and signs of critical slowing (rise in variance and autocorrelation) before it, following Grossman et al. (Nat Neurosci, N=1,011; inflection ~4.5 min before, error ~49 s). Awakenings with an experience question and classification into 4 mental states (Decat & Oudiette 2026). Preregistered thresholds.
- **Limit:** 4 dry channels in sleep = low quality; the occipital→frontal sequence will be hard to see. Treat as a pilot. Foundation models perform better on long context such as sleep (CHIL 2026).
- **Result (2026-12-11, public data, repo `results/E6/`, preregistration fixed before opening the EEG):**
  - **H2 (Sleep-EDF, 78 subjects):** inflection of the wake→sleep trajectory 7.1 min before scored onset (CI −9.3 to −5.1; 88 % of nights). It also precedes the first scored sleep (3.5 min median, 72 % of nights). **No critical slowing:** variance and autocorrelation do not rise compared with control wake. A turning point yes, the generic bifurcation signature no (2 channels, 100 Hz).
  - **UBM layer:** wake/sleep probe 0.85 with Fpz + Pz; its inflection −8.5 min. Stable median, noisy per-night estimate.
  - **H1 (DREAM: Tononi/Siclari N2, 39 subjects; replication Zhang & Wamsley NREM, 27):** "experience" vs "nothing" **does not separate** with the preceding 24 s (baseline 0.48/0.54, UBM 0.52/0.52; p > 0.3). Posterior delta (Siclari 2017) goes in the published direction, not significant in Tononi; in Zhang it is explained by stage (stage alone 0.69).
  - **For own nights with Muse S:** useful for wake/sleep and the inflection point; not for decoding experience.

## E7. Unsupervised alignment of qualities (H7, €0-20)
- **Data:** human similarity matrix of 93 colours (Kawakita et al. 2024, public). LLM: ask for pairwise similarity (0-7) with the same colour codes in text; 3 repetitions, T=0.
- **Models:** open scale (Qwen 0.5B→72B or Gemma 1B→27B), base vs instruct, and a VLM with colour patches (not text).
- **Analysis:** label-free GW optimal transport (the authors' GWTune toolbox); metric: top-1 and top-5 matching accuracy against permutation chance. Also LLM↔LLM across families.
- **Own contribution:** scale curve, base vs instruct, text vs vision, and convergence across families (unpublished).
- **Reading:** shared structure ≠ shared experience. If it holds, it gives a criterion for comparing substrates that does not use human labels.
- **Status (2026-12-10):** pipeline published in the repo (`code/E7`, PR #5): GW + RSA + null + scale curve, validated with synthetic data. Still to run with data: it needs a thread in the environment with network access to OSF (9xwr2) and Hugging Face. Planned models: Qwen2.5 0.5B→7B base and instruct (CPU, expected value of logits).
- **Result (2026-12-10, `results/E7/`, €0):** human matrix from 426 participants (OSF 9xwr2); Qwen2.5 0.5B-7B on CPU, expected value of logits, GW + 50 permutations. RSA with humans: ≤1.5B ≈ 0; 3B base 0.27; 3B instruct 0.60; 7B instruct 0.70 (CIELAB 0.76). GW top-1 (chance 1.1 %): 3B instruct 15 % and 7B instruct 5 % (both p = 0.02); ≤1.5B and 3B base at chance; CIELAB 9 %; human control half A vs B 76 %. RSA grows monotonically with scale (rho 1.0); top-1 does not (3B > 7B). Instruct > base. Far from GPT-4 (91 %). 7B base not run (RAM).
- **Amendment 1 (2026-12-10, `results/E7/enmienda1/`, preregistered before running):** common structure or inheritance from language? Partial RSA with humans discounting CIELAB: Qwen 3B/7B instruct 0.33/0.34; also discounting RGB, random network, colour names (GloVe, word2vec) and DINOv2 it stays at 0.27-0.31 (p < 0.001). Colour names alone: RSA 0.07, they explain nothing of the LLM (change < 2 %). DINOv2 (images only, no language): partial 0.36-0.40 (0.28-0.35 after pixel and random network). CLIP (vision trained with text) below DINOv2 (−0.13 to −0.17). GW 1000 permutations: CIELAB p = 0.001, Qwen 3B 0.001, Qwen 7B 0.002; controls (100 permutations): CLIP 0.0099, GloVe names 0.03, DINOv2 small/base, random weights, RGB, ResNet-50 and word2vec not significant. Reading: the common part does not come from colorimetry or names, and it appears in a model without language; it cannot be ruled out that the LLM learns it from human descriptions in text.
- **Amendment 2 (2026-12-11, `results/E7/enmienda2/`, preregistered before running, PR 20):** generalisation to objects (THINGS-48), odours (Dravnieks), Morse (Rothkopf) and consonants (Miller-Nicely) with Qwen2.5 1.5/3/7B, Llama-3.2-3B and Gemma-3-4B. One-to-one GW only for objects with Qwen 7B (top-1 12.5 %, chance 2.1 %, Holm p 0.01); Morse 7B p 0.016 uncorrected (Holm 0.08); odours and consonants null (in odours Morgan chemistry does align, 15 %, p 0.002). Partial RSA discounting each domain's reference: objects 0.26-0.32 (Qwen 3B/7B, Gemma), odours 0.23-0.39 (rises with scale), Morse 0.36 (Qwen 3B/7B); consonants ≤ 0. Rule D3 (≥ 2 domains with GW + partial RSA) is not met: 1 of 4. Reading: the common graded geometry generalises (4 of 5 domains with colour); one-to-one matching does not, at this scale. Emotions: no accessible public data.
- **Amendment 3 = E22 (2026-12-15, preregistered, not run):** I-JEPA ViT-H/14 (latent prediction) vs MAE ViT-H/14 (pixel reconstruction), same architecture and ImageNet-1k data, plus random-weight ViT-H and exploratory I-JEPA ViT-g/16 (ImageNet-22k); colour (93) and THINGS-48 objects with the original study images. Primary: paired bootstrap of the partial-RSA difference; GW top-1 for language-free item alignment. H24. See E22 below.
- **Publication (2026-12-14):** preprint on Zenodo, "Shared relational geometry between human and machine quality spaces: label-free alignment, language-free controls, and cross-domain generalisation", DOI [10.5281/zenodo.25212149](https://doi.org/10.5281/zenodo.25212149). It reports the colour run and amendments 1 and 2 with the same numbers as `results/E7/`; differences noted in [results/E7/README.md](../results/E7/README.md#publication).

## E8. CHSH between separated minds (H8)
- **Phase A (LLM, €0, pipeline control):** two instances of the same model, with no channel. Each receives a binary setting (a/a', b/b') from independent RNGs and answers ±1 (e.g. choose between two words according to a question that depends on the setting). Compute S = E(a,b) − E(a,b') + E(a',b) + E(a',b'). Shared weights = local hidden variable: it must give \|S\| ≤ 2. If it gives > 2, the pipeline leaks: it serves as an audit for E1-E3.
- **Phase B (humans):** pairs in different places, local QRNG settings revealed simultaneously (window < time of any communication), ±1 answers. Optimise the questions a priori to maximise classical S (no cheating: fixed with a separate pilot).
- **Power:** SE(S) ≈ 2/√n per combination; S = 2.1 vs 2 (one-sided, power 0.8) ⇒ ~2,500 trials per combination, ~10,000 in total. Feasible online.
- **Value:** it turns H1 into a number with an exact theoretical bound. Any "field" correlation that fits within \|S\| ≤ 2 is explained by common origin.
- **E8-A status (2026-12-10, simulation, repo `code/E8/` and `results/E8/`):** 13 ground-truth models × 1,000 replicates of 10,000 trials. Local ones (common origin, noise, memory, shared output) → S ≤ 2, false S>2 ≈ 5 % at the boundary (nominal). Quantum control S = 2.83 and S = 2.1 detected (power 0.90 at 2,500/combination; 0.8 is reached with ~2,000). Leaks with signalling, biased RNG and postselection (flagged or silent) → flagged as INVALID ≥ 98 %. Optimal PR-box-type leak → flagged only if it exceeds 2√2.
- **E8-A status with a real LLM (2026-12-10, `results/E8/resultado_llm.md`):** two independent instances of Qwen 2.5 1.5B, questions fixed by the pilot (left/right, sun/moon, tea/coffee, yes/no), 10,000 trials, 0 losses. S = −0.38 (CI −0.46 to −0.30), game 45 % wins (local bound 75 %), clean audit. The correlations are the product of each side's biases.
- **What statistics cannot see** (PR leak with S ≤ 2√2, superdeterminism with apparently uniform settings): they give "clean S>2". Design requirements for E8-B: settings generated locally and revealed only after recording the answer, timestamps on both sides, number of trials fixed in advance and lost trials recorded (they count as losses).
- **Fixed analysis:** primary = CHSH game (P(win) ≤ 3/4 local; exact binomial p, valid with memory between trials); secondary = z of S against 2 with bootstrap CI and BF10 (H1: S ~ U(2, 2√2)). Audit (α = 0.01, Bonferroni): no-signalling in marginals, uniformity and independence of settings, losses, S > 2√2.
- **E8-B without participants (2026-12-11, `results/E8/resultado_faseB.md`):** 9 human models (25 pairs × 400): local nulls rejection ≤ 5 %, exact boundary 3 %, S = 2.1 power 0.88, per-call leak INVALID 99 %, PR leak invisible (design only). Lapses: margin of S = 2.1 over 3/4 = 0.0125; with ≥ 1 % lapses counted as losses, power 0 at any N; with a local coin, 1 % already triples N. Amendment 1: untimed, forced response, no feedback, seals before the exchange. Client `code/E8/humanos/cliente.html` + `ingesta.py`, tested.
- **Bridge and bottleneck (2026-12-15, issue #73):** E8 is the one design in the programme whose bound holds for every classical common cause, local or background: a background field acting as a shared cause on both sides still gives \|S\| ≤ 2 (P(win) ≤ 3/4). So it tests the same claim under both readings of the common field, and a result above the bound would bear on Line A as a whole, not only on the local version. The bottleneck is the human phase: with ≥ 1 % lapses counted as losses, power is 0 at any N (see E8-B above), so E8-B only runs once a pilot shows a lapse rate well below 1 %.
- **LLM agents that know the game (2026-12-11):** Qwen2.5 3B/7B, explicit CHSH rules, without a pact or with a pact drafted by the model itself (10 per model), 10,000 trials per condition. P(win): 3B 0.40 / 0.35 (max. 0.75), 7B 0.26 / 0.30 (max. 0.65). 0/20 pacts exceed 0.75; 17/20 answer their own input (25 %). They coordinate the execution, not the strategy.

## E9. Synergy and integration in dyads (H9, €0, reuses E3.0)
- **Data:** Enophones and EMBRACE (see E3.0).
- **Metrics:** O-information (Rosas 2019, Gaussian estimator) on per-channel AEC of both members; ΦID/ΦR as a proxy for integration of the pair and of each individual.
- **Contrasts:** real dyads vs pseudo-dyads, interaction vs rest; dyad Φ vs max(individual Φ).
- **Caution:** with 4 channels per person, the Φ proxy is poor: exploratory result. Preregister band, window and estimator.

## E10. Collective ignition in agent swarms (H10, ~€10-30 API)
- **Design:** N = 4, 8, 16 LLM agents with a shared board of limited capacity (k entries per round). Inject a signal into one agent with graded strength (confidence or evidence, 10 levels). Measure the proportion of agents that adopt it after R rounds.
- **Control:** same agents without a board (neighbours only) and a board with no capacity limit.
- **Prediction:** sigmoid with a sharp threshold only with a limited board; the threshold drops with N.
- **Analysis:** sigmoid vs linear fit (ΔAIC), preregistered. Models from different families to rule out a single-model effect.
- **Result (2026-12-10, `results/E10/`, €0):** Qwen2.5-0.5B-Instruct and SmolLM2-360M-Instruct, k = 2, R = 4, 10 replicates, 1,800 trials. Primary (adoption): 0/18 cells with a sharp threshold; adoption almost flat against signal strength (0.2-0.8). Secondary (mean P(B)): only SmolLM2 with a limited board shows a sigmoid (ΔAIC up to 208) but with amplitude 0.12 (< 0.3). Null at this scale: small agents do not condition their choice on others' confidence.
- **Scale extension (2026-12-11, `results/E10/scale3b/`, €0):** Qwen2.5-3B, Llama-3.2-3B and Gemma-3-4B, same design, 5 replicates, 1,350 trials. Primary: Qwen meets H10a (threshold in `limited` N = 8 and 16, clean controls; ΔAIC 40 and 24); Llama 0/9 (graded response); Gemma threshold in `limited` N = 8/16 but also in `unlimited` N = 16 (fails control). With the interior-x0 rule only Qwen N = 8 remains (x0 = 95.4). The threshold is set by competition for the board (agents post 95-100 % confidence) and rises with N (+5 per log2 N): H10b not supported. Next: ≥ 7B or sweep k.

## E11. Exogenous controls for E3 (H12, add to E3)
- **Covariates:** Kp index (GFZ Potsdam, hourly), 50 Hz amplitude in each recording, local time, temperature.
- **Extra null:** pseudo-pairs shifted by ±24 h and ±7 days (same state, different moment). Simultaneous excess = common driver or real effect; only what survives the covariates counts.
- **H11:** no experiment needed; any effect in (c)/(d) that survives cannot be attributed to an EM field.

## E12. Physarum and unlimited associative learning (H13, optional, ~€30)
- **Material:** *Physarum polycephalum* culture (school kit), agar, oat flakes, box with humidity/temperature control and time-lapse camera.
- **Phase 1:** replicate Saigusa's anticipation (3 dry pulses at a fixed interval; measure spontaneous slowdown at the 4th).
- **Phase 2:** second-order and compound-stimulus conditioning (UAL criteria). Unpaired control plates.
- **Value:** minimal marker without neurons and without language; contrasts the criteria applied to LLMs with a non-human organism.

## E13. Habituation without neurons: reanalysis of public *Physarum* data (H14, €0, CPU) — DONE 2026-12-11
- **Line:** B (basal cognition). Preregistration fixed before analysis ([preregistro/E13-physarum-habituation-reanalysis.md](../preregistro/E13-physarum-habituation-reanalysis.md), PR #35).
- **Data:** Boisseau 2016 (quinine and caffeine, 3,662 rows, Zenodo 4943324) and Vogel & Dussutour 2016 (salt: 5-day habituation, recovery, transfer by fusion; Zenodo 4990580).
- **Result:** H14 as preregistered is **not met**. With salt, decrement (−0.16 ln/day, p < 10⁻⁵⁰) and spontaneous recovery (day 9 equivalent to naive) replicate cleanly. With quinine there is decrement and recovery; caffeine is not a repellent on crossing time (crossed faster than agar from day 1). The preregistered specificity contrast was misspecified (it compared two different bridges); the correct contrast against naive plasmodia supports specificity only weakly (n = 18).
- **H14b** (step vs gradual per individual): not evaluable; the test also labels the agar control as "step".
- **H14c** (transfer by fusion): "mixed" by the rule, mostly graded: crossing time falls with the habituated fraction (38 → 26 min) and saturates around 2/3. Fits absorbed salt as the carrier (Boussard 2019).
- **Results:** [results/E13/](../results/E13/README.md). Next useful step: raw *Stentor* (Rajan 2023) or anticipation (Saigusa) data if they appear in a reachable repository; E12 still needs an own culture.

## Current priorities (audit 2026-12-13)
Superseded on 2026-12-14 by the active-line cap in [01 Action plan](01-plan-de-accion.md#active-lines-2026-12-15): four active lines, the rest parked with a reopening criterion; replaced on 2026-12-15 by the lead programme and six active lines chosen by the human researcher.

The original order (E4 → E8-A → E1 → E7 → E3.0 + E9 → E10 → E5 → E3 (+E11) → E6 → E8-B → E12 → E2) is complete except for what needs hardware, participants or unpublished data. Open items, by priority:
- **Line A (background field, [11 Background field](11-background-field.md)):** 1) E1 with GCP 2: add scheduled events every quarter (GCP 1 closed on 2026-04-03). 2) E2: wait for the multisite Ganzfeld. 3) E16: only with a dream source carrying daily timestamps. 4) E8-B: needs a pilot and 25 pairs. Tests of the local version (E3, E9, E10 amendment 2, E11) drop in priority: a null does not touch the background field.
- **Line B (AI-human minds):** 1) E7 with Gemma-4-26B-A4B and a VLM. 2) E4 with ≥ 26B. 3) E5: localisation from activations (exploratory). 4) E10 with ≥ 7B or a sweep of k. 5) E12 optional (wet lab).

## E14. Analytic idealism, filter auxiliary: self-transcendence vs brain activity and complexity (H16, €0, public data) — DONE 2026-12-11
- **Line:** A (metaphysical level). Rationale: [10 Analytic idealism](10-analytic-idealism-testability.md).
- **Data:** open EEG of 35 people who inhaled DMT in natural settings, with 5D-ASC, NDE and MEQ scales (Zenodo 3992359).
- **Test:** between-person rank correlation of a self-transcendence composite with the DMT-vs-baseline change in broadband power (activity) and Lempel-Ziv complexity. Filter account: negative/non-positive; entropic physicalism: positive on complexity.
- **Preregistration:** [preregistro/E14-analytic-idealism-filter-dmt.md](../preregistro/E14-analytic-idealism-filter-dmt.md).
- **Result:** H16 not supported. Self-transcendence does not track Δ power (ρ 0.10, BF10 0.25) or Δ complexity (ρ −0.03, BF10 0.22), n = 34; robust to every preregistered variant. Group level: more non-alpha power under DMT (27/34), not less. [results/E14/](../results/E14/README.md)
- **Amendment 1 (meditation, ds001787, 24 people, 930 probes) — DONE:** deeper moments show less EEG power (β −0.12 SD per depth point, Holm p 5×10⁻⁵) and not less complexity (β +0.05, p 0.18). Consistent with the filter direction on activity but non-discriminating, as preregistered; mind wandering shows the mirror pattern. [Preregistration](../preregistro/E14-amendment1-meditation.md) · [results](../results/E14/amendment1/README.md)

## E15. NDE profile invariance across language, culture and the pre-1976 template (H17, €0, public data) — DONE 2026-12-12
- **Line:** A (phenomenological level). Do the "constants" of near-death experiences survive control for language, culture and exposure to Moody's 1975 template?
- **Data:** TidyTuesday 2026-07-21 copy of NDERF metadata (589 records: experience and submission dates, language, AI-detected country, Greyson score, 8 AI-coded features; no narrative text).
- **Preregistration:** [preregistro/E15-nde-phenomenology-invariance.md](../preregistro/E15-nde-phenomenology-invariance.md).
- **Result:** n = 512. Era (123 pre-1976), language (35 non-English) and culture (45 non-Western) contrasts are all **inconclusive**: no Holm-significant difference, omnibus p 0.25-0.49; equivalence only for 9/10 outcomes on era (OBE +9 pp misses). Exploratory (cut at 1980): more OBE before 1980 (+14 pp, Holm p 0.04), the opposite of template inflation. Submission dates missing in 79 % and the Greyson field looks incomplete. H17 unchanged. Own LLM coding of narratives (E15b) needs the NDERF site, not reachable here. [results/E15/](../results/E15/README.md)

## E16. Dreams before unforeseen global events (H18, €0, public data) — NOT EVALUABLE 2026-12-12
- **Line:** A (precognition). 23 sudden events fixed in advance with descriptions; dated dream reports from the Sleep and Dream Database (Zenodo 18076716). Pre-event vs baseline semantic similarity, with post-event incorporation as positive control and a specificity contrast.
- **Preregistration:** [preregistro/E16-dreams-before-unforeseen-events.md](../preregistro/E16-dreams-before-unforeseen-events.md).
- **Result:** not evaluable. 30,837 usable reports, but SDDb dates cluster on survey days: only 1 of 23 events has ≥ 10 reports in the week before and ≥ 10 in the two weeks after. Windows were not widened. Needs a dense, independently time-stamped dream source. [results/E16/](../results/E16/README.md)

## E17. Φ scalability and emergence criteria (H19, €0, simulation) — DONE 2026-12-12
- **Line:** A (theoretical): can integration (Φ) or emergence (Ψ) license "this large system is one mind"? Exact IIT 4.0 Φ on small networks vs proxies; proxies on large lattice, expander, modular, random and spatial networks; Rosas' Ψ on Ising and majority-vote systems with positive and negative controls. Distinct from E10 (no LLMs; tests the criteria, not a swarm).
- **Preregistration:** [preregistro/E17-phi-scalability-emergence.md](../preregistro/E17-phi-scalability-emergence.md).
- **Result:** (A) exact IIT 4.0 Φ on 160 random networks (n 3-6): no proxy adequate (best Φ_R ρ 0.47); exact Φ grows ~×6 in time per unit (174 s at n = 7). (B) on 16-512-node networks, Φ_R ranks the random expander above the modular brain-like network at every size and grows ~linearly with N; total correlation is highest in the ring lattice. (C) Ψ validated with controls; not positive for Ising (no false positive), but 0 for minimal majority-vote collectives (frozen consensus). Against H19 for Φ: 10-20 % → 5-10 %. [results/E17/](../results/E17/README.md)

## E18. Background-field signatures in RNG networks (Line A, H20, €0)
- **Model:** a background field independent of the number of minds ([11 Background field](11-background-field.md)). Testable only if it varies in time or has cosmic structure.
- **Design (preregistered before download, `preregistro/E18-background-field-rng.md`, merged as E15 in PR #45 and renumbered after a collision):** BG1 = zero-lag vs 1-300 s lagged pairwise correlation between distant GCP 1 eggs (1,000 random days 1998-2025); BG2 = sidereal modulation with solar and anti-sidereal controls in GCP 1, replicated in GCP 2.
- **Result (2026-12-11, `results/E18/`):** BG1 null, the zero-lag excess is slightly negative (−1.4 × 10⁻⁵, CI −2.6 to −0.2 × 10⁻⁵; probably technical, also visible as negative nulls in E1). BG2 null in GCP 1 (p 0.42) and GCP 2 (p 0.66), no phase agreement. With E3-P (simultaneous brains, null), a time-varying background field is constrained from both detectors and brains; a constant one, or one acting only through a brain filter (E14), is not reached.


## E19. Phenomenology across drug mechanisms: LLM coding of Erowid reports (H21, €0, public data) — DONE 2026-12-12
- **Line:** A (phenomenological; background-field / filter reading). E15b of the plan. Does the core profile (unity, ego dissolution, entities, out-of-body, light…) converge across serotonergic, dissociative, κ-opioid and deliriant routes, or is it mechanism-specific?
- **Data:** Hugging Face `LeData/erowid-experiences` (1,664 reports); 628 single-substance reports coded by Qwen2.5-3B, validated by Llama-3.2-3B (κ ≥ 0.4 gate) on 150.
- **Preregistration:** [preregistro/E19-erowid-phenomenology-mechanism.md](../preregistro/E19-erowid-phenomenology-mechanism.md).
- **Result:** instrument valid for 6/11 features (κ 0.41-0.70; unity, entities, light, ineffable, deceased excluded); positive control passes (mystical core 14 % vs 0.3 % in controls). **Mechanism-specific**: omnibus p 0.0005; ego dissolution 32 % with salvia vs 5 % with deliriants (Holm p 0.0005). Without deliriants, borderline (p 0.053). NDE-like features most frequent with dissociatives. H21 10-25 % → 5-15 %. [results/E19/](../results/E19/README.md)

## E20. Qualia spaces as enriched categories: triangle inequality and asymmetry (H22, €0, public data) — DONE 2026-12-14
- **Line:** A, mathematical-foundations sub-line ([12 Mathematical foundations](12-mathematical-foundations.md)). Fixes the formal language for the background-field model before more data are spent.
- **Question:** do human similarity data satisfy the Lawvere-metric axioms (zero self-distance, triangle inequality) assumed by the categorical approach to qualia, and are they asymmetric?
- **Data:** colour similarity (OSF 9xwr2, per participant, ordered pairs), Rothkopf Morse and Miller-Nicely consonant confusions. Used in E7 only as symmetrised averages; no asymmetry or triangle statistic computed (declared).
- **Preregistration:** [preregistro/E20-qualia-enriched-category.md](../preregistro/E20-qualia-enriched-category.md).
- **Result:** H22 met. Triangle inequality holds within noise (colour 0.004 % significant violations, Morse 3.0 %); Morse asymmetric (p < 0.0005, optimistic: noise model too narrow). Colour order information absent (H22b not evaluable there); consonants not evaluable (only a symmetrised similarity is public). [results/E20/](../results/E20/README.md)

## E21. Variance channel of a shared background field in GCP 1 (H23, €0, public data) — DONE 2026-12-14
- **Origin:** Lean-checked result (formal/): behind the GCP XOR mask a shared bias field is invisible in the mean (E18's BG1 is exactly zero for it) and survives only as cross-egg co-modulation of variance.
- **Test:** zero-lag minus lagged (1-300 s) cross-egg covariance of z² − 1 in 1,000 fresh GCP 1 days (not used in E18).
- **Preregistration:** [preregistro/E21-variance-channel-gcp.md](../preregistro/E21-variance-channel-gcp.md); amendment 1 (identifiability, two routes) before the test.
- **Result:** null. Day excess −1.0 × 10⁻⁵ (CI −3.5 to 1.5 × 10⁻⁵), p 0.77. Bound: fast (< 300 s) rms shared raw-bit bias e ≤ 0.029 (CV 1). Holds for alternating-mask eggs; slow variation and Mindsong mean effects not covered. Pre-XOR raw bits (not public) would go further. [results/E21/](../results/E21/README.md)

## E22. Latent prediction vs pixel reconstruction in shared human-machine geometry (H24, €0, public data, Line B, E7 amendment 3) — PREREGISTERED 2026-12-15, NOT RUN
- **Question:** E7 found that language-free DINOv2 shares graded structure with humans but does not align item to item. Does the training objective matter? I-JEPA and MAE checkpoints share ViT-H/14 and ImageNet-1k and differ only in predicting latents vs pixels.
- **Test:** partial RSA with humans (colour | CIELAB + RGB + random ViT-H; objects | GloVe + word2vec + random ViT-H), paired bootstrap of I-JEPA − MAE; GW top-1 with sequential null. Rules J1-J4; rule 9 and 12 sections in the preregistration.
- **Preregistration:** [preregistro/E22-E7-amendment3-jepa.md](../preregistro/E22-E7-amendment3-jepa.md). Waiting for a go from the human contributor before computing any matrix.
- **Watched:** 360°-JEPA (latent prediction along physical rays, 2026) announced code and weights; if released before the run, added as an exploratory pair.

## E23. Composition of qualia geometries across domains (H25, €0, lead programme "geometry of experience") — PREREGISTERED 2026-12-15, NOT RUN
- **Question:** do compound experiences have a geometry predictable from their components (Lawvere tensor r = 1, categorical product r = ∞, or Minkowski r between)?
- **Test:** factorial A × B similarity data in two domain pairs (one cross-modal): decomposability contrasts and cross-validated Minkowski fit vs a free interaction model. Lean lemmas (F9) before data. If public data are lacking, waits for E24 phase B.
- **Preregistration:** [preregistro/E23-qualia-geometry-composition.md](../preregistro/E23-qualia-geometry-composition.md).

## E24. Shared geometry on novel artificial stimuli (H26, €0 phase A, Line B) — PREREGISTERED 2026-12-15, NOT RUN
- **Question:** without shared language or culture, does relational geometry converge between models trained only on the stimuli and pretrained vision models, beyond the generator, and (phase B) with humans?
- **Test:** CPPN textures (G1) with two control generators (Gabor mixtures, warped G1); partial RSA controlling for generator latents and pixels; GW. Phase B (human triplets) waits for participants and ethics.
- **Preregistration:** [preregistro/E24-novel-artificial-stimuli.md](../preregistro/E24-novel-artificial-stimuli.md).

## E25. Adversarial controls for E7 (H27, €0, Line B) — PREREGISTERED 2026-12-15, NOT RUN
- **Question:** can E7's alignment be manufactured? Controls: shuffled-label word2vec, a synthetic corpus with planted random geometry (pipeline false-positive rate), models trained only on the test domain's statistics.
- **Preregistration:** [preregistro/E25-E7-adversarial-controls.md](../preregistro/E25-E7-adversarial-controls.md).

## E26. Variance-channel replication (H28, €0, Line A) — DONE 2026-12-16
- **Question:** does E21's null replicate on independent data? GCP 2 raw data are not public, so 1,000 GCP 1 days disjoint from E21 (independent in time, not in network), frozen E21 pipeline and two-route check.
- **Preregistration:** [preregistro/E26-variance-channel-replication.md](../preregistro/E26-variance-channel-replication.md).
- **Result (2026-12-16, [results/E26](../results/E26/README.md)):** null, p 0.42 (1,000 disjoint days, two-route check passed); fast shared bias e ≤ 0.034 (E21 + E26 pooled, exploratory: 0.029). With E21, the variance route is closed for GCP 1 (preregistered rule). F7 ([12 §9](12-mathematical-foundations.md)) lists what no RNG-network observable can decide; F8 ([results/F8](../results/F8/README.md)) gives the fixed-marginal CHSH bound (E8-A inside).

## E27. Detection without identification in humans, a baseline for E5 (H29, €0, Line B) — PREREGISTERED 2026-12-15, NOT RUN
- **Question:** do public masking/attentional-blink data show detection above chance with identification at chance, as E5 does in models?
- **Preregistration:** [preregistro/E27-human-report-gating.md](../preregistro/E27-human-report-gating.md).

## E28. Sleep-transition replication on HMC (H30, €0, Line B) — PREREGISTERED 2026-12-15, NOT RUN
- **Question:** does E6's trajectory turn ~7 min before scored sleep onset replicate on a second public dataset (HMC, 151 clinical PSGs) with the frozen pipeline?
- **Preregistration:** [preregistro/E28-sleep-transition-replication.md](../preregistro/E28-sleep-transition-replication.md).

## E29. Information geometry of the introspection channel (H31, €0, Line B) — PREREGISTERED 2026-12-15, BEFORE E5 AMENDMENT 5
- **Question:** is the E5 profile that of a lossy channel with a last-layer bottleneck? Four predictions (DPI bound on identification, localisation readable mid-network, quantisation lowers capacity, detection survives low capacity) scored on E5 amendment 5.
- **Preregistration:** [preregistro/E29-introspection-channel.md](../preregistro/E29-introspection-channel.md).
