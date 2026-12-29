#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/problems/honeycomb"
tmp=$(mktemp -d)
trap 'rm -f -- "$tmp/paired" "$tmp/paired.exe" "$tmp/records"; rmdir -- "$tmp"' EXIT
export OMP_NUM_THREADS=2
g++ -O3 -Wall -Wextra -std=c++20 -fopenmp -DPAIRED_PRESSURE \
    verification/necklaces.cpp -o "$tmp/paired"
for h in {4..28..2}; do
    "$tmp/paired" "$h"
done > "$tmp/records"
diff -u paired-ratios.txt "$tmp/records"
python3 -m unittest verification.test_paired
python3 paired.py
