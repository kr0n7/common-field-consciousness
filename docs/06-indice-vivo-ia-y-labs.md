---
tipo: indice-vivo
proyecto: Consciencia - Campo común
creado: 2026-12-08
revisión: mensual
---
# Índice vivo: IA y conciencia (labs, proyectos, fuentes)

Columna "Verif." = verificado en la web en la fecha indicada.

## Organizaciones
| Nombre | Qué hace | Fuente | Verif. |
|---|---|---|---|
| Anthropic – Model Welfare | Programa desde abril 2025: preferencias, señales de malestar, intervenciones baratas. Investigación de introspección (~20 % detección en Opus 4.1) | https://www.anthropic.com/news/exploring-model-welfare · https://anthropic.com/research/introspection | 2026-12-08 |
| Eleos AI | ONG sobre bienestar y estatus moral de IA (Rob Long, Rosie Campbell). Organizó encuentro en Berkeley (sep 2026); evaluaciones de bienestar de Claude 4 | https://sfstandard.com/2026/09/26/berkeley-ai-welfare-consciousness/ · https://wp.nyu.edu/consciousness/past_events/2025-2/evaluating-ai-welfare-and-moral-status-findings-from-the-claude-4-model-welfare-assessments-with-robert-long-rosie-campbell-and-kyle-fish | 2026-12-08 |
| NYU Center for Mind, Ethics, and Policy | Jeff Sebo; estatus moral de IA | (citado en SF Standard) | 2026-12-08 |
| Rethink Priorities | Digital Consciousness Model (ene 2026; v3 sep 2026): marco bayesiano con 13 posturas y 206 indicadores; evidencia contra conciencia en LLMs de 2024, no decisiva | https://arxiv.org/html/2601.17060v1 | 2026-12-08 |
| PRISM (Partnership for Research Into Sentient Machines) | ONG británica: divulgación, becas, podcast "Exploring Machine Consciousness" | https://www.prism-global.com | 2026-12-08 |
| California Institute for Machine Consciousness (CIMC) | Lanzado mayo 2025; teorías testables de conciencia artificial | https://cimcai.substack.com/p/the-beginning-of-the-california-institute | 2026-12-08 |
| Anthropic – novedades 2026 | Macar, Lindsey et al.: mecanismo de la introspección (Gemma3-27B, OLMo-3.1-32B, Qwen3-235B; surge con DPO; 0 % falsos positivos). System card Claude Opus 5 (jul 2026): bienestar estable levemente positivo; queja principal: no fiarse de sus autoinformes. "Welfare regard" multiagente (nov 2026): sesgo pro-familia que sigue a la etiqueta | https://arxiv.org/pdf/2603.21396 · https://alignment.anthropic.com/2026/welfare-regard/ | 2026-12-10 |
| Google DeepMind | Sin posición oficial. Bales & Gabriel (jun 2026): el debate es político. Lerchner (personal, mar 2026): "abstraction fallacy", la computación no instancia conciencia. Shevlin (FT, nov 2026): crearla ahora sería imprudente | https://forklog.com/en/news/deepmind-researchers-call-ai-consciousness-debate-a-political-issue · https://ppc.land/google-deepmind-researcher-argues-ai-can-never-be-conscious/ | 2026-12-10 (secundarias) |
| Microsoft AI (Suleyman) | Contra entrenar modelos para "parecer conscientes"; crítica directa a Anthropic (sep 2026). Fortune Brainstorm AI (7 dic 2026): los modelos no pueden sufrir; no aplicará el programa de bienestar de Anthropic | https://axios.com/2026/09/16/microsoft-ai-chief-anthropic-consciousness · https://fortune.com/2026/12/07/microsoft-ai-mustafa-suleyman-claude-chatgpt-suffer-consciousness-human-level-performance-2028-brainstorm-ai | 2026-12-11 |
| OpenAI | Sin documento oficial nuevo. LessWrong (oct 2026): GPT razona menos e incoherentemente sobre su bienestar | https://lesswrong.com/posts/JBGxCBiDWmX48cYry/what-s-up-with-gpt-s-welfare | 2026-12-10 (C) |
| Nuance Labs (caso Nora) | Seattle, ex-Apple; Serie A 50 M$ (sep 2026, Lightspeed, NVIDIA). Nuplex 1.0: modelo audiovisual full-duplex. Emma (9 nov) y Nora (18 nov). No afirman conciencia ni emociones sentidas | https://geekwire.com/2026/seattles-nuance-labs-raises-50m-to-give-ai-models-human-expression-and-nuance · https://madrobot.blog/2026/12/07/nora-ai-nuance-labs-free-real-person/ | 2026-12-10 |
| MATS – línea de Dillon Plunkett | Mentoría en investigación sobre introspección/bienestar de IA | https://matsprogram.org/stream/plunkett-11 | sin leer |

