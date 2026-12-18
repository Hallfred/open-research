#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/problems/honeycomb"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 rate.py
g++ -O3 -Wall -Wextra -std=c++20 verification/correlation.cpp -o "$tmp/correlation"
"$tmp/correlation" | tee "$tmp/correlation.txt"
diff -u expected-correlation.txt "$tmp/correlation.txt"
python3 -m unittest verification.test_bridges
if [[ ${CHECK_CORRELATION:-0} == 1 ]]; then
    python3 verification/correlation.py > "$tmp/masks.txt"
    diff -u "$tmp/correlation.txt" "$tmp/masks.txt"
fi
