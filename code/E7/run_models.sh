#!/usr/bin/env bash
export HF_HUB_DISABLE_XET=1 E7_THREADS=2
C="$(dirname "$0")/llm_ratings.py"
# Usage: bash run_models.sh [output_dir] [colores.txt]
C=$(realpath "$C"); COL=$(realpath "${2:-$(dirname "$0")/data/colores.txt}")
mkdir -p "${1:-models}"; cd "${1:-models}"
run(){ [ -f "$2.npy" ] || python3 $C $1 "$COL" $2.npy ${@:3} > $2.log 2>&1; }
run Qwen/Qwen2.5-0.5B qwen2.5__0.5__base
run Qwen/Qwen2.5-0.5B-Instruct qwen2.5__0.5__instruct --chat
run Qwen/Qwen2.5-1.5B qwen2.5__1.5__base --one-order
run Qwen/Qwen2.5-1.5B-Instruct qwen2.5__1.5__instruct --chat --one-order
run Qwen/Qwen2.5-3B-Instruct qwen2.5__3__instruct --chat --one-order
run Qwen/Qwen2.5-7B-Instruct qwen2.5__7__instruct --chat --one-order
run Qwen/Qwen2.5-3B qwen2.5__3__base --one-order
run Qwen/Qwen2.5-7B qwen2.5__7__base --one-order
