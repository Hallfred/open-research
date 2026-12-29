"""Finite checks of static.md. Run from the thermal-memory directory."""
from itertools import product
from math import exp, log, pi
import unittest
import numpy as np
from experiments.equilibrium import bulk, grid, log_partition, potential


def direct(x, w, betas):
    """Enumerate the finite quadrature from site energies, without any kernel."""
    total = 0
    for indices in product(range(len(x)), repeat=len(betas)):
        q = x[list(indices)]
        bonds = potential(np.diff(q))
        cost = potential(q)
        cost[1:] += bonds/2
        cost[:-1] += bonds/2
        cost[0] += potential(q[0])
        cost[-1] += potential(q[-1])
        total += np.prod(w[list(indices)])*exp(-np.dot(cost, betas))
    return log(total)+sum(log(2*pi/b)/2 for b in betas)


class Static(unittest.TestCase):
    def test_full_wall_bonds_and_unequal_temperatures(self):
        x, weights = grid(7, 2.5)
        for b in ((.5, 1.), (1., .51, .85), (.88, .66, .55, .99)):
            self.assertAlmostEqual(log_partition(x, weights, b),
                                   direct(x, weights, b), places=12)

    def test_bulk_and_susceptibility(self):
        for t in (1., 1.5, 2.):
            coarse = bulk(t, 96)
            fine = bulk(t, 128)
            np.testing.assert_allclose(coarse, fine, atol=1e-8, rtol=1e-8)
            f, e, g, k, residual = fine
            self.assertLess(abs(residual), 1e-10)
            self.assertTrue(.75*t <= e <= t)
            self.assertGreater(k-g, 3*t*t/8)
            self.assertGreaterEqual(g, .75*t*t)
            # Check the two eigenvalue derivative formulae by independent
            # centred finite differences in inverse temperature.
            step = 1e-4
            left, right = (bulk(1/(1/t+sign*step), 96)[0] for sign in (-1, 1))
            self.assertAlmostEqual((left-right)/(2*step), e, places=6)
            self.assertLess(abs((left+right-2*coarse[0])/step**2-g), 5e-6)

    def test_block_tilt_limit(self):
        # Real finite-site kernel product. Subtract exact bulk linear term.
        # Test two adjacent, oppositely tilted blocks.
        x, w = grid(40, 3.5)
        b = .8
        theta = .4
        v = bulk(1/b, 40, 3.5)[2]
        errors = []
        for n in (64, 256):
            h = theta/n**.5
            base = log_partition(x, w, [b]*n)
            shifted = log_partition(x, w, [b-h]*(n//2)+[b+h]*(n//2))
            errors.append(abs(shifted-base-theta**2*v/2))
        self.assertLess(errors[1], .4*errors[0])
        self.assertLess(errors[1], 1e-3)


if __name__ == "__main__":
    unittest.main()
