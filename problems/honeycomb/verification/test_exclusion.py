"""Independent small-geometry and scalar arithmetic checks for exclusion.md."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import sys
import unittest

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from verification.test_spatial import corrections
from necklaces import data


def leftmost_loops(h, span):
    """Enumerate simple odd vertical loops in [0,span) x Z/h with min x = 0.

    The lowest numbered vertex in column zero is the unique root.
    Its right edge is compulsory, fixing the orientation. There is no
    horizontal wrap. Keep separate cycles even if their vertex sets agree.
    """
    def extend(x, y, seen, parity):
        step = 1 if (x+y) % 2 == 0 else -1
        z = (y+step) % h
        for a, b in ((x-1, y), (x+1, y), (x, z)):
            if not 0 <= a < span or (a == 0 and b < root):
                continue
            bit = parity ^ (abs(y-b) == h-1)
            if (a, b) == (0, root):
                if bit:
                    yield frozenset(seen)
            elif (a, b) not in seen:
                yield from extend(a, b, seen | {(a, b)}, bit)

    for root in range(h):
        yield from extend(1, root, {(0, root), (1, root)}, False)


def translate(loop, k, h):
    # Move both coordinates to preserve the vertical edge convention.
    return frozenset((x+k, (y+k) % h) for x, y in loop)


def independence(n, z):
    """Trace of [[1,z],[1,0]]^n by its Lucas recurrence."""
    a, b = 2, 1
    for _ in range(1, n):
        a, b = b, b + z*a
    return b


def separation():
    """Scalar upper bound and two upper bounds on 1 - spatial TV."""
    h, n = 16, 10**31
    lo, hi = corrections(data())[h]
    r = Q(1, 4)**h
    delta = 336*h*r
    scalar = 337*h*r
    b = (1-4*delta-r)*2*n*lo
    u = (1+4*delta+r)*2*n*hi
    if not (n >= 100*h and 0 < b <= u):
        raise ArithmeticError("invalid regime")
    m = Q(99, 100)*b
    chebyshev = ((1+scalar)*u + m) / (b/200)**2
    exponent = m*m/(n+2*m)
    # Bound exp(-x) by reciprocating a finite sum of its positive series.
    # Replace huge n in the tail exponent by 256. No enormous powers.
    if exponent <= 29 or n < 256:
        raise ArithmeticError("insufficient separation")
    paired = 1/sum(Q(29**i, factorial(i)) for i in range(60)) + Q(8*h*n, 2**256)
    return scalar, chebyshev, paired


class Exclusion(unittest.TestCase):
    def test_adjacent_minima(self):
        for h, span in [(4, 5), (6, 4)]:
            loops = list(leftmost_loops(h, span))
            self.assertEqual(len(loops), {4: 34, 6: 56}[h])
            for k in (0, 1, 2):
                shifted = [translate(c, k, h) for c in loops]
                exists = any(a.isdisjoint(b) for a in loops for b in shifted)
                self.assertEqual(exists, k == 2)

    def test_full_projection_exception(self):
        # Each helix moves up, then right. Both project to all four columns.
        def helix(x):
            return {(a, b) for y in range(4)
                    for a, b in [((x+y) % 4, y), ((x+y) % 4, (y+1) % 4)]}
        a, b = helix(0), helix(2)
        self.assertTrue(a.isdisjoint(b))
        for vertices in (a, b):
            self.assertEqual(len(vertices), 8)
            self.assertEqual({x for x, _ in vertices}, set(range(4)))

    def test_no_conflicts_partition_sum(self):
        for n in (4, 6, 8, 10):
            for z in (Q(1, 17), Q(1), Q(7, 3)):
                exact = sum(z**mask.bit_count() for mask in range(1 << n)
                            if not mask & ((mask << 1) | (mask >> (n-1))))
                self.assertEqual(exact, independence(n, z))

    def test_finite_separation(self):
        scalar, chebyshev, paired = separation()
        self.assertLess(scalar, Q(126, 10**8))
        self.assertLess(chebyshev, Q(459, 10**14))
        self.assertLess(paired, Q(255, 10**15))


if __name__ == "__main__":
    for label, value in zip(("count TV", "low mean error", "pairing error"), separation()):
        print(label, float(value))
    unittest.main()
