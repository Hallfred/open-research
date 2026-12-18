"""Local checks for the portable three-file certificate. No remote operations."""
from fractions import Fraction as Q
import json
import os
from pathlib import Path
import subprocess
import unittest

from certified import run
from necklaces import radii
from verification.test_cylinders import row_trace, torus

HERE = Path(__file__).resolve().parents[1]
PACKAGE = HERE / "certified"
BENCHMARK = Q("0.58170036482"), Q("0.58170036794")


def interval(data):
    if not isinstance(data, dict) or set(data) != {"interval"}:
        raise ValueError("missing interval")
    ends = data["interval"]
    if not isinstance(ends, list) or len(ends) != 2 or not all(isinstance(x, str) for x in ends):
        raise ValueError("expected two exact strings")
    a, b = map(Q, ends)
    if not BENCHMARK[0] < a < b < BENCHMARK[1]:
        raise ValueError("both endpoints must improve for this candidate")
    return a, b


def direct_column(v, h, parity):
    # Enumerate incoming and outgoing masks. Each vertical pair that
    # avoids both sets of horizontal dimers can independently be used.
    pairs = [(1 << i) | (1 << ((i+1) % h)) for i in range(parity, h, 2)]
    result = [0]*len(v)
    for incoming, value in enumerate(v):
        if value:
            for outgoing in range(len(v)):
                if not incoming & outgoing:
                    blocked = incoming | outgoing
                    result[outgoing] += value << sum(not p & blocked for p in pairs)
    return result


def exponential(x):
    if not 0 <= x <= 12:
        raise ValueError("argument outside tested range")
    term = total = Q(1)
    for j in range(1, 121):
        term *= x/j
        total += term
    return total, total+term*x/(121-x)


class Certified(unittest.TestCase):
    def test_free_boxes(self):
        # Open both seams. Sites with no vertical partner only forbid
        # simultaneous incoming and outgoing horizontal edges.
        for h, n, expected in ((1, 2, 2), (2, 3, 18), (2, 5, 148), (4, 4, 2679)):
            v = [1] + [0]*((1 << h)-1)
            for col in range(n):
                row = 0
                while row < h:
                    bit = 1 << row
                    if (row+col) % 2 == 0 and row+1 < h:
                        run.pair(v, bit, 2*bit)
                        row += 2
                    else:
                        for i in range(len(v)):
                            if not i & bit:
                                v[i], v[i+bit] = v[i]+v[i+bit], v[i]
                        row += 1
            self.assertEqual(v[0], expected)

    def test_transfer(self):
        for h in (4, 6):
            for i in range(1 << h):
                v = [0]*(1 << h)
                v[i] = 1
                expected = direct_column(direct_column(v, h, 0), h, 1)
                run.two_columns(v, h)
                self.assertEqual(v, expected)

    def test_closing_seams(self):
        for h, n in ((4, 4), (4, 6), (6, 4), (6, 6)):
            total = 0
            for i in range(1 << h):
                v = [0]*(1 << h)
                v[i] = 1
                for _ in range(n//2):
                    run.two_columns(v, h)
                total += v[i]
            self.assertEqual(total, torus(h, n))
            self.assertEqual(total, row_trace(h, n))

    def test_ratios(self):
        h = 6
        v = [1]*(1 << h)
        for _ in range(17):
            previous = v
            v = direct_column(direct_column(v, h, 0), h, 1)
        q = [Q(y, x) for y, x in zip(v, previous)]
        self.assertEqual(run.ratios(h), (min(q), max(q)))
        for h in (2, 5):
            with self.assertRaises(ValueError):
                run.ratios(h)

    def test_output(self):
        claim = interval(json.loads((PACKAGE / "claim.json").read_text()))
        if "CERT_OUTPUT" in os.environ:
            # Require equality even though the contract also allows containment.
            line, = Path(os.environ["CERT_OUTPUT"]).read_text().splitlines()
            self.assertEqual(interval(json.loads(line)), claim)
        for data in ({"interval": [0.58, 0.59]}, {"interval": ["1", "0"]},
                     {"lower": "0", "upper": "1"}, {"interval": ["0", "1"]}):
            with self.assertRaises(ValueError):
                interval(data)

    def test_grid(self):
        # Recompute the one-column radii using the rotation quotient.
        # This uses a different vector, different transfer and no log series.
        lines = (HERE / "necklace-ratios.txt").read_text().splitlines()

        def bounds(h):
            line = lines[h//2-2]
            if "CERT_QUOTIENT" in os.environ:
                new = subprocess.check_output([os.environ["CERT_QUOTIENT"], str(h)], text=True)
                self.assertEqual(new.strip(), line)
            return radii(line, h)

        a, b = interval(json.loads((PACKAGE / "claim.json").read_text()))
        step = Q(1, 10**24)
        l, u = bounds(18)
        m, n = bounds(20)
        # Enclose the ideal cylinder expressions strictly inside the
        # rounding cells, including the adjacent excluded grid points.
        for x, k, left, right in ((a, 2, m/u, n/l), (b-step, 20, m, n)):
            self.assertLess(exponential(k*x)[1], left)
            self.assertGreater(exponential(k*(x+step))[0], right)

    def test_log_signs(self):
        for x in (1, 2, 3, Q(17, 4), 10000):
            a, b = run.log_bounds(x)
            self.assertIsInstance(a, Q)
            self.assertIsInstance(b, Q)
            self.assertLessEqual(exponential(a)[1], x)
            self.assertGreaterEqual(exponential(b)[0], x)
        with self.assertRaises(ValueError):
            run.log_bounds(Q(1, 2))
