#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/problems/honeycomb"
tmp=$(mktemp -d)
trap 'rm -f -- "$tmp/angular" "$tmp/angular.exe" "$tmp/records"; rmdir -- "$tmp"' EXIT
g++ -O3 -Wall -Wextra -std=c++20 verification/angular.cpp -o "$tmp/angular"
"$tmp/angular" > "$tmp/records"
diff --strip-trailing-cr -u angular-ratios.txt "$tmp/records"
python3 -m unittest verification.test_angular
python3 angular.py
