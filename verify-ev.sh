#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/problems/ev"
python3 -B -m unittest -v verification.test_preview verification.test_notice verification.test_inverse
