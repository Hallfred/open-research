#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/problems/honeycomb"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++20 -O3 -Wall -Wextra verification/cylinder.cpp -o "$tmp/cylinder"
CYLINDER="$tmp/cylinder" python3 -m unittest verification.test_cylinders
for h in 8 10 12 20 22 24; do
    "$tmp/cylinder" "$h"
done > "$tmp/ratios"
diff -u cylinder-ratios.txt "$tmp/ratios"
python3 cylinders.py | tee "$tmp/candidates"
diff -u expected-cylinders.txt "$tmp/candidates"
g++ -std=c++20 -O3 -Wall -Wextra verification/subsets.cpp -o "$tmp/subsets"
while read -r row; do
    "$tmp/subsets" <<< "$row"
done < "$tmp/ratios"
