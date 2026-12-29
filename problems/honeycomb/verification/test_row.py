"""Finite checks for the row tail, slab gluing and point-mass proofs.

Run from problems/honeycomb with python3 -m unittest verification.test_row.
The asymptotic constants are not fitted to the examples.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb
import unittest

from verification.test_path_cap import slab


def chebyshev(n):
    polys = [[1], [0, 1]]
    while len(polys) <= n:
        q = [0] + [2*x for x in polys[-1]]
        for j, x in enumerate(polys[-2]):
            q[j] -= x
        polys.append(q)
    return polys


def directions(signs):
    """One vertical join per row, returning to the same column for sum zero."""
    x = 0
    path = []
    for y, dx in enumerate(signs, start=1):
        path.append((x, y))
        x += dx
        path.append((x, y))
    return path


class RowEstimates(unittest.TestCase):
    def test_cut_and_tail_margins(self):
        b, q, tau = Q(3172, 10000), Q(3, 4), Q(1108, 10000)
        self.assertLess(2*b*b/(1-b), Q(295, 1000))
        self.assertLess(Q(295, 1000)**11, tau**6)
        self.assertLess(q**10, tau)
        self.assertLess(300*q**64, 1)
        self.assertLess(Q(70, 1024), Q(1, 6)-Q(1, 12))
        # d_s <= (8K/q) z^s and sum_{s>=1}(s+1)z^s = z(2-z)/(1-z)^2.
        z = q**64
        self.assertLess(z, Q(1, 10**7))
        self.assertLess(16*1024*z*(2-z)/(q*(1-z)**2), Q(1, 8))

    def test_random_walk_polynomials(self):
        polys = chebyshev(80)
        for m, poly in enumerate(polys):
            self.assertLessEqual(sum(map(abs, poly)), 3**m)
            coeff = [0]*(m+1)
            for k in range(m+1):
                for j, value in enumerate(polys[abs(2*k-m)]):
                    coeff[j] += comb(m, k)*value
            self.assertEqual(coeff, [0]*m + [2**m])
        for length in range(1, 40):
            for i in range(2*length, 4*length+1):
                origins = sum(2*length <= i+j < 5*length for j in range(length))
                self.assertEqual(origins, length)

    def test_reflected_join(self):
        for n in (1, 3, 5):
            paths = [directions(bits) for bits in product((-1, 1), repeat=n)]
            for left, right in product(paths, repeat=2):
                if left[-1][0] != right[-1][0]:
                    continue
                for extra in (0, 2):
                    h = 2*n+extra
                    cycle = left + [(x, 2*n+1-y) for x, y in reversed(right)]
                    if extra:
                        cycle += [(x, y+2*n) for x, y in directions((1, -1))]
                    self.assertEqual(len(set(cycle)), len(cycle))
                    for (x, y), (u, v) in zip(cycle, cycle[1:]+cycle[:1]):
                        if y == v:
                            self.assertEqual(abs(u-x), 1)
                        else:
                            self.assertEqual((u, (v-y) % h, (x+y) % 2), (x, 1, 0))

    def test_positive_interval_expansion(self):
        # Real deletion weights on a free 10-by-4 slab.  Take one class of
        # sixteen single-run paths. Replace the analytic interval bounds by
        # the exact minimum factor so every expansion weight is rational.
        width, m = 10, 4
        graph = slab(width, m)
        values = {}
        for signs in product((-1, 1), repeat=m):
            indices = [width*(y-1)+x+4 for x, y in directions(signs)]
            values[signs] = Q(graph.delete(*indices), graph.z)**2
        base = values[(-1,)*m]
        intervals = [(i, j) for i in range(m) for j in range(i+1, m)]

        def weight(bits, i, j):
            return values[tuple(x if i <= k <= j else -1 for k, x in enumerate(bits))]

        def interaction(bits, i, j):
            return (weight(bits, i, j)*weight(bits, i+1, j-1)
                    / (weight(bits, i+1, j)*weight(bits, i, j-1)))

        low = {ij: min(interaction(bits, *ij) for bits in values) for ij in intervals}
        for bits in values:
            total = base
            for i in range(m):
                total *= weight(bits, i, i)/base
            for ij in intervals:
                total *= interaction(bits, *ij)
            self.assertEqual(total, values[bits])
        for active in product((False, True), repeat=len(intervals)):
            covered = set()
            for (i, j), flag in zip(intervals, active):
                if flag:
                    covered.update(range(i, j+1))
            fixed = {}
            for bits in values:
                term = Q(1)
                for ij, flag in zip(intervals, active):
                    term *= interaction(bits, *ij)-low[ij] if flag else low[ij]
                self.assertGreaterEqual(term, 0)
                key = tuple(bits[i] for i in sorted(covered))
                self.assertEqual(fixed.setdefault(key, term), term)


if __name__ == "__main__":
    unittest.main()
