#!/usr/bin/env bash
# Runs CFC/Check.lean and fails if any main theorem depends on an axiom other than
# propext, Classical.choice or Quot.sound (for example sorryAx). Run from formal/.
set -euo pipefail
out="$(lake env lean CFC/Check.lean)"
echo "$out"
if echo "$out" | grep -q "sorryAx"; then echo "::error::sorryAx found"; exit 1; fi
n_lines=$(echo "$out" | grep -c "depends on axioms\|does not depend on any axioms" || true)
n_expected=$(grep -c "^#print axioms" CFC/Check.lean)
if [ "$n_lines" -ne "$n_expected" ]; then echo "::error::expected $n_expected axiom reports, got $n_lines"; exit 1; fi
extra="$(echo "$out" | grep -oE "\[[^]]*\]" | tr -d '[]' | tr ',' '\n' | sed 's/ //g' | grep -vxE "propext|Classical\.choice|Quot\.sound|" || true)"
if [ -n "$extra" ]; then echo "::error::unexpected axioms: $extra"; exit 1; fi
echo "axiom audit passed ($n_expected theorems)"
