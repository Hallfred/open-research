"""Small-graph checks of the bridge and covariance arguments."""
from functools import cache
from fractions import Fraction
import unittest

from winding import B
from verification.correlation import solve


def box(width, height):
    neighbors = [[] for _ in range(width*height)]
    for v, row in enumerate(neighbors):
        y, x = divmod(v, width)
        if x:
            row.append(v-1)
        if x+1 < width:
            row.append(v+1)
        z = y+1-2*((x+y) % 2)
        if 0 <= z < height:
            row.append(z*width+x)

    @cache
    def count(mask):
        if not mask:
            return 1
        u = mask.bit_length()-1
        rest = mask ^ (1 << u)
        return count(rest) + sum(count(rest ^ (1 << v)) for v in neighbors[u]
                                 if rest & (1 << v))

    def paths(mask, a, b):
        rest = mask ^ (1 << a)
        if a == b:
            return count(rest)**2
        return sum(paths(rest, v, b) for v in neighbors[a] if rest & (1 << v))

    full = (1 << (width*height))-1

    def covariance(a, b):
        first, second = full ^ (1 << a), full ^ (1 << b)
        return count(first & second)*count(full) - count(first)*count(second)

    return covariance, lambda a, b: paths(full, a, b)


class Bridges(unittest.TestCase):
    def test_path_identity(self):
        covariance, paths = box(4, 4)
        for i in range(16):
            for j in range(i):
                sign = 1 if sum(divmod(i, 4)+divmod(j, 4)) % 2 else -1
                self.assertEqual(covariance(i, j), sign*paths(i, j))

    def test_reflection(self):
        # A symmetric free box. The finite matrix need not be Hankel.
        covariance, _ = box(4, 8)

        def entry(i, j):
            return sum(covariance(i*4+x, (7-j)*4+y)
                       for x in (0, 2) for y in (0, 2))

        for i in range(4):
            for j in range(i):
                self.assertEqual(entry(i, j), entry(j, i))
                self.assertGreaterEqual(entry(i, i)*entry(j, j), entry(i, j)**2)

    def test_intervals(self):
        previous = solve(6)
        for depth in (10, 14, 18):
            current = solve(depth)
            for j in (0, 2, 4, 6):
                self.assertTrue(previous[j] <= current[j] <= current[j+1] <= previous[j+1])
            previous = current
        with self.assertRaises(ValueError):
            solve(9)

    def test_tail(self):
        self.assertLess((2*B)**5, Fraction(103, 1000))
