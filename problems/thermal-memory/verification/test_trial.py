"""Small comparisons independent of the finite-size simulation output."""
from itertools import product
from math import exp, expm1, sqrt
import unittest

import numpy as np

from experiments.snapshot import site_energy
from experiments.holdout import rules
from experiments.trial import coupled_noise, evolve, force, messages


class Simulation(unittest.TestCase):
    def test_all_quadrature_paths(self):
        n, temp, nodes = 4, 1.5, 5
        x, matrix, end, right = messages(n, temp, nodes)
        _, weights = np.polynomial.legendre.leggauss(nodes)
        probabilities, direct = [], []
        for inds in product(range(nodes), repeat=n):
            row = end
            prob = 1
            for i, j in enumerate(inds):
                w = row*right[i]
                prob *= w[j]/w.sum()
                row = matrix[j]
            q = x[list(inds)]
            logp = -site_energy(q, np.zeros(n)).sum()/temp
            direct.append(np.exp(logp)*np.prod(5*weights[list(inds)]))
            probabilities.append(prob)
        np.testing.assert_allclose(probabilities, direct/np.sum(direct),
                                   atol=1e-15, rtol=5e-12)

    def test_holdout_rules(self):
        e = np.arange(1., 65.)
        blocks = e[16:48].reshape(8, 4).mean(axis=1)
        a, b = blocks[::2], blocks[1::2]
        d2 = 2*(a-b)**2
        expected = [np.mean((5/3)*((a+b)/2)**2-d2),
                    np.mean(5*a*b/3-d2),
                    1.5*blocks.mean()**2-4*np.var(blocks, ddof=1)]
        np.testing.assert_allclose(rules(e, 4), expected)

    def test_force(self):
        q = np.array([-.5, .25, .4, .7])
        h = 1e-5

        def potential(y):
            return site_energy(y, np.zeros_like(y)).sum()

        from_energy = [(potential(q-u*h)-potential(q+u*h))/(2*h)
                       for u in np.eye(len(q))]
        np.testing.assert_allclose(force(q), from_energy, atol=1e-9)

    def test_exact_bath_coupling(self):
        dt = 1/64
        seq = np.random.SeedSequence(54523)
        a, b = coupled_noise(seq, 7, dt, 1), coupled_noise(seq, 7, dt, 2)
        for _ in range(5):
            fine = sqrt(-expm1(-2*dt))*(exp(-dt)*next(a)+next(a))
            coarse = sqrt(-expm1(-4*dt))*next(b)
            np.testing.assert_allclose(fine, coarse, atol=1e-14)

    def test_endpoint_kick_and_heat(self):
        # Start at rest. After one step, only the OU kick, a half drift and
        # half a force update can have changed the state.
        for n in (2, 6):
            zero = np.zeros((1, n))
            z = np.array([[.2, -.4]])
            dt = 1/32
            end = z*np.sqrt(np.array([1, 2])*(-expm1(-2*dt)))
            p = zero.copy()
            p[:, (0, -1)] = end
            q = p*dt/2
            p += force(q)*dt/2
            _, e, heat = list(evolve(zero, zero, [1, 2], dt, iter([z]), [0, 1]))[-1]
            np.testing.assert_allclose(e, site_energy(q, p))
            np.testing.assert_allclose(heat, (end**2/2).sum(axis=1))


if __name__ == "__main__":
    unittest.main()
