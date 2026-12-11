# E7 · Enmienda 1: ¿estructura común o herencia del lenguaje?

Preregistro: [enmienda 1](../../../preregistro/E7-alineacion-cualidades.md#enmienda-1-2026-12-10-registrada-antes-de-calcular-ningún-control-estructura-común-o-herencia-del-lenguaje) (commit b9b41c4, empujado antes de calcular ningún control). Código: `code/E7/controls.py`, `controls_analysis.py`, `explor_rsa.py`. Matrices: `results/E7/controls/`.

Matrices nuevas: nombres XKCD más cercanos (87 distintos para 93 colores) → GloVe 300d y word2vec 300d; DINOv2-small/base (solo imágenes, autosupervisado); ResNet-50 (etiquetas ImageNet); CLIP ViT-B/32 (imagen entrenada con texto); DINOv2-small con pesos aleatorios.

## 1. RSA con humanos y RSA parcial (Spearman; p Mantel con 10 000 permutaciones, todas p ≤ 0,0001 salvo indicado; IC95 bootstrap por colores)

| Matriz | RSA | parcial \| CIELAB | parcial \| CIELAB + nombres (GloVe / w2v) | RSA con CIELAB |
|---|---|---|---|---|
| CIELAB | 0,76 [0,72, 0,79] | — | — | 1 |
| RGB | 0,64 | 0,22 [0,11, 0,33] | — | — |
| GloVe nombres | 0,07 (p 0,006) | 0,07 (p 0,011; IC cruza 0) | — | 0,04 |
| word2vec nombres | 0,07 (p 0,006) | 0,09 (p 0,002) | — | 0,02 |
| CLIP (visión + lenguaje) | 0,45 | 0,23 [0,12, 0,33] | 0,22 / 0,21 | 0,42 |
| DINOv2-small (sin lenguaje) | 0,56 | **0,40** [0,31, 0,47] | 0,39 / 0,39 | 0,44 |
| DINOv2-base (sin lenguaje) | 0,51 | **0,36** [0,27, 0,45] | 0,35 / 0,35 | 0,39 |
| DINOv2-small aleatorio | 0,59 | 0,25 [0,17, 0,33] | 0,25 / 0,25 | 0,61 |
| ResNet-50 (etiquetas) | 0,38 | 0,15 [0,03, 0,26] | 0,15 / 0,14 | 0,39 |
| Qwen2.5-3B instruct | 0,60 | **0,33** [0,20, 0,45] | 0,33 / 0,33 | 0,55 |
| Qwen2.5-7B instruct | 0,70 | **0,34** [0,24, 0,43] | 0,33 / 0,33 | 0,72 |

R3 (CLIP − DINOv2 en parcial \| CIELAB, bootstrap pareado): −0,17 [−0,25, −0,08] frente a small; −0,13 [−0,23, −0,03] frente a base.

### Exploratorio (no preregistrado; `rsa_parcial_exploratorio.csv`)
La parcial \| CIELAB resultó poco específica: RGB y la red aleatoria también la superan. Se controla además por RGB y DINOv2 aleatorio (geometría trivial del píxel):

| Matriz | \| CIELAB+RGB+aleatoria | + GloVe + w2v | + DINOv2 s/b entrenados |
|---|---|---|---|
| DINOv2-small | 0,35 [0,26, 0,43] | 0,34 | — |
| DINOv2-base | 0,28 [0,19, 0,37] | 0,28 | — |
| CLIP | 0,20 [0,12, 0,29] | 0,19 | — |
| ResNet-50 | 0,13 [0,02, 0,23] | 0,12 | — |
| Qwen 3B instruct | 0,31 [0,19, 0,41] | 0,31 | 0,29 [0,18, 0,40] |
| Qwen 7B instruct | 0,33 [0,24, 0,41] | 0,32 | 0,27 [0,19, 0,36] |

## 2. GW con nulo de hasta 1000 permutaciones (Besag-Clifford, parada a 20 excedencias)

| Matriz | top-1 | top-5 | permutaciones | p |
|---|---|---|---|---|
| CIELAB | 8,6 % | 43,0 % | 1000 (0 excedencias) | **0,001** |
| Qwen2.5-3B instruct | 15,1 % | 54,8 % | 1000 (0) | **0,001** |
| Qwen2.5-7B instruct | 5,4 % | 26,9 % | 1000 (1) | **0,002** |
| CLIP ViT-B/32 | 9.7 % | 22.6 % | 100 (0) | **0.0099** |
| GloVe (color names) | 4.3 % | 6.5 % | 100 (2) | **0.030** |
| DINOv2-small | 3.2 % | 3.2 % | 100 (5) | 0.059 |
| DINOv2-small, random weights | 3.2 % | 20.4 % | 100 (6) | 0.069 |
| RGB | 3.2 % | 26.9 % | 100 (7) | 0.079 |
| DINOv2-base | 3.2 % | 3.2 % | 100 (8) | 0.089 |
| word2vec (color names) | 1.1 % | 9.7 % | 37 (20) | 0.54 |
| ResNet-50 | 1.1 % | 6.5 % | 28 (20) | 0.71 |

Chance top-1 = 1.1 %. Controls: see addendum below. El nulo tarda ~1,5 h por matriz alineada en 4 CPU; `gw_1000.csv` se actualiza al terminar cada una (reanudable: `null_<matriz>.npy`).

### Addendum 2026-12-11: GW for the control matrices
Run with the same sequential procedure but capped at **100 permutations** instead of 1000 (deviation: ~25 min per matrix on 4 CPUs even with one BLAS thread per worker; the cap keeps the minimum attainable p at 0.0099, below α = 0.05, so the decision rules are unaffected; p values near 0.05 are less precise).

- **R1 (language-free route) by GW: not met.** DINOv2-small/base reach top-1 3.2 % (p 0.06 / 0.09), the same as their random-weight version (p 0.07) and RGB (p 0.08). R1 still holds by partial RSA (section 1), but not by one-to-one alignment.
- **CLIP aligns (top-1 9.7 %, p 0.0099)**, above DINOv2, CIELAB (8.6 %) and Qwen 7B (5.4 %); only Qwen 3B is higher (15.1 %). This reverses R3 at the GW level: by RSA, CLIP is less human than DINOv2 beyond CIELAB, but its fine structure supports item matching better. Language-trained vision matches human items better; language-free vision shares graded structure but not item identity.
- **Color-name embeddings:** GloVe reaches p 0.03 (top-1 4.3 %), word2vec is null. Name co-occurrence carries a weak item-level signal, far below Qwen 3B.
- Overall: one-to-one alignment above chance is found in CIELAB, Qwen 3B/7B, CLIP and GloVe; not in self-supervised vision, ImageNet ResNet or pixel space.

## Decisiones preregistradas
- **R1, ruta sin lenguaje: SÍ (por RSA).** DINOv2 small/base, sin ningún lenguaje, comparten con humanos estructura que CIELAB no explica (0,40 / 0,36). Se mantiene al controlar además por RGB y por la misma red con pesos aleatorios (0,35 / 0,28, exploratorio). La red aleatoria también supera CIELAB (0,25): parte de la señal es geometría del píxel, pero el entrenamiento visual añade +0,10-0,15. GW de DINOv2 pendiente.
- **R2, herencia del lenguaje de nombres en el LLM: NO.** Añadir GloVe o word2vec de nombres baja la parcial de Qwen < 2 % (0,33 → 0,33). Lo extra-colorimétrico del LLM no viene de la co-ocurrencia de nombres de color. Y queda 0,27-0,29 incluso controlando por DINOv2 entrenado: Qwen y DINOv2 capturan partes distintas de la estructura humana.
- **R3, el lenguaje ayuda a la visión: NO, al revés.** CLIP (imagen entrenada con texto) es menos humano que DINOv2 más allá de CIELAB (−0,13 a −0,17, IC excluye 0).
- **R4, ¿el LLM solo imita la física?: NO.** Qwen 7B se parece más a CIELAB (0,72) que a humanos (0,70), pero conserva 0,34 de parcial con humanos; no es solo colorimetría aprendida desde hex.
- **Lectura conjunta:** la parte común humanos-máquina no la explica ni la colorimetría, ni el píxel, ni el lenguaje de nombres; aparece tanto en un modelo de solo texto como en uno de solo visión. Apoya "estructura común" frente a "herencia de nombres". No descarta que el LLM la haya aprendido de descripciones humanas de colores en texto (ver Límites).

## Límites
- El control lingüístico solo cubre el lenguaje de **nombres** de color (co-ocurrencia de palabras). Un LLM de texto solo puede haber aprendido hex → apariencia de texto escrito por humanos; esa herencia amplia no es separable con LLM de texto. La prueba que la separa es la de visión sin lenguaje (DINOv2).
- La asignación hex → nombre usa CIELAB; 87 nombres para 93 colores.
- Parches uniformes 224×224 sin contexto; un solo vector por color (CLS / agrupado).
