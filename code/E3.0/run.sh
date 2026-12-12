#!/usr/bin/env bash
# Runs the full E3.0 on CPU. Requires network access to ndownloader.figshare.com, huggingface.co
# and osf.io (MNE sample, 1.6 GB). Usage: bash code/E3.0/run.sh [data_dir]
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
DATA=${1:-$HOME/e3_0_datos}   # outside the repo: downloaded data = untrusted
mkdir -p "$DATA/enophones" "$DATA/mne" "$ROOT/results/E3.0"
pip install -q "universal-brain==0.1.1" mne scikit-learn h5py
export MNE_DATA="$DATA/mne"
export HF_HUB_DISABLE_XET=1   # uses the HF LFS CDN, not cas-server.xethub
cd "$DATA/enophones"
[ -f EEG.mat ] || curl -fL --retry 4 -o EEG.mat https://ndownloader.figshare.com/files/44382758
[ -f Channels.csv ] || curl -fL --retry 4 -o Channels.csv https://ndownloader.figshare.com/files/44436653
sha256sum EEG.mat Channels.csv > "$ROOT/results/E3.0/sha256_datos.txt"
cd "$ROOT/code/E3.0"
python3 test_sintetico.py
python3 aec.py "$DATA/enophones/EEG.mat" --out "$ROOT/results/E3.0" | tee "$ROOT/results/E3.0/aec_log.txt"
python3 criterio_b.py --out "$ROOT/results/E3.0" --size tiny | tee "$ROOT/results/E3.0/criterio_b_log.txt"
