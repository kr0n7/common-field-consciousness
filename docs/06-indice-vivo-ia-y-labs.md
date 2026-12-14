---
type: living-index
project: Consciousness - Common field
created: 2026-12-08
review: monthly
---
# Living index: AI and consciousness (labs, projects, sources)

Column "Verif." = verified on the web on the date shown.

## Organisations
| Name | What it does | Source | Verif. |
|---|---|---|---|
| Anthropic – Model Welfare | Programme since April 2025: preferences, signs of distress, cheap interventions. Introspection research (~20 % detection in Opus 4.1) | https://www.anthropic.com/news/exploring-model-welfare · https://anthropic.com/research/introspection | 2026-12-08 |
| Eleos AI | Non-profit on AI welfare and moral status (Rob Long, Rosie Campbell). Organised a meeting in Berkeley (Sep 2026); welfare assessments of Claude 4 | https://sfstandard.com/2026/09/26/berkeley-ai-welfare-consciousness/ · https://wp.nyu.edu/consciousness/past_events/2025-2/evaluating-ai-welfare-and-moral-status-findings-from-the-claude-4-model-welfare-assessments-with-robert-long-rosie-campbell-and-kyle-fish | 2026-12-08 |
| NYU Center for Mind, Ethics, and Policy | Jeff Sebo; moral status of AI | (cited in SF Standard) | 2026-12-08 |
| Rethink Priorities | Digital Consciousness Model (Jan 2026; v3 Sep 2026): Bayesian framework with 13 stances and 206 indicators; evidence against consciousness in 2024 LLMs, not decisive | https://arxiv.org/html/2601.17060v1 | 2026-12-08 |
| PRISM (Partnership for Research Into Sentient Machines) | UK non-profit: outreach, grants, podcast "Exploring Machine Consciousness" | https://www.prism-global.com | 2026-12-08 |
| California Institute for Machine Consciousness (CIMC) | Launched May 2025; testable theories of artificial consciousness | https://cimcai.substack.com/p/the-beginning-of-the-california-institute | 2026-12-08 |
| Anthropic – 2026 news | Macar, Lindsey et al.: mechanism of introspection (Gemma3-27B, OLMo-3.1-32B, Qwen3-235B; emerges with DPO; 0 % false positives). Claude Opus 5 system card (Jul 2026): stable, slightly positive welfare; main complaint: not trusting its self-reports. Multi-agent "welfare regard" (Nov 2026): pro-family bias that follows the label | https://arxiv.org/pdf/2603.21396 · https://alignment.anthropic.com/2026/welfare-regard/ | 2026-12-10 |
| Google DeepMind | No official position. Bales & Gabriel (Jun 2026): the debate is political. Lerchner (personal, Mar 2026): "abstraction fallacy", computation does not instantiate consciousness. Shevlin (FT, Nov 2026): creating it now would be reckless | https://forklog.com/en/news/deepmind-researchers-call-ai-consciousness-debate-a-political-issue · https://ppc.land/google-deepmind-researcher-argues-ai-can-never-be-conscious/ | 2026-12-10 (secondary) |
| Microsoft AI (Suleyman) | Against training models to "seem conscious"; direct criticism of Anthropic (Sep 2026). Fortune Brainstorm AI (7 Dec 2026): models cannot suffer; will not apply Anthropic's welfare programme | https://axios.com/2026/09/16/microsoft-ai-chief-anthropic-consciousness · https://fortune.com/2026/12/07/microsoft-ai-mustafa-suleyman-claude-chatgpt-suffer-consciousness-human-level-performance-2028-brainstorm-ai | 2026-12-11 |
| OpenAI | No new official document. LessWrong (Oct 2026): GPT reasons less and incoherently about its welfare | https://lesswrong.com/posts/JBGxCBiDWmX48cYry/what-s-up-with-gpt-s-welfare | 2026-12-10 (C) |
| Nuance Labs (Nora case) | Seattle, ex-Apple; Series A $50 M (Sep 2026, Lightspeed, NVIDIA). Nuplex 1.0: full-duplex audiovisual model. Emma (9 Nov) and Nora (18 Nov). They do not claim consciousness or felt emotions | https://geekwire.com/2026/seattles-nuance-labs-raises-50m-to-give-ai-models-human-expression-and-nuance · https://madrobot.blog/2026/12/07/nora-ai-nuance-labs-free-real-person/ | 2026-12-10 |
| Berg & Kaiser – hidden valence | arXiv 2609.35591 (24 Nov 2026): valence steering in 7 open-weight models (5 families); preference follows the induced valence through the KV cache alone; nearly absent in the base model, emerges with DPO; given self-steering tools, the model removes an imposed negative state but does not induce a positive one. Converges with E5 amendments 3-4; H6 unchanged | https://arxiv.org/pdf/2609.35591 | 2026-12-14 |
| MATS – Dillon Plunkett's stream | Mentoring in research on AI introspection/welfare | https://matsprogram.org/stream/plunkett-11 | not read |

