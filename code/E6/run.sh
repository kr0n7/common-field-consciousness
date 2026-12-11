#!/usr/bin/env bash
# Full E6 on CPU (~1 h). Network: ndownloader.figshare.com + au-east.erc.monash.edu.au (DREAM),
# s3 physionet-open (Sleep-EDF, unsigned), huggingface.co + CDN (UBM). Usage: bash code/E6/run.sh [data_dir]
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
DATA=${1:-$HOME/e6_datos}          # outside the repo
OUT="$ROOT/results/E6"
mkdir -p "$DATA/dream" "$DATA/sedf" "$OUT"
pip install -q "universal-brain==0.1.1" mne scikit-learn xlrd joblib awscli
export HF_HUB_DISABLE_XET=1
cd "$DATA/sedf"
aws s3 sync --no-sign-request --only-show-errors s3://physionet-open/sleep-edfx/1.0.0/sleep-cassette/ sc/
aws s3 cp --no-sign-request s3://physionet-open/sleep-edfx/1.0.0/SC-subjects.xls .
cd "$DATA/dream"
[ -d "Tononi Serial Awakenings" ] || { curl -fL -C - --retry 6 -o t.zip https://ndownloader.figshare.com/files/71628679 && unzip -q t.zip && rm t.zip; }
[ -d "Zhang & Wamsley 2019" ] || { curl -fL -C - --retry 6 -o z.zip https://ndownloader.figshare.com/files/39504757 && unzip -q z.zip && rm z.zip; }
cd "$ROOT"
python3 code/E6/h2_sleepedf.py "$DATA/sedf/sc" "$DATA/sedf/SC-subjects.xls" --out "$OUT"
python3 code/E6/h2_explora.py "$DATA/sedf/sc" "$DATA/sedf/SC-subjects.xls" "$OUT"
python3 code/E6/h2c_ubm.py "$DATA/sedf/sc" "$DATA/sedf/SC-subjects.xls" --out "$OUT"
python3 code/E6/h1_dream.py features "$DATA/dream/Tononi Serial Awakenings" "$DATA/dream/Zhang & Wamsley 2019" --out "$OUT"
python3 code/E6/h1_dream.py stats --out "$OUT" --perm 1000
