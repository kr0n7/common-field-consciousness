# Preregistro OSF: E7 Alineación no supervisada de cualidades (H7)

Basado en [plantilla-osf.md](plantilla-osf.md) y en el protocolo de [docs/05-experimentos.md](../docs/05-experimentos.md). Campos prefijados desde el protocolo; lo marcado **POR FIJAR** se decide antes de registrar.

- **Estado:** ejecutado 2026-12-10 con Qwen2.5 0,5B-7B (resultados y desviaciones en [results/E7](../results/E7/README.md))

## Hipótesis
- H1: el emparejamiento GW sin etiquetas entre la matriz humana de 93 colores y la de un LLM acierta top-1 por encima del azar por permutación.
- H2: el acierto crece con la escala del modelo.
- H3 (exploratoria): base vs instruct, texto vs visión, y convergencia LLM↔LLM entre familias.

## Datos
- Humanos: matriz de similitud de Kawakita et al. 2024 (pública; declarar que no se ha analizado antes).
- Modelos: Qwen 0,5B→72B o Gemma 1B→27B; similitud por pares 0-7, 3 repeticiones, T=0. **Fijado 2026-12-10:** Qwen2.5 0,5B/1,5B/3B/7B base e instruct (7B base no corrido por RAM).

## Análisis
- Gromov-Wasserstein optimal transport (GWTune). Primario: acierto top-1 vs nulo por permutación. **Fijado 2026-12-10:** 50 permutaciones; ε en logspace(-4, -2, 8), 6 inicios; GW entrópico con POT en vez de GWTune.
- Escala: pendiente de acierto vs log(parámetros).

## Enmienda 1 (2026-12-10, registrada antes de calcular ningún control): ¿estructura común o herencia del lenguaje?

Motivo: el positivo de Qwen2.5 3B/7B instruct (p = 0,02, el mínimo con 50 permutaciones) admite dos lecturas: (a) estructura relacional común, (b) el LLM copia la geometría que los humanos dejaron en el texto (nombres de color, hex↔nombre). CIELAB ya tiene RSA 0,76 con humanos, así que también hay que descontar la colorimetría.

### Matrices nuevas (código en `code/E7/controls.py`)
- **Lingüísticas (sin imagen):** cada hex → nombre XKCD más cercano en CIELAB (lista de 949 nombres de la encuesta XKCD, vía matplotlib); vector = media de los vectores de palabra del nombre; distancia = 1 − coseno. Dos espacios: GloVe 300d (wiki-gigaword, `fse/glove-wiki-gigaword-300`) y word2vec 300d (Google News, `fse/word2vec-google-news-300`).
- **Visión sin lenguaje:** DINOv2-small y DINOv2-base (autosupervisado, solo imágenes), parche uniforme 224×224 del color; CLS final; 1 − coseno.
- **Visión con etiquetas:** ResNet-50 ImageNet (`microsoft/resnet-50`), vector agrupado.
- **Visión con lenguaje:** CLIP ViT-B/32 (`openai/clip-vit-base-patch32`), `image_embeds`.
- **Control de arquitectura:** DINOv2-small con pesos aleatorios (semilla 0).

### Análisis
1. **Precisión de p (GW):** mismo procedimiento que el original; nulo de hasta 1000 permutaciones con parada secuencial de Besag-Clifford a 20 excedencias (p = h/k si para; si no, (1+h)/1001). Para Qwen 3B/7B instruct, CIELAB, RGB y todos los controles.
2. **RSA parcial (Spearman):** rangos del triángulo superior, residuos tras regresar covariables, Pearson entre residuos; p por test de Mantel (10 000 permutaciones conjuntas de filas/columnas de la matriz humana). Para cada matriz: parcial | CIELAB, y para los LLM además parcial | CIELAB + GloVe-nombres y | CIELAB + word2vec-nombres.
3. **IC:** bootstrap por colores (1000 remuestreos) de RSA y RSA parcial.

### Reglas de decisión (α = 0,05)
- **R1, ruta sin lenguaje:** DINOv2 (small o base) con GW p < 0,05 **o** RSA parcial | CIELAB > 0 con p < 0,05 → existe estructura compartida con humanos alcanzable sin lenguaje y más allá de la colorimetría.
- **R2, herencia del lenguaje en el LLM:** si RSA parcial(LLM, humanos | CIELAB) > 0 (p < 0,05) y al añadir nombres (GloVe o word2vec) cae ≥ 50 % o pierde significación → lo extra-colorimétrico del LLM se explica por el lenguaje de nombres. Si se mantiene significativa y ≥ 50 % → estructura no explicada por colorimetría ni por nombres.
- **R3, lenguaje ayuda a la visión:** CLIP − DINOv2 en RSA parcial | CIELAB con IC bootstrap que excluye 0.
- **R4, ¿el LLM imita la física?:** RSA(LLM, CIELAB) frente a RSA(LLM, humanos); si la primera es mayor y la parcial | CIELAB es nula, el LLM ha aprendido colorimetría desde hex, no percepción humana.
- Si los pesos aleatorios superan p < 0,05 en GW, R1 queda invalidada para ese modelo (sesgo de arquitectura/normalización).

## Enmienda 2 (2026-12-11)
Generalización a objetos (THINGS-48), olores (Dravnieks), consonantes (Miller-Nicely) y Morse (Rothkopf), y a Llama-3.2-3B y Gemma-3-4B: [E7-enmienda2-dominios.md](E7-enmienda2-dominios.md).
