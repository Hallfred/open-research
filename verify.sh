#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/problems/honeycomb"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -O3 -std=c++20 moments.cpp -o "$tmp/count"
"$tmp/count" > "$tmp/moments.txt"
diff -u moments.txt "$tmp/moments.txt"
python3 run.py | tee "$tmp/result.json"
diff -u expected.json "$tmp/result.json"

# Check the entire extension directly from finite matching polynomials.
g++ -O3 -std=c++20 -DORDER=42 verification/rectangles.cpp -o "$tmp/rectangles"
"$tmp/rectangles" > "$tmp/finite.txt"
cat moments.txt moments-29-42.txt | diff -u - "$tmp/finite.txt"
python3 radau.py | tee "$tmp/radau.txt"
diff -u expected-radau.txt "$tmp/radau.txt"
python3 verification/hermite.py
python3 verification/packed.py 28
python3 -m unittest verification.test_audit

# Compare four extended moments using a symmetry-reduced path tree.
g++ -O3 -std=c++20 verification/symmetric_walks.cpp -o "$tmp/symmetric"
"$tmp/symmetric" > "$tmp/walks.txt"
head -n 33 "$tmp/finite.txt" | diff -u - "$tmp/walks.txt"

# The complete depth-42 walk check is slower on a single core.
walk_order=${WALK_ORDER:-36}
case "$walk_order" in 36|42) ;; *) echo "Use WALK_ORDER=36 or 42" >&2; exit 1 ;; esac
g++ -O3 -std=c++20 -DORDER="$walk_order" verification/cached_walks.cpp -o "$tmp/cached"
"$tmp/cached" > "$tmp/cached.txt"
head -n "$((walk_order+1))" "$tmp/finite.txt" | diff -u - "$tmp/cached.txt"
echo "Cached walk audit passed through order $walk_order"

# Reconstruct the 49 moments from 64-bit residues. Keep the full-order
# comparison with the older four-diagonal sweep optional for slower hosts.
g++ -O3 -std=c++20 verification/strips.cpp -o "$tmp/strips"
"$tmp/strips" > "$tmp/residues.txt"
python3 verification/lift.py < "$tmp/residues.txt" > "$tmp/lifted.txt"
cat "$tmp/finite.txt" moments-43-48.txt | diff -u - "$tmp/lifted.txt"
if [[ ${CHECK_RECTANGLES:-0} == 1 ]]; then
    g++ -O3 -std=c++20 -DORDER=48 -DRESIDUES_ONLY verification/rectangles.cpp -o "$tmp/alternate"
    "$tmp/alternate" > "$tmp/alternate.txt"
    diff -u "$tmp/residues.txt" "$tmp/alternate.txt"
    echo "Independent rectangle residues agree through order 48"
fi
python3 extended.py | tee "$tmp/extended.txt"
diff -u expected-extended.txt "$tmp/extended.txt"

# Invert local edge marginals independently of the box log derivatives.
g++ -O3 -std=c++20 -DORDER=58 verification/inverse.cpp -o "$tmp/inverse"
"$tmp/inverse" > "$tmp/corrections.txt"
python3 -m verification.test_inverse 58 < "$tmp/corrections.txt"
python3 verification/revert.py 58 < "$tmp/corrections.txt" > "$tmp/reverted.txt"
cat "$tmp/lifted.txt" moments-49-58.txt | diff -u - "$tmp/reverted.txt"
python3 -m unittest verification.test_inverse
python3 high_order.py | tee "$tmp/high.txt"
diff -u expected-58.txt "$tmp/high.txt"
