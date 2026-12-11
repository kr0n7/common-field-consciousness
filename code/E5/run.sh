#!/usr/bin/env bash
# Full, resumable E5: extraction -> pilot -> choice of (L, alpha) by fixed rule -> main.
# Usage: bash code/E5/run.sh   (relaunch after an interruption: resumes where it stopped)
# Requirements: pip install llama-cpp-python numpy scipy; ~13 GB of RAM.
set -euo pipefail
cd "$(dirname "$0")"
R=../../results/E5; mkdir -p "$R" "${E5_WORK:-$HOME/e5}"
export E5_MODEL=${E5_MODEL:-$HOME/models/gemma-3-27b-it-Q3_K_S.gguf}
export E5_CACHE=${E5_CACHE:-${E5_WORK:-$HOME/e5}/acts.npz}
PY=${PY:-python3}
[ -s "$E5_MODEL" ] || { mkdir -p "$(dirname "$E5_MODEL")"; curl -sfL -C - -o "$E5_MODEL" \
  https://huggingface.co/unsloth/gemma-3-27b-it-GGUF/resolve/main/gemma-3-27b-it-Q3_K_S.gguf; }
$PY e5.py extract 2>>"${E5_WORK:-$HOME/e5}/llama.err"
$PY e5.py pilot --out "$R/pilot.jsonl" 2>>"${E5_WORK:-$HOME/e5}/llama.err"
$PY analyze.py pilot "$R/pilot.jsonl" > "$R/pilot_summary.json"
read L A < <($PY -c "import json;c=json.load(open('$R/pilot_summary.json'))['chosen'];print(c['layer'],c['alpha'])")
echo "elegido: capa $L, alfa $A"
$PY e5.py main --layer "$L" --alpha "$A" --out "$R/trials.jsonl" 2>>"${E5_WORK:-$HOME/e5}/llama.err"
$PY analyze.py main "$R/trials.jsonl" > "$R/summary.json"
cat "$R/summary.json"
