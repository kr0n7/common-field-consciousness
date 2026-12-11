# Preregistro OSF: E6 Transiciones de conciencia en sueño

Basado en [plantilla-osf.md](plantilla-osf.md) y en el protocolo de [docs/05-experimentos.md](../docs/05-experimentos.md).

- **Estado:** análisis fijado (2026-12-11) con datos públicos existentes, antes de abrir ningún EEG. Solo se ha leído la metadata (tablas `Datasets.csv` y `Data records.csv` de DREAM, listado de ficheros de Sleep-EDF).

## Hipótesis
- **H1 (separación de informes):** el EEG de los últimos 24 s antes de un despertar provocado separa "experiencia" de "sin experiencia" (Q1, correlatos).
- **H2 (bifurcación del inicio del sueño):** la trayectoria hacia el sueño tiene un punto de inflexión antes del inicio puntuado (H2a) y señales de ralentización crítica antes de él (H2b: subida de varianza y autocorrelación).

## Datos (existentes, públicos, no analizados antes)
- **H1, primario:** DREAM (Monash, CC BY 4.0) "Tononi Serial Awakenings" (Siclari et al. 2017; N2; EGI 257 canales; 500 Hz).
- **H1, réplica:** DREAM "Zhang & Wamsley 2019" (58 canales, 400 Hz; N1, N2, N3, REM, vigilia).
- **H2:** Sleep-EDF Expanded, sleep-cassette (PhysioNet, espejo oficial AWS `physionet-open`; 153 noches, 78 sujetos; Fpz-Cz y Pz-Oz a 100 Hz; hipnograma R&K de 30 s).

## Análisis H1
- **Etiquetas:** `Experience` = 1, `No experience` = 0. `Without recall` y `Unknown` se excluyen. Etiquetas de la tabla `Data records` de DREAM.
- **Inclusión:** se usan las grabaciones con ≥ 24 s de EEG antes del final. Si la grabación es más larga, los últimos 24 s.
- **Preproceso:** filtro 0,5-45 Hz, re-referencia a la media, remuestreo a 250 Hz (Zhang: 200 Hz). Canales con varianza > 5× la mediana se interpolan si hay posiciones; si no, se ponen a cero.
- **Línea base:** log-potencia (Welch, 4 s) en delta 1-4, theta 4-8, alfa 8-12, sigma 12-16, beta 16-25, gamma 25-40 Hz por canal; estandarizado; regresión logística L2 (C = 1, pesos balanceados).
- **UBM:** UBM tiny congelado, revisión `ff11aae548ba58e318f041e2aed581ee69f85383`; 3 ventanas de 8 s; media de tokens y de ventanas; regresión logística igual.
- **Validación:** dejando un sujeto fuera; métrica = exactitud balanceada; p = permutación (1.000) de etiquetas dentro de cada sujeto.
- **Réplica:** Zhang & Wamsley, solo despertares NREM (N1, N2, N3). Se informa también una referencia que usa solo el estadio.
- **Criterio H1:** se apoya si UBM **o** línea base dan exactitud balanceada > 0,5 con p < 0,05 en el primario **y** el mismo método replica con p < 0,05. Con un método apoya y el otro no, se informa por método. Si no replica: "no replica".
- **Secundario (hardware E6):** repetir la línea base con los 4 canales más cercanos a AF7, AF8, TP9 y TP10 (Muse S) por posición 3D.
- **Secundario (zona caliente posterior, Siclari 2017):** potencia delta media en canales posteriores (y > 0 negativo, z > 0 en coordenadas de cabeza, detrás de Cz): experiencia < sin experiencia; prueba de signo pareada por sujeto.

## Análisis H2
- **Inicio del sueño (SO):** primera época (no W, no MT) que abre una racha de ≥ 10 épocas seguidas (5 min) de sueño, tras la hora de apagar luces (`SC-subjects.xls`). Inclusión: ≥ 30 min de registro antes de SO y ≥ 10 min después.
- **Trayectoria:** Fpz-Cz (primario) y Pz-Oz (secundario), filtro 0,5-30 Hz, ventanas de 5 s. Índice de profundidad = log(potencia 1-8 Hz / potencia 8-30 Hz). Ventana de análisis [-30, +10] min respecto a SO.
- **H2a (inflexión):** por noche, ajuste lineal en dos tramos (bisagra continua, búsqueda en rejilla de 5 s entre -25 y +5 min) del índice suavizado (media móvil 1 min). t* = bisagra. Estadístico: mediana de t* entre noches (una por sujeto: la primera noche) con IC 95 % bootstrap por sujeto (10.000). **Cumple** si el IC queda entero < 0 (inflexión antes de SO). Referencia externa: Grossman et al. (~4,5 min antes).
- **H2b (ralentización crítica):** serie del índice sin tendencia (resta de un núcleo gaussiano de 2 min). En ventanas móviles de 3 min: varianza y autocorrelación de retardo 1 (paso 5 s). Kendall τ de cada indicador entre -20 min y t*. Control: la misma cuenta en una ventana de vigilia de igual duración que termina ≥ 40 min antes de SO, solo si es ≥ 90 % W. **Cumple** si τ(pre-SO) > τ(control) con Wilcoxon pareado unilateral p < 0,05 en **ambos** indicadores (Fpz-Cz). Si falta control en una noche, se excluye de H2b.
- **Capa UBM (H2c, secundaria):** embeddings UBM tiny de ventanas de 8 s con Fpz y Pz (posición del electrodo activo de cada bipolar); sonda logística vigilia vs sueño (épocas puntuadas, ±30 min de SO) con 5 pliegues por sujeto. La probabilidad de sueño de la sonda sustituye al índice y se repite H2a. Se compara t* de la sonda con el del índice espectral.

## Desviaciones
Cualquier cambio tras abrir datos se declara aquí como post hoc.
