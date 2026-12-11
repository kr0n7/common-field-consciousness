#!/usr/bin/env bash
# E10, extensión de escala (3-4 B). Mismo diseño que run.sh. ~2 h por modelo en 4 núcleos (bf16).
# Uso: bash code/E10/run_scale3b.sh [reps]
set -euo pipefail
export HF_HUB_DISABLE_XET=1
REPS=${1:-5}
pip install -q scipy pandas matplotlib accelerate jinja2
OUT=results/E10/scale3b; mkdir -p "$OUT"
for M in Qwen/Qwen2.5-3B-Instruct unsloth/Llama-3.2-3B-Instruct unsloth/gemma-3-4b-it; do
  tag=$(basename "$M")
  python3 code/E10/swarm.py --model "$M" --out "$OUT/raw_${tag}.csv" --reps "$REPS" --R 4 --k 2 --threads "${E10_THREADS:-4}"
done
python3 code/E10/analyze.py "$OUT/raw_*.csv" --out "$OUT" --metric adopt
python3 code/E10/analyze.py "$OUT/raw_*.csv" --out "$OUT" --metric mean_pb
