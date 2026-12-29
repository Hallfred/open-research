"""Independent arithmetic and small-grid checks for the thermal certificate."""
from fractions import Fraction as Q
from math import factorial
from unittest.mock import patch
import unittest

from . import certificate as c


class Certificate(unittest.TestCase):
    def test_error_budget(self):
        # The contour and tail estimates use e^120 > 10^52 and pi > 3.
        floor = sum(Q(120**j, factorial(j)) for j in range(181))
        self.assertGreater(floor, 10**52)
        local = 32/(floor-1) + 2/(Q(2, 5)*222*floor)
        self.assertLess(local, Q(1, 10**50))
        self.assertLess(13**2*3*5**2*local, c.ERROR)
        # Gaussian bounds use pi < 22/7.
        self.assertLess(4*20*Q(22, 7), 16**2)
        self.assertLess(5*Q(22, 7), 4**2)
        self.assertLess(8*Q(22, 7), 6**2)
        self.assertLess(18*c.RADIUS, Q(1, 8))

    def test_exponential(self):
        # A separate positive Taylor sum and reciprocal bound.
        for t in map(Q, (0, "1/37", "1/2", 1, "17/3", 40, 120, 199, 200, 300)):
            total = term = Q(1)
            for j in range(1, 800):
                term *= t/j
                total += term
            a, b = c.exp_negative(t)
            self.assertLessEqual(Q(a, c.S), 1/(total+term*t/(800-t)))
            self.assertLessEqual(1/total, Q(b, c.S))

    def test_dense_grid(self):
        # Exercise signed displacements, a nonuniform trial and endpoint weights.
        m = 3
        w = [c.S//(1+k) for k in range(2*m+1)]
        a = [19, 4, 0, 8]
        nodes = range(-m, m+1)
        matrix = [[Q(w[abs(i)]*w[abs(i-j)]**2*w[abs(j)], c.D*c.S**4)
                   for j in nodes] for i in nodes]

        def scalar(x, y):
            return sum(a*b for a, b in zip(x, y, strict=True))

        def apply(v):
            return [scalar(row, v) for row in matrix]

        u = apply([Q(a[abs(i)], max(a)) for i in nodes])
        v = apply(u)
        dense = (scalar(u, u)/c.D, scalar(u, v)/c.D, scalar(v, v)/c.D,
                 sum(scalar(row, row) for row in matrix))
        with patch.object(c, "M", m):
            self.assertEqual(c.moments(w, a), dense)

    def test_uniform_gap(self):
        # H(a) >= H(beta), lambda(b) <= lambda(beta) on each [a,b].
        points = [Q(1, 2), Q(2, 3), Q(5, 6), Q(1)]
        for a, b in zip(points, points[1:]):
            w = [c.exp_negative(a*Q(i*i*(2*c.D**2+i*i), 8*c.D**4))[1]
                 for i in range(2*c.M+1)]
            hs2 = c.moments(w, [1]*(c.M+1))[3] + c.ERROR
            low = c.perron(b)[0]
            self.assertGreater(low, 1)
            self.assertLess(hs2, low**2 + (low-Q(1, 2))**2)

    def test_result_cells(self):
        # Lower grid cells in units of 10^-15, in the printed order.
        targets = {
            1: (891878070777374, 850483263024769, 1590892986267142, 740409723242373),
            Q(3, 2): (1312871543696619, 1878369722182730, 3447263380496688, 1568893658313958),
            2: (1727623352234865, 3299244888049091, 5969364894374468, 2670120006325376),
        }
        for temperature, cells in targets.items():
            result = c.observables(temperature)
            for (lo, hi), k in zip(result, cells, strict=True):
                self.assertTrue(k <= lo*10**15 <= hi*10**15 <= k+1)
            self.assertGreater(result[-1][0], Q(3, 8)*temperature**2)

    def test_rejects_invalid_regimes(self):
        with self.assertRaises(ValueError):
            c.observables(3)
        with self.assertRaises(ValueError):
            c.perron(Q(1, 3))
        with self.assertRaises(ValueError):
            c.exp_negative(-1)
        with patch.object(c, "D", 4):
            with self.assertRaises(ValueError):
                c.perron(1)


if __name__ == "__main__":
    unittest.main()
