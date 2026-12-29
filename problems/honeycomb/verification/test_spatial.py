"""Check constants and a finite application of spatial.md with rational arithmetic."""
from fractions import Fraction as Q
from pathlib import Path
import sys
import unittest

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from boundary import MIN_WIDTH, PAD, rates
from necklaces import data


class Spatial(unittest.TestCase):
    def test_base_and_ratios(self):
        # All upper bounds below are nonnegative sums of c H^j b^H.
        # A factor ((H+1)/H)^j b below 1 at H=8 suffices thereafter.
        h = 8
        a, r = Q(3, 4), Q(1, 4)**h
        d = 336*h*r
        self.assertLess(a**5, Q(1, 4))
        self.assertLess(d, Q(5, 100))
        self.assertLess(400*h*r, Q(1, 10))
        self.assertLess(800*h*h*Q(1, 2)**(12*h), Q(1, 100))
        self.assertLess(16*h*Q(1, 16)**h, r)
        self.assertLess(16*h*256**h*a**(50*h-1), r)
        self.assertLess(48*h*a**(30*h), r)
        for degree, base in [(1, Q(1, 4)), (2, Q(1, 4096)),
                             (1, 1024*a**50), (1, 4*a**30)]:
            self.assertLess(Q(h+1, h)**degree * base, 1)
        self.assertLessEqual(100, 336*h)
        self.assertLessEqual(12*336, 4100)
        # Long-cycle term in the scalar bound, worst at H=4.
        self.assertLessEqual(256*Q(1, 4)**4, 1)

    def test_error_budget(self):
        # Substitute worst-case delta and r/delta into monotone expressions.
        d = Q(5, 100)
        self.assertLessEqual((2+Q(5, 100))/(1-2*d), 3)
        self.assertLessEqual(3+Q(2, 100)*(1+3*d), 4)
        self.assertLessEqual(1+4*d+Q(1, 100)+4, 6)

    def test_use_at_bounded_intensity(self):
        expected_ppm = {8: 500489, 10: 39101, 12: 2933, 14: 214,
                        16: 16, 18: 2, 20: 1}
        for h, n, budget in examples():
            self.assertGreaterEqual(n, 100*h)
            self.assertEqual(n % 2, 0)
            self.assertEqual(ceil_ppm(budget), expected_ppm.pop(h))
        self.assertFalse(expected_ppm)


def ceil_ppm(upper):
    return -((-upper*10**6)//1)


def corrections(p):
    """Use a spectral gap at ONE finite width. See spatial.md section 6."""
    n = MIN_WIDTH
    b = rates(p)[13][1]
    if n != 1000 or not 0 < n*b < 1 or 112*Q(3, 4)**(n//2-1) >= PAD:
        raise ArithmeticError("invalid linearization or locality bound")
    error = Q(1, 10**42)
    if 17*PAD + n*b*b/(1-n*b) > error:
        raise ArithmeticError("insufficient spectral allowance")
    lo = (16*p[28][0] - p[26][1] - error) / 211
    hi = p[28][1] / 14
    if not 0 < lo <= hi:
        raise ArithmeticError("invalid bracket for twice the bulk pressure")
    return {h: (lower-(h//2)*hi, upper-(h//2)*lo)
            for h, (lower, upper) in p.items() if h % 2 == 0}


def examples():
    """N chosen so that N Delta_H is near one. Bound TV to fixed mean 2."""
    bounds = corrections(data())
    for h in range(8, 21, 2):
        lo, hi = bounds[h]
        if not 0 < lo <= hi:
            raise ArithmeticError("no positive correction bracket")
        n = 2*round(1/(lo+hi))
        theorem = 4100*h*Q(1, 4)**h*n*hi
        mismatch = 2*max(abs(1-n*lo), abs(1-n*hi))
        yield h, n, theorem+mismatch


if __name__ == "__main__":
    print("H  N  candidate spatial TV bound at mean 2 (parts per million)")
    for h, n, upper in examples():
        print(h, n, ceil_ppm(upper))
    unittest.main()
