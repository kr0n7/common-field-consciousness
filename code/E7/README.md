# E7 · Alineación no supervisada de la geometría del color (H7)

Protocolo: [docs/05-experimentos.md](../../docs/05-experimentos.md) · Preregistro: [preregistro/E7-alineacion-cualidades.md](../../preregistro/E7-alineacion-cualidades.md)

## Estado
Pipeline listo y probado con datos sintéticos (alineación perfecta con ruido 15 %, nulo ≈ azar 1/93).
**Pendiente de datos:** matriz humana de 93 colores de Kawakita et al. 2024 ([OSF 9xwr2](https://osf.io/9xwr2/)) y pesos de modelos abiertos (Hugging Face).

## Ficheros
- `gw_align.py`: Gromov-Wasserstein entrópico (POT), barrido de ε, acierto top-k, nulo por barajado del triángulo superior, RSA (Spearman).
- `colorspace.py`: distancias de referencia RGB y CIELAB desde hex.
- `llm_ratings.py`: disimilitud 0-7 por pares desde un LLM abierto; valor esperado sobre los dígitos 0-7 (determinista), media de ambos órdenes.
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
