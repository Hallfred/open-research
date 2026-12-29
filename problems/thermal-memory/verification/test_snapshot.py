"""Algebraic and numerical checks for the one-snapshot decision argument."""
from fractions import Fraction as Q
from math import comb
import unittest

import numpy as np

from experiments.snapshot import classify, contrast, score, site_energy
from .test_local import force, site_energies


class Snapshot(unittest.TestCase):
    def test_full_walls_and_batch(self):
        q = [Q(2), Q(3, 2), Q(-1)]
        p = [Q(1), Q(-2), Q(1)]
        expected = np.array(site_energies(q, p), dtype=float)
        np.testing.assert_array_equal(site_energy([q, q], [p, p]), [expected, expected])
        with self.assertRaises(ValueError):
            site_energy([0], [1])

    def test_middle_and_threshold(self):
        # Site 5 is outside retained groups for odd N=19, as is site 14.
        e = np.zeros((2, 19))
        e[:, [4, 13]] = 1e5
        e[0, 5:13] = 1
        e[1, 5:13] = [2, 2, 0, 0]*2
        np.testing.assert_allclose(score(e, 2), [5/3, 5/3-4])
        self.assertEqual(classify(e, 2).tolist(), ["G", "K"])
        self.assertEqual(classify(e[1], 2), "K")
        for invalid in ([1]*3, [1]*9 + [-1], [float("nan")]*19):
            with self.assertRaises(ValueError):
                score(invalid, 2)

    def test_polynomial_cancellation(self):
        for r in range(1, 11):
            c = [(-1)**j*comb(r, j) for j in range(r+1)]
            self.assertEqual(sum(x*x for x in c), comb(2*r, r))
            for power in range(r):
                self.assertEqual(sum(x*(7+3*j)**power for j, x in enumerate(c)), 0)
            x = np.linspace(0, 1, 513)
            _, d = contrast(1+x**(r-1), 7, r)
            np.testing.assert_allclose(d, 0, atol=1e-12)

    def test_frozen_interval_drift(self):
        # Include sites touching either physical wall and both frozen boundaries.
        q = [Q(j-4, j) for j in range(1, 7)]
        p = [Q(2-j, 5) for j in range(1, 7)]
        beta = [Q(7+j, 14) for j in range(1, 7)]
        n = len(q)
        for left, right in [(0, 2), (1, 4), (2, 5), (0, 5)]:
            dq, dp = [Q(0)]*n, [Q(0)]*n
            drift = Q(0)
            for j in range(left, right+1):
                dq[j] = p[j]
                dp[j] = -force(q[j])
                for k in (j-1, j+1):
                    if 0 <= k < n:
                        f = force(q[j]-q[k])
                        drift += p[j]*(beta[k]-beta[j])*f/2
                        dp[j] -= f
                    else:
                        dp[j] -= force(q[j])

            def density(h):
                y = [a+h*b for a, b in zip(q, dq)]
                z = [a+h*b for a, b in zip(p, dp)]
                return sum(a*b for a, b in zip(beta, site_energies(y, z)))

            direct = (density(-2)-8*density(-1)+8*density(1)-density(2))/12
            self.assertEqual(drift, direct)

    def test_exponents(self):
        for r, target in [(1, Q(1, 2)), (4, Q(2, 3)), (10, Q(5, 7))]:
            b = Q(2*r, 2*r+1)
            a = min(3*b/4, (10+3*b)/18)
            self.assertEqual(a, target)
            self.assertLessEqual(4*a/3, b)
            self.assertLessEqual(6*a-Q(10, 3), b)


if __name__ == "__main__":
    unittest.main()
