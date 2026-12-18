#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/problems/honeycomb"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export OMP_NUM_THREADS=2
export NECKLACES="$tmp/necklaces"
g++ -O3 -Wall -Wextra -std=c++20 -fopenmp verification/necklaces.cpp -o "$NECKLACES"
python3 -m unittest verification.test_necklaces
for h in {4..28..2}; do
    "$NECKLACES" "$h"
done > "$tmp/ratios"
diff -u necklace-ratios.txt "$tmp/ratios"
python3 necklaces.py | tee "$tmp/result"
diff -u expected-necklaces.txt "$tmp/result"

# Reuse the checked height-28 pressure in the finite double-cover argument.
python3 -m unittest verification.test_winding
python3 winding.py | tee "$tmp/winding"
diff -u expected-winding.txt "$tmp/winding"

# Weight monotone cycles by local deletion and separate a single descent.
python3 -m unittest verification.test_winding_paths
python3 winding_paths.py | tee "$tmp/paths"
diff -u expected-paths.txt "$tmp/paths"

# Rational constants in the general finite-height theorem.
python3 rate.py
