"""Exercise the full table layout, spectral inequalities and final interval."""
from fractions import Fraction as Q
import json
import os
from pathlib import Path
import subprocess
import unittest

import numpy as np

from filtered import run
from necklaces import radii
from verification.test_cylinders import transfer
from verification.trace_bins import check

ROOT = Path(__file__).resolve().parents[1]


def addresses(r, reps):
    """Lift each stored position to its original interleaved mask."""
    def even(x):
        return sum(((int(x) >> i) & 1) << (2*i) for i in range(r))

    return [even(x)+2*even(y) for y in reps for x in range(1 << r)]


def packed(values):
    return np.array([[(v >> (48*i)) % 2**48 for v in values] for i in range(4)],
                    dtype=np.uint64)


class Filtered(unittest.TestCase):
    def test_coordinate_changes(self):
        for r in range(2, 7):
            reps, maps = run.layout(r)
            offsets = addresses(r, reps)
            h = 2*r
            # A rotation-invariant vector near the carry limit. Distinguish
            # cyclic order, odd/even sites and words with nontrivial periods.
            def sample(i):
                rotations = [((i << k) | (i >> (h-k))) % (1 << h)
                             for k in range(0, h, 2)]
                return (1 << 160)-1-min(rotations)**3

            v = [sample(i) for i in range(1 << h)]
            projected = packed([v[i] for i in offsets])
            for j in range(2):
                v = transfer(v, h)
                projected = run.column(projected, r, reps, maps)
                self.assertEqual(list(run.integers(projected)), [v[i] for i in offsets])

    def test_extrema(self):
        for r in (2, 3, 4, 5):
            v = [2**159]*(1 << (2*r))
            for _ in range(54):
                w = transfer(v, 2*r)
                shift = max(w).bit_length()-160
                v = [x >> shift for x in w]
            raw = [Q(a, b) for a, b in zip(transfer(v, 2*r), v)]
            self.assertEqual((min(raw), max(raw)), run.ratios(r))

    def test_spectra(self):
        # Test both signs with repeated and zero eigenvalues, allowing
        # nonzero uncertainty in every power sum.
        leading = Q(1001, 1000)
        for other in ([], [Q(0)], [Q(1, 60)]*3,
                      [Q(j, 1000) for j in range(18)]):
            sums = {r: sum(x**r for x in [leading]+other) for r in range(2, 14)}
            eps = Q(1, 10**44)
            table = {r: (s-eps, s+eps) for r, s in sums.items()}
            for b in (Q(1, 25), Q(3, 125)):
                self.assertLessEqual(run.root(table, run.LOW, b), leading)
            self.assertGreaterEqual(run.root(table, run.HIGH, 0), leading)
            lo, hi = run.enclosure(table)
            # Check log(1.001) via the alternating series at 0.001.
            partial = sum(Q((-1)**(k-1), k*1000**k) for k in range(1, 21))
            self.assertLessEqual(lo, run.CENTER+partial/(2*run.N))
            self.assertGreaterEqual(hi, run.CENTER+(partial+Q(1, 21*1000**21))/(2*run.N))

    def test_refusals(self):
        with self.assertRaises(ArithmeticError):
            run.polynomial([1, -1], Q(1, 25))
        with self.assertRaises(ArithmeticError):
            run.enclosure({12: (Q(1), Q(1)), 13: (Q(1), Q(1))})
        with self.assertRaises(ArithmeticError):
            run.enclosure({12: (Q(1), Q(1)), 13: (Q(1001, 1000), Q(3, 2))})
        with self.assertRaises(ValueError):
            run.ratios(14)

    @unittest.skipUnless(os.environ.get("FILTER_QUOTIENT"), "run bash verify-filtered.sh")
    def test_full(self):
        lines = (ROOT / "necklace-ratios.txt").read_text().splitlines()
        records = {}
        table = {}
        for r in range(2, 14):
            record = subprocess.check_output([os.environ["FILTER_QUOTIENT"], str(2*r)],
                                             text=True).strip()
            self.assertEqual(record, lines[r-2])
            a, b = radii(record, 2*r)
            lo, hi = run.ratios(r)
            self.assertTrue(a <= hi and lo <= b)
            records[r] = lo, hi
            table[r] = run.traces(r, (lo, hi))
        claim = json.loads((ROOT / "filtered/claim.json").read_text())
        interval = tuple(map(Q, claim["interval"]))
        self.assertEqual(run.enclosure(table), interval)
        check(records, run.LOW, run.HIGH, interval)
        a, b = interval
        self.assertEqual(b-a, Q(137651, 10**36))
        self.assertTrue(Q("0.581700366379569565962363075145") < a < b
                        < Q("0.581700366379569565962363076130"))
