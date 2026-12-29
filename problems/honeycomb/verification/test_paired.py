"""Check paired pressure traces and the degree-14 signed filters."""
from fractions import Fraction as Q
from pathlib import Path
import unittest

import necklaces
import paired as p
from verification.test_cylinders import row_trace, torus, transfer
from verification.test_necklaces import direct


ROOT = Path(p.__file__).parent
RECORDS = (ROOT / "paired-ratios.txt").read_text().splitlines()


class Paired(unittest.TestCase):
    def test_reference_envelopes(self):
        old = Path(necklaces.__file__).with_name("necklace-ratios.txt").read_text().splitlines()
        self.assertEqual([" ".join(line.split()[:10]) for line in RECORDS], old)
        for h, line in zip(range(4, 29, 2), RECORDS, strict=True):
            lo, hi = p.paired(line, h)
            self.assertTrue(0 < hi-lo < lo*Q(2, 10**45))

    def test_ladder(self):
        for n in (4, 6, 8, 10):
            self.assertEqual(p.ladder(n), row_trace(2, n))
            self.assertEqual(p.ladder(n), torus(2, n))

    def test_uncompressed_products(self):
        # Recreate the witness directly at heights 4 through 14.
        for line in RECORDS[:6]:
            numbers = list(map(int, line.split()))
            h = numbers[0]
            v = direct(h)[-1]
            rotated = [v[((i << 1) % (1 << h)) + (i >> (h-1))] for i in range(1 << h)]

            def dot(y):
                return sum(a*b for a, b in zip(rotated, y, strict=True))

            den, a, b = (p.decode(numbers[i:i+8]) for i in (10, 18, 26))
            self.assertEqual(den, dot(v))
            self.assertEqual(a, dot(transfer([x % (1 << 57) for x in v], h)))
            self.assertEqual(b, dot(transfer([x >> 57 for x in v], h)))
            self.assertEqual(a+(b << 57), dot(transfer(v, h)))

    def test_signed_endpoint_checks(self):
        s = p.traces(RECORDS)
        a, b = p.check(s)
        self.assertEqual(b-a, Q(25955, 10**38))
        for left, right in ((a+Q(1, 10**38), b), (a, b-Q(1, 10**38))):
            with self.assertRaisesRegex(ArithmeticError, "endpoint not certified"):
                p.check(s, left, right)

    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            p.paired(RECORDS[0]+" 1", 4)
        with self.assertRaises(ValueError):
            p.decode([1 << 60]*8)
        with self.assertRaises(ArithmeticError):
            p.positive_shift([1, -1], 1)
        with self.assertRaises(ValueError):
            p.exp_bounds(Q(33))
        with self.assertRaises(ValueError):
            p.ladder(3)


if __name__ == "__main__":
    unittest.main()
