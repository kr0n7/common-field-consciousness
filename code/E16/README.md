# E16 code
`events.py` (fixed with the preregistration), `embed.py` (all-MiniLM-L6-v2 via the ONNX export in the same Hugging Face repo; no torch), `analyze.py` (windows, surrogate null, robustness variants; embeddings cached in chunks so a restart resumes).
```
HF_HUB_DISABLE_XET=1 python analyze.py dream_search_2025-12-28T15_50_30.592Z.csv ../../results/E16
```
