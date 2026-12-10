#!/usr/bin/env bash
# Ejecuta E10 completo. Requiere acceso a huggingface.co.
# Uso: bash code/E10/run.sh [reps]
set -euo pipefail
export HF_HUB_DISABLE_XET=1
REPS=${1:-10}
pip install -q scipy pandas matplotlib accelerate
mkdir -p results/E10
for M in Qwen/Qwen2.5-0.5B-Instruct HuggingFaceTB/SmolLM2-360M-Instruct; do
  tag=$(basename "$M")
  python3 code/E10/swarm.py --model "$M" --out "results/E10/raw_${tag}.csv" --reps "$REPS" --R 4 --k 2 --threads "${E10_THREADS:-4}"
done
python3 code/E10/analyze.py "results/E10/raw_*.csv" --out results/E10 --metric adopt
python3 code/E10/analyze.py "results/E10/raw_*.csv" --out results/E10 --metric mean_pb