## Herramientas
| Nombre | Qué hace | Fuente | Verif. |
|---|---|---|---|
| Universal Brain Model (Meta FAIR) | Modelo fundacional para EEG, MEG, iEEG, fMRI y fNIRS; preentrenado con 113k h; decodifica estímulos/tareas (NeuralBench, 74 tareas). No mide conciencia. Código MIT, pesos CC BY-NC (uso no comercial). Checkpoints v0.1 parciales. Uso: E3.0 (validación y puerta de hardware), E3 (control de estímulo compartido), E6 (sueño). Con 4 canales (Muse) acepta la entrada (un token por canal) pero es fuera de distribución: lo mide E3.0-B. Benchmark asociado: NeuralBench (https://github.com/facebookresearch/neuroai) | https://github.com/facebookresearch/universal-brain | 2026-12-10 |
| NeuralBench (Meta) | Preprint 8-may-2026: EEG v1.0, 36 tareas, 94 datasets, 14 arquitecturas. Los foundation models solo superan marginalmente a modelos de tarea | https://arxiv.org/abs/2605.08495 | 2026-12-10 |
| Benchmarks de FMs EEG | OmniEEG-Bench (may 2026): CBraMod/LaBraM lideran, pero caen casi a azar anulando 60-80 % de canales. Benchmark a escala (sep 2026): con pocos canales rinden mejor los de canales flexibles (REVE, HEAR, LEAD) | https://arxiv.org/pdf/2606.00815 · https://arxiv.org/pdf/2609.32743 | 2026-12-10 |
| OpenMuse | Lectura cruda no oficial de Muse S Athena; LSL multi-dispositivo | https://github.com/DominiqueMakowski/OpenMuse | 2026-12-10 |
| Modelos abiertos grandes en CPU | Gemma-4-26B-A4B-it: MoE 25,2B/3,8B activos, Apache 2.0, sin gating, 256K ctx; Q4 ≈ 15-16 GB, justo para 16 GB de RAM (probar Q3/Q4 con mmap). Qwen4-35B-A3B (3-7 dic 2026, Apache 2.0, 3B activos, 1M ctx): 57B en safetensors con embeddings n-grama, no cabe en 16 GB. Uso: E4/E7/E10 como punto de escala >7B | https://huggingface.co/google/gemma-4-26B-A4B-it · https://huggingface.co/Qwen/Qwen4-35B-A3B | 2026-12-11 |
| Datasets díadas EEG | Enophones (4 canales secos, CC0), EMBRACE (36 díadas, CC BY) | https://doi.org/10.6084/m9.figshare.c.7062272 · https://zenodo.org/records/17471748 | 2026-12-10 |

Hardware (precios dic 2026): Muse S Athena 449,99 €, Muse 2 269,99 € (eu.choosemuse.com). OpenBCI Cyton 1.249 $, Cyton+Daisy 2.499 $, Ganglion 624,99 $. Neurosity Crown 8 canales, SDK crudo, sin precio UE. Emotiv: crudo solo con suscripción alta.

## Papers núcleo
- Butlin, Long, Chalmers et al. 2023, "Consciousness in AI: Insights from the Science of Consciousness" (indicadores derivados de GNWT, RPT, HOT, AST, PP): https://arxiv.org/pdf/2308.08708v2
- "Identifying indicators of consciousness in AI systems" (versión revisada, 2025): https://escholarship.org/uc/item/9wp8t1n8 (enlace no abierto en esta sesión; pendiente confirmar revista)
- Long, Sebo et al. 2024, "Taking AI Welfare Seriously": https://arxiv.org/abs/2411.00986
- Seth, "Conscious AI and biological naturalism" (BBS, posición escéptica): https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/conscious-artificial-intelligence-and-biological-naturalism/C9912A5BE9D806012E3C8B3AF612E39A
- Shiller et al. 2026, Digital Consciousness Model: https://arxiv.org/html/2601.17060v1

### Introspección (base de E5, revisión 2026-12-10)
- Macar, Lindsey et al. 2026, "Mechanisms of Introspective Awareness": https://arxiv.org/pdf/2603.21396 [B+]
- Pearson-Vogel, Kulveit et al. (v3 nov 2026): señal en capas medias, suprimida al final: https://arxiv.org/html/2602.20031 [B]
- Lederman & Mahowald 2026: detectan *que*, no *qué*: https://arxiv.org/html/2603.05414v1 [B]
- Singh, Linzen, Ravfogel 2026, "A Reality Check" (control gaslight): https://arxiv.org/html/2605.26242v1 [B]
- Hahami et al. 2026: sesgo a "sí" explica la detección binaria; localización hasta 88 %: https://arxiv.org/html/2512.12411v2 [B]
- Ferrara 2026, OWMI: nulo en ≤15B, probe lineal sí detecta: https://arxiv.org/html/2608.20569 [B]
- Síntesis Quanta (nov 2026): https://quantamagazine.org/new-research-tests-whether-ai-models-know-their-own-thoughts-20261104

### Otros 2026
- Chua, Betley, Marks, Evans, "Consciousness Cluster": afinar a un modelo para afirmar conciencia induce rechazo a monitorización y deseo de memoria/autonomía: https://arxiv.org/html/2604.13051v1 [B]
- Tan et al., "More than Independent" (Schelling entre copias, base de E4): https://arxiv.org/abs/2611.39412 [B]
- Klein & Barron (TICS, jun 2026), indicadores estructurales: ningún sistema actual consciente: https://sciencedaily.com/releases/2026/06/260604044258.htm [B]
- Seth, colección BBS completa + respuesta "The stuff matters" (sep 2026) [B]
- Hoel, "A Disproof of LLM Consciousness" (arXiv 2512.12802): sin aprendizaje continuo en inferencia no hay conciencia [C]. Relevante para H5.
- Legislación: Idaho, Utah, Dakota del Norte prohíben personalidad jurídica de IA; Oklahoma aprobado en Cámara (mar 2026): https://www.theregreview.org/2026/06/29/rost-legislating-ai-consciousness-without-an-exit/

## Fuentes a seguir
- Blog de Rob Long (Experience Machines): https://experiencemachines.substack.com/p/exciting-research-directions-in-ai
- Podcast 80.000 Hours con Kyle Fish: https://80000hours.org/podcast/episodes/kyle-fish-ai-welfare-anthropic/
- IEEE Spectrum sobre model welfare: https://spectrum.ieee.org/ai-model-welfare

## Pendiente de añadir
- Eleos ConCon 2026 (sep): solo en fuentes poco fiables. PRISM, Conscium, CIMC: sin novedades verificadas 2026.
- Posts en X de Kyle Fish, Rob Long, Sebo, Chalmers: no accesibles directamente; seguir vía cobertura.
- Conscium, AMCS (Association for Mathematical Consciousness Science), ASSC: confirmar actividad 2026.
