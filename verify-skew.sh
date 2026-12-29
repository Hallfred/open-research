#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/problems/honeycomb"
tmp=$(mktemp -d)
trap 'rm -f -- "$tmp/skew" "$tmp/skew.exe" "$tmp/records"; rmdir -- "$tmp"' EXIT
g++ -O3 -Wall -Wextra -std=c++20 verification/skew.cpp -o "$tmp/skew"
"$tmp/skew" > "$tmp/records"
diff --strip-trailing-cr -u skew-ratios.txt "$tmp/records"
python3 -m unittest verification.test_skew
python3 skew.py
