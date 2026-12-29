"""Pairs of prescribed zigzags. Integer arithmetic at fixed width."""
from fractions import Fraction as Q
from functools import lru_cache
import unittest


def strips(h, width):
    """Free horizontal ends, vertical period h. Entry k is Z_open(k)."""
    if h < 4 or h % 2 or width < 0:
        raise ValueError("even height >= 4 and nonnegative width required")
    vector = [1] + [0]*((1 << h)-1)
    counts = [1]
    for col in range(width):
        for y in range(col % 2, h, 2):
            a, b = 1 << y, 1 << ((y+1) % h)
            for i in range(1 << h):
                if i & (a | b):
                    continue
                # The four states encode which endpoints are occupied
                # by edges crossing the cut, before and after this column.
                j, k, l = i | a, i | b, i | a | b
                w, x, y0, z = vector[i], vector[j], vector[k], vector[l]
                vector[i], vector[j] = 2*w + x + y0 + z, w + y0
                vector[k], vector[l] = w + x, w
        counts.append(vector[0])
    return counts


def pair(weights, d):
    """Exact number of ordered matching pairs containing the two zigzags."""
    n = len(weights)+3  # weights include widths 0 through n-4
    if not 2 <= d <= n-2:
        raise ValueError("overlapping or invalid zigzags")
    return 4*(weights[d-2]*weights[n-d-2])**2


def residual(h, n, d):
    """Count by deleting arbitrary vertices, directly on the residual torus."""
    vertices = frozenset((x, y) for x in range(n) if x not in (0, 1, d, d+1)
                         for y in range(h))

    @lru_cache(None)
    def count(s):
        if not s:
            return 1
        x, y = min(s)
        t = s - {(x, y)}
        z = (y + (1 if (x+y) % 2 == 0 else -1)) % h
        return count(t) + sum(count(t-{v}) for v in
                              [((x+1) % n, y), ((x-1) % n, y), (x, z)] if v in t)
    return 4*count(vertices)**2


def comparisons():
    """Ratio to diametrically separated starts on the 24-column torus."""
    for h in range(4, 13, 2):
        weights = strips(h, 20)
        far = pair(weights, 12)
        yield h, [Q(pair(weights, d), far) for d in (2, 3, 4, 5, 6)]


class Zigzags(unittest.TestCase):
    def test_contact(self):
        for h, ratios in comparisons():
            self.assertGreaterEqual(ratios[0], Q(29, 25)**(2*h))
            self.assertLess(ratios[1], 1)
            self.assertGreater(ratios[2], 1)
            self.assertLess(ratios[3], 1)
            self.assertGreater(ratios[4], 1)

    def test_residual_counts(self):
        for h, n in ((4, 4), (4, 8), (6, 8)):
            weights = strips(h, n-4)
            for d in range(2, n-1):
                self.assertEqual(pair(weights, d), residual(h, n, d))
                self.assertEqual(pair(weights, d), pair(weights, n-d))
            with self.assertRaises(ValueError):
                pair(weights, 1)


if __name__ == "__main__":
    print("height  pair probability relative to d=12 at d=2,3,4,5,6")
    for h, values in comparisons():
        print(h, *(f"{float(v):.10f}" for v in values))
    unittest.main()
