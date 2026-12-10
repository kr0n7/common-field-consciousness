#!/usr/bin/env bash
# Ejecuta E3.0 completo en CPU. Requiere red a ndownloader.figshare.com, huggingface.co
# y osf.io (MNE sample, 1,6 GB). Uso: bash code/E3.0/run.sh [dir_datos]
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
DATA=${1:-$HOME/e3_0_datos}   # fuera del repo: datos descargados = no confiables
mkdir -p "$DATA/enophones" "$DATA/mne" "$ROOT/results/E3.0"
pip install -q "universal-brain==0.1.1" mne scikit-learn h5py
export MNE_DATA="$DATA/mne"
export HF_HUB_DISABLE_XET=1   # usa la CDN LFS de HF, no cas-server.xethub
cd "$DATA/enophones"
[ -f EEG.mat ] || curl -fL --retry 4 -o EEG.mat https://ndownloader.figshare.com/files/44382758
[ -f Channels.csv ] || curl -fL --retry 4 -o Channels.csv https://ndownloader.figshare.com/files/44436653
sha256sum EEG.mat Channels.csv > "$ROOT/results/E3.0/sha256_datos.txt"
cd "$ROOT/code/E3.0"
python3 test_sintetico.py
python3 aec.py "$DATA/enophones/EEG.mat" --out "$ROOT/results/E3.0" | tee "$ROOT/results/E3.0/aec_log.txt"
python3 criterio_b.py --out "$ROOT/results/E3.0" --size tiny | tee "$ROOT/results/E3.0/criterio_b_log.txt"
