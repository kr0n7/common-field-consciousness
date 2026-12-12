#!/usr/bin/env bash
# E5 amendment 2, resumable: (C0) OLMo-3.1-32B SFT/DPO/final to Q2_K, (C) H2 with OLMo by stage,
# (B) probe in Gemma, (A) alpha sweep in Gemma. Rerun after an interruption: it resumes.
# Requirements: llama-cpp-python, numpy, scipy, gguf; llama-quantize binary (QUANT=...).
set -euo pipefail
cd "$(dirname "$0")"
W=${E5_WORK:-$HOME/e5}; OL=${OLMO_DIR:-$HOME/olmo}; PY=${PY:-python3}; QUANT=${QUANT:-llama-quantize}
R=../../results/E5/enmienda2; mkdir -p "$R" "$W" "$OL"
GEMMA=${E5_MODEL:-$HOME/models/gemma-3-27b-it-Q3_K_S.gguf}
HF=https://huggingface.co/FBTMAML
declare -A SRC=(
  [sft]="dl $HF/Olmo-3.1-32B-Instruct-SFT-GGUF/resolve/main/Olmo-3.1-32B-Instruct-SFT-Q8_0.gguf"
  [dpo]="stream $HF/Olmo-3.1-32B-Instruct-DPO-GGUF/resolve/main/Olmo-3.1-32B-Instruct-DPO-bf16.gguf"
  [final]="dl $HF/Olmo-3.1-32B-Instruct-GGUF/resolve/main/Olmo-3.1-32B-Instruct-Q8_0.gguf"
)
# The DPO Q8_0 and Q4_K_M files in that repo are corrupt (zeroed header): convert from BF16 instead.

prep() {  # $1 = etapa
  local s=$1 q2="$OL/olmo-$1-Q2_K.gguf" q8="$OL/olmo-$1-Q8_0.gguf"
  [ -s "$q2" ] && return
  read -r how url <<< "${SRC[$s]}"
  if [ ! -e "$q8.ok" ]; then
    if [ "$how" = dl ]; then curl -sfL --retry 10 -C - -o "$q8" "$url"; else $PY stream_q8.py "$url" "$q8"; fi
    touch "$q8.ok"
  fi
  $QUANT --allow-requantize "$q8" "$q2.tmp" Q2_K 4 > "$OL/quant_$s.log" 2>&1
  mv "$q2.tmp" "$q2"; rm -f "$q8" "$q8.ok"
  (cd "$OL" && sha256sum "olmo-$s-Q2_K.gguf") >> "$R/olmo_sha256.txt"
}

# Limited disk (~60 GB): SFT and DPO first; deleted before preparing final; Gemma last.
done_run() { [ -s "$R/olmo_$1/summary.json" ]; }
for s in sft dpo; do done_run $s || prep $s; done

# C. H2: OLMo by stage
for s in sft dpo final; do
  if [ $s = final ]; then rm -f "$OL"/olmo-sft-Q2_K.gguf "$OL"/olmo-dpo-Q2_K.gguf; done_run final || prep final; fi
  done_run $s && continue
  D=$R/olmo_$s; mkdir -p "$D"; M="$OL/olmo-$s-Q2_K.gguf"; C="$W/acts_olmo_$s.npz"
  E5_CACHE=$C $PY e5.py extract --model "$M" --tmpl chatml 2>>"$W/llama.err"
  E5_CACHE=$C $PY e5.py pilot --model "$M" --tmpl chatml --layers 21 32 43 --out "$D/pilot.jsonl" 2>>"$W/llama.err"
  $PY analyze.py pilot "$D/pilot.jsonl" > "$D/pilot_summary.json"
  read L A < <($PY -c "import json;c=json.load(open('$D/pilot_summary.json'))['chosen'];print(c['layer'],c['alpha'])")
  echo "OLMo $s: layer $L, alpha $A"
  E5_CACHE=$C $PY e5.py main --model "$M" --tmpl chatml --light --layer "$L" --alpha "$A" --out "$D/trials.jsonl" 2>>"$W/llama.err"
  $PY analyze.py main "$D/trials.jsonl" > "$D/summary.json"
done
$PY analyze2.py h2 "$R" > "$R/h2_summary.json"
rm -f "$OL"/olmo-final-Q2_K.gguf

[ -s "$GEMMA" ] || curl -sfL --retry 10 -C - -o "$GEMMA" https://huggingface.co/unsloth/gemma-3-27b-it-GGUF/resolve/main/gemma-3-27b-it-Q3_K_S.gguf

# B. probe in Gemma (layer 31; alpha 4 and 8; gaslight)
E5_CACHE=$W/acts.npz $PY e5.py probe --model "$GEMMA" --layer 31 --alphas 4 8 --out "$W/probe.npz" 2>>"$W/llama.err"
[ -s "$R/probe_summary.json" ] || $PY analyze2.py probe "$W/probe.npz" "$W/acts.npz" > "$R/probe_summary.json"

# A. alpha sweep in Gemma (layer 31, 64 tokens)
E5_CACHE=$W/acts.npz $PY e5.py sweep --model "$GEMMA" --layer 31 --alphas 4 5 6 --max-new 64 --out "$R/sweep.jsonl" 2>>"$W/llama.err"
$PY analyze2.py sweep "$R/sweep.jsonl" ../../results/E5/trials.jsonl > "$R/sweep_summary.json"
echo DONE
