# E6 · Resultados con datos públicos (2026-12-11)

Código: [code/E6](../../code/E6/README.md) · Preregistro: [preregistro/E6-sueno-discontinuidad.md](../../preregistro/E6-sueno-discontinuidad.md) (análisis fijado antes de abrir el EEG, commit `ccfd963`).

Entorno: CPU, Python 3.13, MNE 1.13.2, scikit-learn 1.10, universal-brain 0.1.1, UBM tiny revisión `ff11aae548ba58e318f041e2aed581ee69f85383`. Datos: Sleep-EDF Expanded cassette (PhysioNet, espejo AWS `physionet-open`, hashes oficiales verificados) y DREAM (Monash, CC BY 4.0; hashes en `sha256_dream_zip.txt`).

## H2 · Bifurcación del inicio del sueño (Sleep-EDF, 153 noches válidas, 78 sujetos, primera noche por sujeto)
| | Fpz-Cz (primario) | Pz-Oz |
|---|---|---|
| t* mediana (min respecto a SO) | **−7,1** (IC 95 % −9,3 a −5,1) | −6,2 (−7,7 a −5,2) |
| Noches con t* < 0 | 88 % | 88 % |
| H2a (IC entero < 0) | **CUMPLE** | cumple |
| τ varianza pre vs control (mediana; p) | −0,11 vs 0,09; p = 0,99 | 0,13 vs 0,06; p = 0,50 |
| τ autocorrelación pre vs control | −0,02 vs −0,02; p = 0,61 | 0,03 vs −0,05; p = 0,39 |
| H2b (ralentización crítica) | **NO CUMPLE** (n = 58) | no cumple (n = 66) |

- SO = primera época de una racha de ≥ 5 min de sueño tras apagar luces. Índice = log(1-8 Hz / 8-30 Hz) en ventanas de 5 s.
- **Exploratorio (post hoc, `h2_explora.json`):** el primer sueño puntuado cae en mediana 1 min antes de SO; t* lo precede en mediana 3,5 min y en el 72 % de las noches. La inflexión no es solo el borde de la racha que define SO: aparece antes de cualquier época de sueño puntuada. Cuadra con Grossman et al. (~4,5 min antes).
- **Lectura:** hay un punto de inflexión reproducible varios minutos antes del sueño puntuado, pero sin las señales genéricas de ralentización crítica (varianza y autocorrelación) en 2 canales a 100 Hz. Transición con punto de giro, sin firma de bifurcación de tipo silla-nodo detectable con este montaje.
- **Límites:** 2 canales bipolares; en la mitad de las noches SO llega < 15 min después de apagar luces, así que parte de la ventana previa es vigilia con luz; control de H2b solo en 58-66 noches con vigilia ≥ 90 % a −40 min.

## H2c · Capa UBM (secundario)
- Sonda logística sobre UBM tiny (Fpz, Pz; ventanas de 8 s cada 10 s; 18.720 ventanas; 5 pliegues por sujeto): vigilia vs sueño exactitud balanceada **0,85**.
- t* de la probabilidad de sueño de la sonda: mediana **−8,5 min** (IC −10,3 a −6,8), 2 min antes que el índice espectral. Por noche, los dos t* no correlacionan (Spearman −0,02): la mediana de grupo es estable; la estimación por noche, ruidosa.

## H1 · ¿El EEG previo al despertar separa "experiencia" de "nada"? (DREAM)
Exactitud balanceada, dejando un sujeto fuera; p = 1.000 permutaciones dentro de sujeto.

| | Tononi (N2, 39 sujetos, 124 exp / 107 sin) | Zhang & Wamsley (NREM, 27 sujetos, 139 / 47) |
|---|---|---|
| Línea base (potencia 6 bandas × canales) | 0,48 (p = 0,71) | 0,54 (p = 0,49) |
| UBM tiny | 0,52 (p = 0,34) | 0,52 (p = 0,63) |
| Tipo Muse (AF7, AF8, TP9/TP7, TP10/TP8), línea base | 0,47 (p = 0,72) | 0,55 (p = 0,024) |
| Solo estadio (referencia) | — | 0,69 (p = 0,001) |
| Delta posterior exp < sin exp (sujetos; p signo) | 61 % de 39; p = 0,10 | 80 % de 20; p = 0,006 |

- **Criterio H1: NO APOYADA.** Ni la línea base ni UBM superan el nulo en el primario ni en la réplica.
- El efecto de zona caliente posterior (Siclari 2017) va en la dirección publicada pero no es significativo en sensores en Tononi. En Zhang sí, pero ahí el estadio (N1 vs N2) predice la experiencia mejor que cualquier rasgo EEG (0,69): el delta posterior puede ser estadio, no experiencia.
- El subconjunto tipo Muse en Zhang (p = 0,024) no se sostiene en el primario y no cuenta para el criterio.
- **Lectura:** con 24 s de EEG de cuero cabelludo y clasificadores lineales, el contenido de experiencia no es decodificable entre sujetos en N2. UBM tiny no añade nada. Para noches propias con Muse S, la sonda de experiencia no es viable; la de vigilia/sueño y el punto de inflexión sí.

## Ficheros
`h2_resumen.json`, `h2_noches.csv`, `h2_log.txt`, `h2_trayectorias.npz`, `h2_explora.*`, `h2c_resumen.json`, `h2c_noches.csv`, `h1_resumen.json`, `h1_*_feat.npz` (rasgos y embeddings), `h1_*_canales.json`, `sha256_*`.
