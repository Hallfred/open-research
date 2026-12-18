#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/problems/honeycomb"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python=$(command -v "${CERT_PYTHON:-python3}")
cpu=$("$python" -I -S -c 'import os; print(min(os.sched_getaffinity(0)))')

# The program gets only its own source. No local ratios, moments or claim.
mkdir "$tmp/work"
cp certified/run.py "$tmp/work/"
export CERT_OUTPUT="$tmp/output.txt"
(
    cd "$tmp/work"
    timeout 600 taskset -c "$cpu" prlimit --as=2000000000 --cpu=600 "$python" -I -S run.py
) | tee "$CERT_OUTPUT"

# These extra checks are outside the standalone program's resource budget.
export CERT_QUOTIENT="$tmp/quotient" OMP_NUM_THREADS=1
g++ -O3 -Wall -Wextra -std=c++20 -fopenmp verification/necklaces.cpp -o "$CERT_QUOTIENT"
"$python" -B -S -m unittest verification.test_certified
