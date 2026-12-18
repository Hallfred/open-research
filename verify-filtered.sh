#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/problems/honeycomb"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export FILTER_QUOTIENT="$tmp/quotient" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
g++ -O3 -Wall -Wextra -std=c++20 -fopenmp verification/necklaces.cpp -o "$FILTER_QUOTIENT"
"${FILTER_PYTHON:-python3}" -B -m unittest verification.test_filtered
