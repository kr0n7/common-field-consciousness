#!/usr/bin/env bash
# Corrida E8 (piloto + CHSH) y E4 con modelos abiertos en CPU vía Ollama.
# Requisitos: python3 + numpy, ollama en PATH (o OLLAMA_BIN). Reanudable: volver a lanzar continúa.
# Uso: bash code/run_ollama.sh [N_E8]     (N_E8 = ensayos CHSH totales; por defecto 10000)
set -euo pipefail
cd "$(dirname "$0")/.."
OLLAMA_BIN=${OLLAMA_BIN:-ollama}
N_E8=${1:-10000}
E8_MODEL=${E8_MODEL:-qwen2.5:1.5b}
mkdir -p results/E4/raw results/E8 logs
export OLLAMA_NUM_PARALLEL=1 OLLAMA_MAX_LOADED_MODELS=3
# dos instancias independientes del servidor (procesos y puertos distintos) para E8
for p in 11434 11435; do
  curl -s -m 2 http://127.0.0.1:$p/api/version >/dev/null || \
    (OLLAMA_HOST=127.0.0.1:$p OLLAMA_MODELS=${OLLAMA_MODELS:-$HOME/.ollama/models} nohup "$OLLAMA_BIN" serve > logs/ollama_$p.log 2>&1 &)
done
sleep 5
for m in qwen2.5:1.5b llama3.2:1b gemma3:1b; do OLLAMA_HOST=127.0.0.1:11434 "$OLLAMA_BIN" pull $m; done
"$OLLAMA_BIN" --version | tee results/ollama_version.txt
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
