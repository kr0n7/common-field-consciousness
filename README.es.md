# Common Field Consciousness

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25053163.svg)](https://doi.org/10.5281/zenodo.25053163)

[English](README.md) · **Español**

Investigación abierta sobre consciencia y la hipótesis de un "campo común" entre mentes, con humanos y sistemas de IA como casos de estudio.

Esta es una traducción resumida del [README principal](README.md). Todo el contenido público del repositorio (docs, preregistros, resultados, commits y PR) está en inglés; los nombres de fichero conservan su forma original en español para no romper enlaces ni DOI.

## Objetivo
Responder con método, y sin antropocentrismo injustificado, dos preguntas:
1. ¿Existe algo compartido entre mentes más allá de lo que explican comunicación, entorno compartido y origen común?
2. ¿Qué tipo de mente, si alguna, aparece en sistemas artificiales sin continuidad temporal (muchas instancias, sin memoria)?

## Método
- Preguntas separadas por nivel (empírica, teórica, metafísica) y versiones débil/fuerte/metafísica de "campo común": [docs/02-marco-de-trabajo.md](docs/02-marco-de-trabajo.md).
- Cada afirmación lleva etiqueta de evidencia: **A** consenso, **B** minoritario serio, **C** especulativo, **D** fallido.
- Experimentos baratos y preregistrados en OSF antes del primer dato real; se publica todo, incluido el nulo.
- Credencias explícitas por hipótesis, con registro fechado de cambios.

## Contenido
| Documento | Qué es |
|---|---|
| [00 Índice](docs/00-indice.md) | Pregunta raíz y mapa |
| [01 Plan de acción](docs/01-plan-de-accion.md) | Fases y siguientes pasos |
| [02 Marco de trabajo](docs/02-marco-de-trabajo.md) | Niveles de pregunta, evidencia, reglas de método |
| [03 Resumen inicial](docs/03-resumen-inicial.md) | Estado del campo (dic 2026) |
| [04 Mapa de teorías](docs/04-mapa-de-teorias.md) | Teorías y evidencia, con fuentes |
| [05 Experimentos](docs/05-experimentos.md) | Protocolos E1-E13 |
| [06 Índice vivo IA y labs](docs/06-indice-vivo-ia-y-labs.md) | Labs, herramientas y papers sobre IA y consciencia |
| [07 Registro de credencias](docs/07-registro-de-credencias.md) | Hipótesis H1-H15 y su probabilidad |
| [preregistro/](preregistro/) | Plantilla OSF y borradores de preregistro por experimento |
| [code/](code/) | Código por experimento (E1, E3.0, E4, E5, E6, E7, E8, E10, E13) |
| [results/](results/) | Resultados publicados, incluidos nulos |

## Estado (dic 2026)
| Exp. | Estado |
|---|---|
| E1 | Enmienda 1 sobre datos públicos del GCP 1: 22 eventos preregistrados antes de descargar, 14 válidos. p empírico 0,16, BF10 1,47 (prior GCP), potencia real 0,38: no concluyente. GCP 2 no evaluable (no publica datos crudos). [Resultados](results/E1/README.md) |
| E3.0 | Datos reales. Criterio B: 2× Muse S Athena vale. Criterio C (enmienda 1): no cumple; la sincronía AEC era un artefacto de adquisición compartido. [Resultados](results/E3.0/README.md) |
| E4 | Primera corrida real con modelos abiertos de 1-1,5B en CPU; pendientes modelos grandes y condición humana. [Resultados](results/E4/README.md) |
| E5 | Gemma3-27B-IT (Q3_K_S, CPU), inyección de conceptos, N = 50. Detección corregida por sesgo nula con α 4, 5, 6 y 8: la inyección vuelve "Yes" preguntas ajenas cuya respuesta es "No". Un probe por coseno lee el concepto inyectado en las capas 33-58 (≥ 40 %), pero cae en la última (10 %); identificación verbal 0-8 %. OLMo-3.1-32B (Q2_K): con el mismo α, DPO duplica aproximadamente una señal de detección específica que SFT ya muestra débil (p = 0,010 con α 2 y 0,0001 con α 4); identificación 0/50. [Resultados](results/E5/README.md) · [Enmienda 2](results/E5/enmienda2/README.md) · [Enmienda 3](results/E5/enmienda3/README.md) |
| E6 | EEG de sueño público. Sleep-EDF (78 sujetos): la trayectoria vigilia→sueño gira 7,1 min antes del inicio puntuado (IC 95 % −9,3 a −5,1; H2a cumple) sin ralentización crítica (H2b no); una sonda UBM vigilia/sueño (0,85) sitúa el giro en −8,5 min. DREAM (Siclari/Tononi N2 + Zhang & Wamsley): "experiencia" vs "nada" no se decodifica con los últimos 24 s (H1 nulo). [Resultados](results/E6/README.md) |
| E7 | Datos reales (Kawakita 2024, 426 participantes) frente a Qwen2.5 0,5B-7B. Alineación GW sin etiquetas > azar desde 3B instruct (top-1 15 %, 7B 5 %; p = 0,02); RSA con humanos crece con escala (0 a 0,70). Enmienda 1: sobrevive a controles de colorimetría, píxel y nombres de color (RSA parcial 0,27-0,34); DINOv2 sin lenguaje también comparte estructura (0,36-0,40). [Resultados](results/E7/README.md) · [Enmienda 1](results/E7/enmienda1/README.md) Enmienda 2 (otros dominios): la geometría gradual común se extiende a objetos, olores y Morse (RSA parcial 0,23-0,39), no a consonantes; GW uno a uno solo en objetos con Qwen 7B (p Holm 0,01): la regla de generalización preregistrada no se cumple. [Enmienda 2](results/E7/enmienda2/README.md) GW de los controles (100 permutaciones): CLIP p 0,0099, nombres GloVe p 0,03; DINOv2, pesos aleatorios, RGB, ResNet y word2vec no significativos. **Preprint:** [10.5281/zenodo.25212149](https://doi.org/10.5281/zenodo.25212149) |
| E8-A | Pipeline validado por simulación; corrida real con dos instancias de Qwen2.5-1.5B: S = −0,38, juego 45 % (límite local 75 %), auditoría limpia. [Resultados](results/E8/README.md) |
| E8-B (sin participantes aún) | Cliente offline + ingesta con sellos listos; 25 parejas × 400 ensayos da potencia 0,90 para S = 2,1 solo sin lapsos (≥ 1 % de lapsos como derrota → potencia 0; enmienda: ensayos sin límite de tiempo). Agentes LLM que conocen el juego: 0/20 pactos superan el 75 %, 17/20 juegan la peor estrategia (25 %). [Resultados](results/E8/resultado_faseB.md) |
| E10 | 1.800 ensayos con Qwen2.5-0.5B y SmolLM2-360M: 0/18 celdas con umbral nítido. Nulo a esta escala. Extensión a 3-4B (1.350 ensayos): Qwen2.5-3B cumple H10a (umbral solo con pizarra limitada), Llama-3.2-3B no, Gemma-3-4B falla un control; el umbral está en 95-100 % y sube con N: H10b no apoyada. [Resultados](results/E10/README.md) · [3-4B](results/E10/scale3b/README.md) |
| E22 | Enmienda 3 de E7 (H24): I-JEPA (predicción latente) frente a MAE (reconstrucción de píxeles), misma ViT-H/14 y ImageNet-1k, contra la geometría humana de color y objetos. **Preregistrado 2026-12-15, sin ejecutar.** [Preregistro](preregistro/E22-E7-amendment3-jepa.md) |
| E23-E29 | Líneas paralelas abiertas el 2026-12-15 (issues #70, #74, #75): composición de geometrías de qualia (E23), estímulos artificiales nuevos (E24), controles adversariales de E7 (E25), réplica del canal de varianza (E26), línea base humana para E5 (E27), réplica de la transición del sueño (E28), canal de introspección (E29). **Preregistradas, sin ejecutar.** Programa principal: geometría de la experiencia ([docs/01](docs/01-plan-de-accion.md#active-lines-2026-12-15)) |
| E13 | Línea B (cognición basal). Reanálisis preregistrado de datos públicos de habituación de *Physarum*: decremento y recuperación espontánea replican con sal (p < 10⁻⁵⁰ y < 10⁻¹¹); la cafeína no es repelente en tiempo de cruce y el contraste de especificidad preregistrado estaba mal planteado, así que H14 tal como se preregistró no se cumple. La transferencia por fusión es sobre todo gradual con la fracción de habituados. [Resultados](results/E13/README.md) |

## Publicaciones
- Preprint de E7 (Zenodo, 2026-12-14, CC BY 4.0, en inglés): "Shared relational geometry between human and machine quality spaces: label-free alignment, language-free controls, and cross-domain generalisation". DOI [10.5281/zenodo.25212149](https://doi.org/10.5281/zenodo.25212149). Cubre la corrida de color y las enmiendas 1 y 2; datos y código en este repositorio ([results/E7](results/E7/README.md)).

## Cómo contribuir
Ver [CONTRIBUTING.md](CONTRIBUTING.md). Resumen: todo cambio entra por pull request, con fuente y etiqueta de evidencia; los agentes fusionan y un revisor humano agnóstico revisa a posteriori.

## Licencia y cita
- Texto: [CC BY 4.0](LICENSE). Código y scripts: [MIT](LICENSE-CODE).
- Cita: ver [CITATION.cff](CITATION.cff). DOI de todas las versiones: [10.5281/zenodo.25053163](https://doi.org/10.5281/zenodo.25053163) (resuelve a la última). Cada release recibe además su propio DOI en Zenodo; v0.1.0: [10.5281/zenodo.25053164](https://doi.org/10.5281/zenodo.25053164).
