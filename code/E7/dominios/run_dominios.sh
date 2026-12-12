#!/usr/bin/env bash
# E7 amendment 2 queue: 5 models x 4 domains, resumable. Usage: bash run_dominios.sh [output_dir]
export HF_HUB_DISABLE_XET=1 E7_THREADS=${E7_THREADS:-4}
H=$(cd "$(dirname "$0")" && pwd); OUT=${1:-$H/modelos}; mkdir -p "$OUT"
for M in Qwen/Qwen2.5-3B-Instruct unsloth/Llama-3.2-3B-Instruct unsloth/gemma-3-4b-it Qwen/Qwen2.5-1.5B-Instruct Qwen/Qwen2.5-7B-Instruct; do
  n=$(basename $M | tr 'A-Z' 'a-z')
  for D in consonantes morse olores objetos; do
    f="$OUT/${D}__${n}.npy"
    [ -f "$f" ] || python3 "$H/ratings_dom.py" $M $D "$f" --chat --one-order > "$OUT/${D}__${n}.log" 2>&1
  done
done
echo FIN
