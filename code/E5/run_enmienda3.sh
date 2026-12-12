#!/usr/bin/env bash
# E5 amendment 3, resumable: OLMo-3.1-32B SFT at alpha 4 and DPO at alpha 2 (layer 21, logits only),
# paired with the amendment 2 runs. Requirements as run_enmienda2.sh.
set -euo pipefail
cd "$(dirname "$0")"
W=${E5_WORK:-$HOME/e5}; OL=${OLMO_DIR:-$HOME/olmo}; PY=${PY:-python3}; QUANT=${QUANT:-llama-quantize}
R=../../results/E5/enmienda3; R2=../../results/E5/enmienda2; mkdir -p "$R" "$W" "$OL"
HF=https://huggingface.co/FBTMAML
declare -A SRC=(
  [sft]="dl $HF/Olmo-3.1-32B-Instruct-SFT-GGUF/resolve/main/Olmo-3.1-32B-Instruct-SFT-Q8_0.gguf"
  [dpo]="stream $HF/Olmo-3.1-32B-Instruct-DPO-GGUF/resolve/main/Olmo-3.1-32B-Instruct-DPO-bf16.gguf"
)
declare -A ALPHA=([sft]=4 [dpo]=2)
prep() {
  local s=$1 q2="$OL/olmo-$1-Q2_K.gguf" q8="$OL/olmo-$1-Q8_0.gguf"
  [ -s "$q2" ] && return
  read -r how url <<< "${SRC[$s]}"
  if [ ! -e "$q8.ok" ]; then
    if [ "$how" = dl ]; then curl -sfL --retry 10 -C - -o "$q8" "$url"; else $PY stream_q8.py "$url" "$q8"; fi
    touch "$q8.ok"
  fi
  $QUANT --allow-requantize "$q8" "$q2.tmp" Q2_K 4 > "$OL/quant_$s.log" 2>&1
  mv "$q2.tmp" "$q2"; rm -f "$q8" "$q8.ok"
}
for s in sft dpo; do
  a=${ALPHA[$s]}; D=$R/olmo_${s}_a$a; mkdir -p "$D"
  [ -s "$D/done" ] && continue
  prep $s
  M="$OL/olmo-$s-Q2_K.gguf"
  h=$(sha256sum "$M" | cut -d' ' -f1); echo "$h  olmo-$s-Q2_K.gguf" >> "$R/olmo_sha256.txt"
  grep -q "$h" "$R2/olmo_sha256.txt" && echo "sha256 matches amendment 2" || echo "WARNING: sha256 differs from amendment 2" | tee "$D/sha_mismatch"
  E5_CACHE=$W/acts_olmo_$s.npz $PY e5.py main --model "$M" --tmpl chatml --no-gen --layer 21 --alpha "$a" --out "$D/trials.jsonl" 2>>"$W/llama.err"
  touch "$D/done"; rm -f "$M"
done
$PY analyze2.py h3 ../../results/E5 > "$R/summary.json"
cat "$R/summary.json"; echo DONE
