# E3.0 · Validación previa con UBM y datos públicos

Protocolo: [docs/05-experimentos.md](../../docs/05-experimentos.md) · Preregistro: [preregistro/E3.0-validacion-ubm.md](../../preregistro/E3.0-validacion-ubm.md)

## Qué hace
- `criterio_b.py` (puerta de hardware): MNE sample, 60 EEG, 4 clases, ventana 0-1 s. Subconjuntos reales por posición: `muse4` (AF7, AF8, TP9, TP10), `openbci8` (Fp1, Fp2, C3, C4, P7, P8, O1, O2) y `full`. Métodos: línea base (ERP 25 Hz + regresión logística) y UBM tiny congelado (revisión `ff11aae5`, media de tokens + regresión logística). Exactitud balanceada, IC 95 % bootstrap.
- `aec.py` (criterio C + controles H12): Enophones (16 díadas, 4 canales secos, 250 Hz, presencial/online, reposo/puzle/dominó). AEC alfa 8-12 Hz en C3/C4, épocas de 4 s, reales vs pseudo-díadas y vs desplazamiento temporal; control de red eléctrica (AEC 48-52 Hz como covariable) y de hora (pseudo-díadas con inicio < 2 h, Spearman AEC-distancia horaria).
- `enophones.py`: lector tolerante del `EEG.mat` (la anidación exacta no está documentada).
- `test_sintetico.py`: verdad conocida. Con acoplamiento → criterio C CUMPLE; sin él → NO CUMPLE. Pasa (2026-12-10).

## Reglas de decisión (fijadas antes de ver datos)
- **Criterio B:** punto medio = (0,25 + exactitud `full`)/2 por método. Un subconjunto falla con un método si el límite superior de su IC queda bajo el punto medio. Se descarta solo si falla con los dos métodos.
- **Hardware:** `muse4` VALE → 2× Muse S Athena. `muse4` DESCARTAR y `openbci8` VALE → OpenBCI 8 canales. Ambos DESCARTAR → revisar E3 antes de comprar.
- **Criterio C:** en interacción (puzle + dominó), AEC real > pseudo con p < 0,05 (permutación) y > desplazamiento con p < 0,05 (signo pareado), y sigue > 0 tras quitar la AEC de 50 Hz. Si no, el pipeline no está listo para E3.

## Ejecutar
`bash code/E3.0/run.sh` (CPU, ~2 GB de descargas). Necesita red a `ndownloader.figshare.com`, `huggingface.co` (+ CDN) y `osf.io`. Resultados en `results/E3.0/`.

## Estado
2026-12-10: corrido con datos reales, ver [results/E3.0](../../results/E3.0/README.md). Criterio B: muse4 y openbci8 VALE → Muse S Athena. Criterio C preregistrado: NO EVALUABLE (umbral 150 µV rechaza todo); exploratorio con umbral robusto da efecto, atribuible a artefacto técnico compartido. Pipeline no listo para E3.

Notas de red: MNE sample (OSF) se sirve desde un host de Oracle Cloud que hubo que permitir; los pesos UBM necesitan `HF_HUB_DISABLE_XET=1` si `cas-server.xethub.hf.co` no está permitido. `aec.py` acepta `--ref ears` y `--ptp robust` (exploratorio).
