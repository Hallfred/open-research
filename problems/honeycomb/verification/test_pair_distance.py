"""Exact checks on auxiliary laws used in pair-distance.md, not physical data."""
from fractions import Fraction as Q
from itertools import product
from math import prod
import unittest


def weights(n, rho, ratios):
    """List (binary configuration, P', Q, C_d) for the auxiliary law."""
    r = len(ratios)
    if n <= 2*r or not 0 < rho < 1 or any(not 0 <= rho*g <= 1 for g in ratios):
        raise ValueError("invalid radius or probabilities")
    for x in product((0, 1), repeat=n):
        law = Q(1)
        for i, bit in enumerate(x):
            distances = []
            for j in range(i):
                d = min(i-j, n-i+j)
                if x[j] and d <= r:
                    distances.append(d)
            p = rho*ratios[distances[0]-1] if len(distances) == 1 else rho
            law *= p if bit else 1-p
        base = rho**sum(x)*(1-rho)**(n-sum(x))
        pairs = [sum(x[i]*x[(i+d) % n] for i in range(n)) for d in range(1, r+1)]
        yield x, law, base, pairs


class PairDistance(unittest.TestCase):
    def test_auxiliary_likelihood(self):
        # This tests the exact factorisation before taking a probability limit.
        n, rho, g = 9, Q(1, 17), (Q(0), Q(7, 4), Q(3, 5))
        r = len(g)
        total_p = total_q = Q(0)
        checked = zeros = 0
        for x, law, base, pairs in weights(n, rho, g):
            total_p += law
            total_q += base
            # Independently form the list of earlier neighbors via the ring.
            earlier = [[] for _ in x]
            for j in range(n):
                if x[j]:
                    for d in range(1, r+1):
                        for k in ((j-d) % n, (j+d) % n):
                            if k > j:
                                earlier[k].append(d)
            if any(bit and len(js) >= 2 for bit, js in zip(x, earlier)):
                continue
            checked += 1
            zeros += (pairs[0] > 0)
            hit = prod(a**k for a, k in zip(g, pairs))
            miss = prod((1-rho*g[js[0]-1])/(1-rho)
                        for bit, js in zip(x, earlier) if not bit and len(js) == 1)
            self.assertEqual(law, base*hit*miss)
        self.assertEqual((total_p, total_q), (1, 1))
        self.assertTrue(checked > zeros > 0)

    def test_multiplicities(self):
        # Algebraic overlap test. Only binary configurations have mass under
        # the data law. The unnormalised comparator has Poisson weights z^k.
        n, rho, g = 7, Q(1, 10), (Q(0), Q(2))
        z = rho/(1-rho)  # conditional binary probability z/(1+z) = rho
        c = Q(9, 10)  # any prescribed comparator mass on binary strings
        actual = via_likelihood = Q(0)
        for x, law, base, _ in weights(n, rho, g):
            actual += min(law, c*z**sum(x)/(1+z)**n)
            via_likelihood += base*min(law/base, c)
        self.assertEqual(actual, via_likelihood)

    def test_hard_core(self):
        # Poisson(z) counts conditioned on all sites being 0/1 and no
        # adjacent 1s. For z=c/sqrt(n) the limiting TV is 1-exp(-3c²/2).
        # Let λ± solve λ²=λ+z. Then the weight equals λ+^n+λ-^n.
        # For every z, conditioning gives TV = 1 - exp(-n z)*weight.
        for n in (4, 9, 12):
            z = Q(1, 5)
            a, b = Q(2), Q(1)
            for _ in range(1, n):
                a, b = b, b + z*a
            exact = sum(z**sum(x) for x in product((0, 1), repeat=n)
                        if not any(bit and x[i-1] for i, bit in enumerate(x)))
            self.assertEqual(exact, b)


if __name__ == "__main__":
    unittest.main()