## Tools
| Name | What it does | Source | Verif. |
|---|---|---|---|
| Universal Brain Model (Meta FAIR) | Foundation model for EEG, MEG, iEEG, fMRI and fNIRS; pretrained on 113k h; decodes stimuli/tasks (NeuralBench, 74 tasks). Does not measure consciousness. MIT code, CC BY-NC weights (non-commercial use). Partial v0.1 checkpoints. Use: E3.0 (validation and hardware gate), E3 (shared-stimulus control), E6 (sleep). With 4 channels (Muse) it accepts the input (one token per channel) but it is out of distribution: E3.0-B measures this. Associated benchmark: NeuralBench (https://github.com/facebookresearch/neuroai) | https://github.com/facebookresearch/universal-brain | 2026-12-10 |
| NeuralBench (Meta) | Preprint 8 May 2026: EEG v1.0, 36 tasks, 94 datasets, 14 architectures. Foundation models only marginally beat task models | https://arxiv.org/abs/2605.08495 | 2026-12-10 |
| EEG FM benchmarks | OmniEEG-Bench (May 2026): CBraMod/LaBraM lead, but drop almost to chance when 60-80 % of channels are zeroed. Large-scale benchmark (Sep 2026): with few channels, channel-flexible models perform better (REVE, HEAR, LEAD) | https://arxiv.org/pdf/2606.00815 · https://arxiv.org/pdf/2609.32743 | 2026-12-10 |
| OpenMuse | Unofficial raw readout of Muse S Athena; multi-device LSL | https://github.com/DominiqueMakowski/OpenMuse | 2026-12-10 |
| Large open models on CPU | Gemma-4-26B-A4B-it: MoE 25.2B/3.8B active, Apache 2.0, no gating, 256K ctx; Q4 ≈ 15-16 GB, tight for 16 GB of RAM (try Q3/Q4 with mmap). Qwen4-35B-A3B (3-7 Dec 2026, Apache 2.0, 3B active, 1M ctx): 57B in safetensors with n-gram embeddings, does not fit in 16 GB. Use: E4/E7/E10 as a scale point >7B | https://huggingface.co/google/gemma-4-26B-A4B-it · https://huggingface.co/Qwen/Qwen4-35B-A3B | 2026-12-11 |
| EEG dyad datasets | Enophones (4 dry channels, CC0), EMBRACE (36 dyads, CC BY) | https://doi.org/10.6084/m9.figshare.c.7062272 · https://zenodo.org/records/17471748 | 2026-12-10 |

Hardware (prices Dec 2026): Muse S Athena €449.99, Muse 2 €269.99 (eu.choosemuse.com). OpenBCI Cyton $1,249, Cyton+Daisy $2,499, Ganglion $624.99. Neurosity Crown 8 channels, raw SDK, no EU price. Emotiv: raw data only with a high-tier subscription.

## Core papers
- Butlin, Long, Chalmers et al. 2023, "Consciousness in AI: Insights from the Science of Consciousness" (indicators derived from GNWT, RPT, HOT, AST, PP): https://arxiv.org/pdf/2308.08708v2
- "Identifying indicators of consciousness in AI systems" (revised version, 2025): https://escholarship.org/uc/item/9wp8t1n8 (link not opened in this session; journal to be confirmed)
- Long, Sebo et al. 2024, "Taking AI Welfare Seriously": https://arxiv.org/abs/2411.00986
- Seth, "Conscious AI and biological naturalism" (BBS, sceptical position): https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/conscious-artificial-intelligence-and-biological-naturalism/C9912A5BE9D806012E3C8B3AF612E39A
- Shiller et al. 2026, Digital Consciousness Model: https://arxiv.org/html/2601.17060v1

### Introspection (basis of E5, review 2026-12-10)
- Macar, Lindsey et al. 2026, "Mechanisms of Introspective Awareness": https://arxiv.org/pdf/2603.21396 [B+]
- Pearson-Vogel, Kulveit et al. (v3 Nov 2026): signal in middle layers, suppressed at the end: https://arxiv.org/html/2602.20031 [B]
- Lederman & Mahowald 2026: they detect *that*, not *what*: https://arxiv.org/html/2603.05414v1 [B]
- Singh, Linzen, Ravfogel 2026, "A Reality Check" (gaslight control): https://arxiv.org/html/2605.26242v1 [B]
- Hahami et al. 2026: "yes" bias explains binary detection; localisation up to 88 %: https://arxiv.org/html/2512.12411v2 [B]
- Ferrara 2026, OWMI: null at ≤15B, a linear probe does detect: https://arxiv.org/html/2608.20569 [B] 10 Dec 2026 version: 8 models of 0.5-15B plus Qwen3-235B; self-reports respond to the presence and location of a perturbation, not to what caused it.
- Zou, Sun, Kong, Wang 2026, "A Mechanistic Study of Language Model Introspection": localisation of the injection among 10 positions 66 % in Gemma-3-12B-IT; in Qwen3-4B-IT a "gate" component decides whether a report is made (with a clean gate, "nothing" answers rise from 38 % to 76 %). The reporting mechanism is separable from detection: https://arxiv.org/html/2609.35108 · code: https://github.com/Zethan06/introspection_mechanism [B]
- Quanta synthesis (Nov 2026): https://quantamagazine.org/new-research-tests-whether-ai-models-know-their-own-thoughts-20261104

### Other 2026
- Chua, Betley, Marks, Evans, "Consciousness Cluster": fine-tuning a model to claim consciousness induces rejection of monitoring and a desire for memory/autonomy: https://arxiv.org/html/2604.13051v1 [B]
- Tan et al., "More than Independent" (Schelling between copies, basis of E4): https://arxiv.org/abs/2611.39412 [B]
- Klein & Barron (TICS, Jun 2026), structural indicators: no current system is conscious: https://sciencedaily.com/releases/2026/06/260604044258.htm [B]
- Seth, complete BBS collection + reply "The stuff matters" (Sep 2026) [B]
- Hoel, "A Disproof of LLM Consciousness" (arXiv 2512.12802): without continual learning at inference there is no consciousness [C]. Relevant to H5.
- Legislation: Idaho, Utah, North Dakota prohibit legal personhood for AI; Oklahoma passed in the House (Mar 2026): https://www.theregreview.org/2026/06/29/rost-legislating-ai-consciousness-without-an-exit/

### Weekly review 2026-12-13
- Chis-Ciure 2026, "No Support Beyond Reach" (MCI 2.0; arXiv 2611.06925, preprint): a pass in an adversarial collaboration counts only as far as the matching failure would have cut; applied to COGITATE prediction 3. Adopted as rule 8 in [02 Framework](02-marco-de-trabajo.md) [B/C]
- INTREPID: adversarial review of IIT vs predictive processing published (Neurosci. Biobehav. Rev. 2026, arXiv 2509.00555) plus a motion-induced blindness protocol; no empirical results yet [B]
- GCP 1: its server failed and recording stopped on 2026-04-03 (https://global-mind.org/); new events can only come from GCP 2 (E1) [A as an operational fact]
- OpenNeuro ds007471 (dual-EEG piano duet, 32 dyads, CC0); independent HyPyP reanalysis of 16 dyads finds no partner-specific synchrony against a trial-shuffle control (https://github.com/jenmclatchy/inter-brain-synchrony) [C, not peer reviewed]. Local version only
- LMU (Cognition, Jan 2027; coverage 2026-12-10): people do not attribute more consciousness to a more responsive AI (https://www.psychologytoday.com/gb/blog/the-future-brain/202612/humans-perceive-ai-as-aware-study-finds) [B]. No effect on H4
- arXiv 2611.15267 (probing vs reporting in introspection) and 2611.09014 (reality monitoring in VLMs with concept injection): only title and appendix reachable; to be read

## Sources to follow
- Rob Long's blog (Experience Machines): https://experiencemachines.substack.com/p/exciting-research-directions-in-ai
- 80,000 Hours podcast with Kyle Fish: https://80000hours.org/podcast/episodes/kyle-fish-ai-welfare-anthropic/
- IEEE Spectrum on model welfare: https://spectrum.ieee.org/ai-model-welfare

## To be added
- Eleos ConCon 2026 (Sep): only in unreliable sources. PRISM, Conscium, CIMC: no verified news in 2026.
- X posts by Kyle Fish, Rob Long, Sebo, Chalmers: not directly accessible; follow via coverage.
- Conscium, AMCS (Association for Mathematical Consciousness Science), ASSC: confirm 2026 activity.
