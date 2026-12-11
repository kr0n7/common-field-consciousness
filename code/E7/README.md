# E7 · Alineación no supervisada de la geometría del color (H7)

Protocolo: [docs/05-experimentos.md](../../docs/05-experimentos.md) · Preregistro: [preregistro/E7-alineacion-cualidades.md](../../preregistro/E7-alineacion-cualidades.md)

## Estado
Ejecutado 2026-12-10: resultados en [results/E7](../../results/E7/README.md). Matriz humana ya construida en `data/`. Enmienda 1 y 2 en `results/E7/enmienda1` y `enmienda2`.

Para rehacer los datos humanos: bajar el proyecto entero de OSF (`https://files.osf.io/v1/resources/9xwr2/providers/osfstorage/?zip=`; api.osf.io no hace falta), descomprimir `data/data_final.zip` y
`python build_human.py "<ruta>/data 2/color_neurotypical/participant_matrices" data`.

## Ficheros
- `gw_align.py`: Gromov-Wasserstein entrópico (POT), barrido de ε, acierto top-k, nulo por barajado del triángulo superior, RSA (Spearman).
- `colorspace.py`: distancias de referencia RGB y CIELAB desde hex.
- `llm_ratings.py`: disimilitud 0-7 por pares desde un LLM abierto; valor esperado sobre los dígitos 0-7 (determinista), media de ambos órdenes.
- `build_human.py`: matriz media humana (y dos mitades) desde las matrices por participante.
- `run_models.sh`: cola de modelos Qwen2.5 (variables `E7_THREADS`, `E7_DTYPE`; `HF_HUB_DISABLE_XET=1` si el proxy bloquea Xet).
- `run_analysis.py`: humanos vs modelos y referencias; `results.csv` y `scaling.txt` en `results/E7/`.

## Ejecución
```bash
pip install POT scipy torch transformers
python llm_ratings.py Qwen/Qwen2.5-0.5B colores.txt qwen2.5__0.5__base.npy
python llm_ratings.py Qwen/Qwen2.5-0.5B-Instruct colores.txt qwen2.5__0.5__instruct.npy --chat
python run_analysis.py humano.npy colores.txt *.npy --perm 100 --out ../../results/E7
```

## Diferencias con el original
- Kawakita 2024 usó GPT-3.5/GPT-4 con muestreo (T=0,7, 5 ensayos). Aquí: modelos abiertos y valor esperado de logits (sin varianza de muestreo). Desviación declarada en el preregistro.
- Referencia publicada: GPT-4 top-1 = 91,4 %, GPT-3.5 = 11,8 %, CIELAB = 4,3 %, azar = 1,08 %.

## Enmienda 1 (controles)
```bash
python controls.py data/colores.txt ../../results/E7/controls   # GloVe, word2vec, DINOv2, CLIP, ResNet, aleatoria
python controls_analysis.py                                        # RSA parcial + GW 1000 (reanudable)
python explor_rsa.py                                               # exploratorio
```

## Enmienda 2 (otros dominios)
```bash
python dominios/build_domains.py <descargas> dominios/data   # THINGS-48, Dravnieks, Miller-Nicely, Rothkopf
python dominios/refs_dom.py                                   # referencias: GloVe/word2vec, Morgan, rasgos, Levenshtein
bash dominios/run_dominios.sh /tmp/modelos                    # 5 modelos x 4 dominios (~10 min por modelo de 3-4B)
python dominios/analyze_dom.py /tmp/modelos --out ../../results/E7/enmienda2
```
Resultados: [results/E7/enmienda2](../../results/E7/enmienda2/README.md).
