"""Sanity checks for the information and first-mode arguments."""
from fractions import Fraction as Q
from math import erf, exp, pi, sqrt
import unittest

import numpy as np


class Information(unittest.TestCase):
    def test_explicit_margins(self):
        # The integrated lower slope uses exp(-x) >= 1-x and pi < 22/7.
        self.assertLess(Q(22, 7)**2, 10)
        self.assertEqual(1-Q(10, 75), Q(13, 15))
        self.assertLess(Q(2, 3)*Q(101, 99)**2, Q(5, 6)**2)
        self.assertEqual(Q(13, 15)/Q(5, 6), Q(26, 25))
        self.assertEqual(Q(3, 2)/100 / Q(3, 4), Q(1, 50))

    def test_score_by_direct_density(self):
        n = 21
        psi = np.sin(pi*np.arange(1, n+1)/(n+1))
        mu = 1.3+.01*psi
        z = np.linspace(-1.8, 1.2, n)
        p = np.sqrt(2*mu)*z

        def density(shift):
            y = mu+shift*psi
            return np.sum(-.5*np.log(4*pi*y)-p*p/(4*y))

        score = np.sum(psi*(z**2-1)/(2*mu))
        diff = (density(1e-5)-density(-1e-5))/(2e-5)
        self.assertAlmostEqual(diff, score, places=8)
        d = .03*psi/mu
        log_ratio = .5*np.sum(-np.log1p(d)+z*z*d/(1+d))
        self.assertAlmostEqual(density(.03)-density(0), log_ratio, places=12)

    def test_gaussian_distance(self):
        # Numerical integral of the positive part against a standard Gaussian.
        x, w = np.polynomial.legendre.leggauss(80)
        for shift in (.2, 1., 2., 3.):
            stop = shift/2
            z = (stop-10)/2+(stop+10)*x/2
            density = np.exp(-z*z/2)/sqrt(2*pi)
            pos = -np.expm1(shift*z-shift**2/2)
            area = ((stop+10)/2)*np.dot(w, pos*density)
            self.assertAlmostEqual(area, erf(shift/(2*sqrt(2))), places=12)

    def test_first_dirichlet_mode(self):
        # If F is linear, the limiting lower barrier is attained.
        for n in (12, 32, 128):
            h = 1/(n+1)
            wave = np.sin(pi*np.arange(n+2)*h)
            lam = 4*np.sin(pi*h/2)**2/h**2
            np.testing.assert_allclose(np.diff(wave, 2)/h**2,
                                       -lam*wave[1:-1], atol=3e-11)
            self.assertLess(lam, pi**2)
            self.assertGreater(exp(-lam/75), 13/15)
            self.assertAlmostEqual(h*np.dot(wave, wave), .5)


if __name__ == "__main__":
    unittest.main()
