#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/problems/honeycomb"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++20 -Wall -Wextra -O3 -fPIC -shared verification/row_grid.cpp -o "$tmp/grid.so"
python3 -m verification.path_audit "$tmp/grid.so"
