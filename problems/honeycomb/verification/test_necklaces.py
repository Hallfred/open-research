"""Uncompressed checks of both intermediate scalings and the final ratios."""
from fractions import Fraction
import os
from pathlib import Path
import subprocess
import unittest


from necklaces import check_extremes, data, pressure, radii
from cylinders import certificate

def direct(h):
    size = 1 << h
    v = [1 << 113] * size
    for step in range(41):
        old = v
        v = v.copy()
        scalings = []
        for parity in (0, 1):
            for j in range(parity, h, 2):
                bit = 1 << j
                for i in range(size):
                    if not i & bit:
                        v[i], v[i | bit] = v[i] + v[i | bit], v[i]
            shift = max(v).bit_length() - 114
            v = [x >> shift for x in v]
            scalings += [shift, min(v)]
        for j in range(0, h, 2):
            pair = 3 << j
            for i in range(size):
                if not i & pair:
                    v[i] += v[i | pair]
        v = [v[(2*i) % size + (i >> (h-1))] for i in range(size)]
        if step < 40:
            shift = max(v).bit_length() - 114
            v = [x >> shift for x in v]
    q = [Fraction(x, y) for x, y in zip(v, old)]
    return scalings, min(q), max(q), old


class Necklaces(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("NECKLACES"), "run bash verify-necklaces.sh")
    def test_direct(self):
        for h in range(4, 15, 2):
            output = subprocess.check_output([os.environ["NECKLACES"], str(h)])
            k, rows, i, m, j, n, a, b, c, d = map(int, output.split())
            self.assertEqual(h, k)
            self.assertEqual(([i, m, j, n], Fraction(a, b), Fraction(c, d)), direct(h)[:3])

    def test_reflection_lost(self):
        witness = direct(8)[3]
        self.assertEqual(witness[1] - witness[2], 1)

    def test_height_choice(self):
        # A weaker lower bound cannot be attained in this relaxation.
        p = data()
        check_extremes(p, 28, 7)
        for k in (6, 8):
            with self.assertRaises(ValueError):
                check_extremes(p, 28, k)

    def test_exponential(self):
        lines = (Path(__file__).resolve().parents[1] / "necklace-ratios.txt").read_text().splitlines()
        for (h, (lo, hi)), line in zip(data().items(), lines, strict=True):
            left, right = radii(line, h)
            self.assertTrue(0 < lo < hi < 17)
            for x, y, lower in ((lo, left, True), (hi, right, False)):
                term = total = Fraction(1)
                for j in range(1, 121):
                    term *= x / j
                    total += term
                if lower:
                    self.assertLess(total + term*x/(121-x), y)
                else:
                    self.assertGreater(total, y)

    def test_prior_radii(self):
        p = data()
        for h, interval in certificate().items():
            lo, hi = pressure(interval)
            self.assertTrue(lo <= p[h][0] <= p[h][1] <= hi)

    def test_invalid(self):
        for record in ("4 2 1 3 2 3 4 5 6 7", "4 3 1 0 1 3 4 5 6 7",
                       "4 3 1 3 2 3 6 5 4 7", "4 3 3 3 1 3 4 5 6 7"):
            with self.assertRaises(ValueError):
                radii(record, 4)
