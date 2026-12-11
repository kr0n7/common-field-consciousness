#!/usr/bin/env bash
# Same as run_ollama.sh, but without Ollama: same GGUFs downloaded from Hugging Face and served by
# llama-cpp-python with a compatible API (code/ollama_shim.py). Useful if ollama.com is not reachable.
# Requirements: pip install llama-cpp-python numpy. Resumable.  Usage: bash code/run_llamacpp.sh [N_E8]
set -euo pipefail
cd "$(dirname "$0")/.."
export MODELS_DIR=${MODELS_DIR:-$HOME/models}
N_E8=${1:-10000}; E8_MODEL=${E8_MODEL:-qwen2.5:1.5b}
mkdir -p "$MODELS_DIR" results/E4/raw results/E8 logs
dl() { [ -s "$MODELS_DIR/$1" ] || curl -sfL -o "$MODELS_DIR/$1" "https://huggingface.co/$2/resolve/main/$3"; }
dl qwen2.5-1.5b.gguf Qwen/Qwen2.5-1.5B-Instruct-GGUF qwen2.5-1.5b-instruct-q4_k_m.gguf
dl llama3.2-1b.gguf bartowski/Llama-3.2-1B-Instruct-GGUF Llama-3.2-1B-Instruct-Q8_0.gguf
dl gemma3-1b.gguf ggml-org/gemma-3-1b-it-GGUF gemma-3-1b-it-Q4_K_M.gguf
(cd "$MODELS_DIR" && sha256sum qwen2.5-1.5b.gguf llama3.2-1b.gguf gemma3-1b.gguf) > results/modelos_sha256.txt
for p in 11434 11435; do   # two independent instances (different processes)
  curl -s -m 2 http://127.0.0.1:$p/api/version >/dev/null || (nohup python3 code/ollama_shim.py --port $p > logs/shim_$p.log 2>&1 &)
done
sleep 5
curl -s http://127.0.0.1:11434/api/version | tee results/ollama_version.txt; echo
export OLLAMA_A=http://127.0.0.1:11434 OLLAMA_B=http://127.0.0.1:11435 OLLAMA_HOST=http://127.0.0.1:11434
cd code/E8
[ -f ../../results/E8/preguntas_fijadas.json ] || python3 pilot.py --model "$E8_MODEL" --k 40 | tee ../../logs/e8_pilot.log
python3 llm_trials.py --backend ollama --model "$E8_MODEL" --questions ../../results/E8/preguntas_fijadas.json \
  --n "$N_E8" --out ../../results/E8/ensayos_llm.csv | tee -a ../../logs/e8_run.log
python3 chsh.py ../../results/E8/ensayos_llm.csv --n-plan "$N_E8" > ../../results/E8/chsh_llm.json
cd ../E4
python3 run.py --config config_ollama.json --out ../../results/E4/raw/e4_ollama_cpu.jsonl | tee -a ../../logs/e4_run.log
E4_BOOT=1000 python3 analyze.py '../../results/E4/raw/e4_ollama_cpu.jsonl' ollama_cpu | tee ../../results/E4/summary_ollama_cpu.md
echo HECHO
