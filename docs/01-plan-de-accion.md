---
type: plan
project: Consciousness - Common field
created: 2026-12-08
---
# Action plan

Roles: human researcher = human interface (embodied experiments, phenomenological judgement, decisions). AI = AI interface (search, synthesis, statistics, protocol design, literature monitoring).

## Phase 0. Foundations (weeks 1-2)
- [ ] Review [02 Framework](02-marco-de-trabajo.md) and set initial credences in [07 Credence log](07-registro-de-credencias.md) (before reading more, to measure one's own bias).
- [ ] Create an OSF account (osf.io) for preregistrations.
- [ ] Read 3 core texts: Seth & Bayne 2022 (review of theories), COGITATE 2025 (Nature), Butlin et al. 2023 (indicators in AI).

## Phase 1. Cheap experiments with strong controls (months 1-2)
- [x] E4 (AI, multi-instance): shows how "common origin" manufactures correlations that look like a field. Cost €0. It is the conceptual control for everything else. Run 2026-12-10 with Qwen 1.5B, Llama 1B and Gemma 1B (5,544 calls, CPU): no general self-modelling (lift only in Gemma, +0.09; Qwen −0.23), the partner label does change the answer (H3), at T=0 everything agrees (H4). Pending: models ≥27B and human condition.
- [x] E1 (RNG + intention): amendment 1 done 2026-12-11 on public GCP 1 data (22 preregistered events, 14 valid): empirical p 0.16, BF10 1.47, inconclusive. GCP 2 not evaluable without raw data (ask IONS). The home RNG remains optional.

## Phase 1b. Validation with public data (month 2, €0, CPU)
- [ ] E3.0-A: synchrony pipeline with UBM on public fNIRS dyads, real vs fake pairs.
- [x] E3.0-A2: Enophones run (2026-12-10). Preregistered criterion C not evaluable. With amendment 1 (validated common-artifact control) NOT MET: there is no alpha synchrony beyond the artifact. E3 will use partial AEC and independent devices.
- [x] E3.0-B: hardware gate closed (2026-12-10): muse4 ADEQUATE → 2× Muse S Athena.

## Phase 2. Hardware experiments (months 2-4)
- [ ] E3 (inter-brain synchrony with 2 EEG headbands): only if E1/E4 are closed and E3.0 delivers pipeline and hardware. Uses the UBM layer from [05 Experiments](05-experimentos.md).
- [x] E6 with public data (2026-12-11): sleep-onset inflection ~7 min before (met), no critical slowing; experience vs nothing not decodable (null). Own nights with Muse S: only for wake/sleep and inflection.
- [ ] E2 (home Ganzfeld): needs ~250 sessions to have power; decide whether it is worth it after phase 1.

## Phase 3. AI as a laboratory (ongoing)
- [x] E5: replicate at small scale the introspection test via concept injection in an open-weights model. Done 2026-12-11 on Gemma3-27B Q3 on CPU: detection explained by "yes" bias (corrected null). Amendment 2 (2026-12-12): α 4-6 null; concept present in mid-late layers but erased at output; H2 supported in OLMo-3.1-32B (DPO > SFT), no identification. Amendment 3: the DPO > SFT effect holds at equal α (DPO amplifies, SFT already has a weaker signal). Amendment 4 (4 bits, GPU): DPO > SFT only at α = 4 (α-dependent); SFT already detects beyond noise; localisation among ten sentences fails at the output (constant answer).
- [ ] Maintain [06 Living index: AI and labs](06-indice-vivo-ia-y-labs.md) (monthly review).

## Phase 3b. Own hypotheses (H7-H13, since 2026-12-10)
- [x] E8-A (CHSH with LLMs): pipeline audit, €0. Simulation done 2026-12-10: pipeline validated (repo `code/E8/`, `results/E8/`). Real run 2026-12-10: two instances of Qwen 1.5B, 10,000 trials, S = −0.38, game 45 % (bound 75 %), clean audit.
- [x] E7 (colour alignment by scale): done 2026-12-10 with Qwen2.5 0.5B-7B; alignment > chance from 3B instruct, RSA grows with scale. Amendment 1: the positive survives colorimetry, pixel and colour-name controls; language-free DINOv2 also shares human structure. GW 1000 permutations: CIELAB, Qwen 3B and 7B p ≤ 0.002. Amendment 2 (2026-12-11): the graded geometry generalises to objects, odours and Morse (partial RSA 0.23-0.39), not to consonants; one-to-one GW only for objects with Qwen 7B. Pending: GW of vision controls; next, Gemma-4-26B-A4B on CPU and VLMs.
- [x] E10 (collective ignition in agents): done 2026-12-10 with 0.36-0.5B models; null (0/18 cells with a threshold). 3-4B extension (2026-12-11): Qwen2.5-3B meets H10a, Llama-3.2-3B does not, Gemma-3-4B fails a control; threshold at 95-100 % and it rises with N (H10b not). Next if compute allows: ≥ 7B or vary k.
- [ ] E9 (synergy in public dyads).
- [x] E8-B without participants (2026-12-11): human simulation, power, offline client with seals and ingestion ready; amendment 1 (untimed trials). Variant with 3B/7B LLM agents that know the game: 0/20 pacts > 75 %. Missing: question pilot and 25 pairs.
- [ ] E11 inside E3; E12 optional.
- [x] E13 (2026-12-11, basal cognition with public *Physarum* data): decrement and recovery replicate with salt; specificity weak; transfer by fusion graded. Preregistered H14 not met because of caffeine and a misspecified contrast. Quantum biology (H15): no public data for a direct test; watched.
- [x] E15-E17 (2026-12-12, Line A, preregistration PR 46, results PR 49): NDE profile (NDERF metadata) inconclusive; dreams before events (SDDb) not evaluable; Φ/emergence: Φ proxies do not track exact Φ and reward size (H19 → 5-10 %).
- [x] E18 (2026-12-11, Line A, background field, PR 45/48): simultaneity between distant GCP 1 eggs and sidereal modulation, both null (H20 → 1-3 %).
- [x] E19 (2026-12-12, PR 50/53): Erowid reports coded with an own LLM; mechanism-specific profile (H21 → 5-15 %).
- [ ] Mathematical foundations (line A, opened 2026-12-14, plan only): formal programme F1-F6 (undetectability lemma for a background field, escape routes, sheaf vs cosheaf for 1 = 10, collapse-based dynamical-relevance bound, substitution audit, Hoffman/structural-idealism audit) and E20/H22 (enriched-category axioms on public qualia data, preregistered). Tasks T1-T8 in [12 Mathematical foundations](12-mathematical-foundations.md). 2026-12-14 first block done: E20 (H22 met), F1/F3/N1 proved in Lean (formal/), E21/H23 preregistered from the formal result (not run). Pending: F4, F5, F6, E21.
- [ ] Full NDE reports (source not reachable from our environment) and E16 with a dream source carrying daily timestamps.

## Active lines (2026-12-15)
Breadth exceeded human audit capacity (H1-H23, E1-E21 in six days), so on 2026-12-14 the programme was capped at four active lines. **On 2026-12-15 the human researcher explicitly chose to open in parallel the lines proposed in issues #70, #74 and #75, above that cap.** The cap is replaced by: (i) one lead programme (issue #74) that sets the agenda; (ii) every other line keeps a kill criterion and a reopening criterion (rule 12); (iii) audit load is reduced by CI ([13 Reproducibility](13-reproducibility.md), issue #72), synthetic fixtures before real data, and signed interpretation (rule 13). New lines are still proposed to the human researcher before launch.

**Lead programme: a mathematical description of the geometry of experience (issue #74).** Success: a formal description that states in advance which empirical patterns it forbids, and at least one preregistered test that could have refuted it and did not. Failure: composition fails in two domain pairs (E23) or asymmetry does not replicate; then the description is revised down in the open. H1, H3 and the background-field lines keep their credences and reopening criteria but do not set the agenda unless a result moves them.

| Active line | Next step | Closes it (kill) | Supports it |
|---|---|---|---|
| **G. Geometry of experience (lead):** formal core (H22, F1-F6, [12](12-mathematical-foundations.md)) + E23/H25 composition | E23 preregistered: dataset search, Lean composition lemmas; structural-idealism proof check | H25 refuted (composition fails in both pairs) or H22 asymmetry does not replicate | Decomposable and combinable geometry in two domain pairs |
| **E7 cross-substrate geometry (H7)**, pillar of G (Line B) | E25/H27 adversarial controls (gate on E7's claims); E24/H26 novel artificial stimuli, phase A (AI only); E22/H24 run 2026-12-24 (H24 supported by J1 in both domains); Gemma-4-26B and a VLM | Partial RSA at ≥ 26B not above 7B, or E25 K3 (alignment manufacturable) in both domains | Survives E25 and E24 A1 holds across generators |
| **E5 introspection (H6)** + E29/H31 channel predictions + E27/H29 human baseline (Line B) | E29 predictions registered before E5 amendment 5 (localisation from activations); E27 dataset search | Probe localisation at chance and detection does not replicate in a second ≥ 27B family; H31 refuted | Localisation above chance from activations in two families; E27 shows the same profile in humans |
| **Background field: identifiability and replication** (Line A): E21/H23, E26/H28, F7 identifiability map, F8 no-signalling bound. **CLOSED 2026-12-16** (kill criterion met: E26 null, F7 complete, F8 done; reopens with GCP 2 per-device or pre-XOR raw data) | Done: E26 null (p 0.42), F7 map in [12 §9](12-mathematical-foundations.md), F8 bound (E8-A inside) | E26 null → variance route closed for GCP 1; F7 shows every remaining class unidentifiable with public observables | E21 or E26 positive that survives the pair-profile test |
| **E1 with GCP 2 scheduled events (H1)** (Line A) | Add preregistered events each quarter | Pooled BF10 < 1/3 after ≥ 50 preregistered events | Pooled BF10 > 10 with the same rule |
| **E6 sleep transition, replication (H5 context)**: E28/H30 (Line B) | E28 on HMC (151 PSGs), frozen pipeline, synthetic fixture first | H30a not replicated | Turn before onset replicates on a clinical population |

Separation (unchanged): Line A (common field) and Line B (AI and other minds vs human minds) are not mixed. E24 phase B and E23 may share one human data collection; that is a data link only, stated in both preregistrations.

| Parked | Reopens if |
|---|---|
| E2 Ganzfeld (H1) | The multisite Ganzfeld (6 labs) publishes a positive or a usable effect size |
| E3, E3-P, E9, E11 (local synchrony; H9a, H12) | Two EEG devices in separate rooms are available, or a background-field model predicts a local signature |
| E4 multi-instance ≥ 26B | Compute for ≥ 26B is available and E7 keeps its scale trend |
| E6 sleep discontinuity, H1 part (H5) | A decodable "experience vs nothing" EEG marker is published (the trajectory part is active as E28) |
| E8-B CHSH with people (H8) | 25 participant pairs are available (F8 reuses E8-A data meanwhile) |
| E10 collective ignition (H10) | Compute for ≥ 7B swarms, or a published collective-ignition result in agents |
| E12/E13 *Physarum*, H15 quantum biology | Public in vivo microtubule coherence data, or wet-lab access |
| E14 filter auxiliary (H16) | A new public dataset with self-transcendence scales and EEG/MEG |
| E15/E16 (H17, H18) | Full NDE narratives, or a dense daily-timestamped dream source, become reachable |
| E17 Φ/emergence (H19) | Exact Φ beyond ~7 units becomes tractable (GPU or new algorithm) |
| E18 background signatures (H20) | GCP 2 raw data are released |
| E19 Erowid mechanism (H21) | A report corpus coded independently of LLMs |
| Candidates (a)-(e) below | Proposed to the human researcher before launch |

## Phase 4. Synthesis (quarterly)
- [ ] Update credences with what was learned; write a synthesis note each quarter.

## Immediate next steps
1. Set initial credences (10 min).
2. Choose the first experiment: I recommend E4 (free, fast, teaches the main trap).
3. Hardware for E3: decided by E3.0-B with a criterion fixed in advance, not by preference.
4. Default hardware if E3.0-B passes: 2× Muse S Athena (~€900) + OpenMuse (raw readout, multi-device LSL). Before E3: time-synchrony test between headbands.
5. E5 needs a model ≥27B (Gemma3-27B-IT): runs on CPU with a 3-bit GGUF (4 CPUs, 15 GB, ~22 s per trial). At ≤7B the result is consistently null. For E4/E7/E10 the next scale point on CPU is Gemma-4-26B-A4B (3.8B active; see [06 Living index: AI and labs](06-indice-vivo-ia-y-labs.md)).
6. Monitor (monthly review): results of the multisite Ganzfeld (6 labs, data closed Dec 2026), COGITATE phase 2, INTREPID, IONS GCP 2.
7. E3.0 dependencies: Python 3.12, `pip install universal-brain`, ~2 GB of data; runs on CPU or Colab. CC BY-NC weights: non-commercial use only.
8. Line A without hardware (2026-12-11): E3-P done on public hyperscanning (null at rest with separate devices). Next public options: fNIRS hyperscanning with rest (OSF social-touch dataset), and more scheduled events for E1 from GCP 2 (GCP 1 stopped recording on 2026-04-03 after a hosting failure; only GCP 2 yields new events). E10 amendment 2 stopped (2026-12-11, partial data, no inference): it tests the local version, not the background field ([11 Background field](11-background-field.md)).
9. Current priorities (audit 2026-12-13): see "Current priorities" in [05 Experiments](05-experimentos.md#current-priorities-audit-2026-12-13). Candidate new lines (not numbered; proposed before launch): (a) Line A, Bancel's experimenter-selection hypothesis using the public GCP event registry: does the cumulative effect concentrate in events whose parameters were set by the same analyst? (b) Line B, localisation of the injected concept read from activations in E5 (the output fails, the probe does not). (c) Line A, local version: OpenNeuro ds007471 piano duet (32 dyads, task only), low priority under the background-field criterion. (d) Filter mechanism (H15, from Hameroff 2022): does predicted anaesthetic binding to tubulin explain anaesthetic potency (MAC) beyond lipophilicity (Meyer-Overton)? Public structures and MAC tables plus docking on CPU; needs a PDB host allowed in the environment. (e) Audit of a published result in the field with open code and data (rule 11 of the [Framework](02-marco-de-trabajo.md)): reproduce, check paper against code, look for gaps and identifiability; candidates to be located in the literature sweep (GCP analyses, Ganzfeld meta-analyses, COGITATE, Φ calculations).
10. Output format (2026-12-14): each closed result is packaged as a minimal verifiable contribution (short note + code + data + Lean proofs where applicable), with an adversarial review by a different model before release and an open call for refutation.
