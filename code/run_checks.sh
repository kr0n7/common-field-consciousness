#!/usr/bin/env bash
# Deterministic checks that need no participant data, model weights or network downloads.
# Same commands as the CI "python" job. Usage: bash code/run_checks.sh
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PY="${PYTHON:-python3}"
cd "$ROOT"
echo "== compileall"; "$PY" -m compileall -q code
echo "== E8 CHSH pipeline (local bound, quantum, signalling, PR box, post-selection)"; (cd code/E8 && "$PY" -m pytest -q test_chsh.py)
echo "== E8-B sealed ingestion (valid and leaked/invalid pairs)"; (cd code/E8/humanos && "$PY" test_ingesta.py)
echo "== E14 Lempel-Ziv complexity"; (cd code/E14 && "$PY" test_lz.py)
echo "== E3.0 synthetic ground truth (coupling detected, null not detected)"; (cd code/E3.0 && "$PY" test_sintetico.py)
echo "== F8 fixed-marginal bound (LP vs Frechet-Hoeffding, synthetic marginals)"; (cd code/F8 && "$PY" fixed_marginals.py --selftest)
echo "all checks passed"
