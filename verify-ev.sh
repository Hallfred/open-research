#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/problems/ev"
python3 -B -m unittest -v verification.test_preview verification.test_notice verification.test_extensions verification.test_inverse
if [[ ${CHECK_FOUR_COVER:-0} == 1 ]]; then
    python3 -B -m verification.four_cover
fi
if [[ ${CHECK_FOUR_SMT:-0} == 1 ]]; then
    python3 -B -m verification.four_smt
fi
if [[ ${CHECK_FIVE_SMT:-0} == 1 ]]; then
    python3 -B -m verification.five
    python3 -B -m verification.exchange
fi
