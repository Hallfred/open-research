"""Exact sanity checks on the quartic chain's conservation and constants."""
from fractions import Fraction as Q
from itertools import product
import unittest


def W(r):
    return r**2/2 + r**4/4


def force(r):
    return r + r**3


def site_energies(q, p):
    wall = [Q(0)]
    y = wall + q + wall
    e = [v*v/2 + W(x) for v, x in zip(p, q, strict=True)]
    for i in range(len(e)):
        e[i] += W(y[i+1]-y[i]) / (1 if i == 0 else 2)
        e[i] += W(y[i+2]-y[i+1]) / (1 if i+1 == len(e) else 2)
    return e


class Local(unittest.TestCase):
    def test_hamiltonian_continuity(self):
        # Along a straight-line tangent, site energy is quartic. A fourth
        # order central difference therefore recovers the derivative exactly.
        for n in (2, 3, 4, 9):
            q = [Q((-1)**i*(i+1), i+2) for i in range(n)]
            p = [Q(4*i-3, 7) for i in range(n)]
            r = [q[0]] + [b-a for a, b in zip(q, q[1:])] + [-q[-1]]
            dp = [force(r[i+1])-force(r[i])-force(q[i]) for i in range(n)]
            j = [Q(0)]+[-(p[i-1]+p[i])*force(r[i])/2 for i in range(1, n)]+[Q(0)]

            def at(h):
                return site_energies([a+h*b for a, b in zip(q, p)],
                                     [a+h*b for a, b in zip(p, dp)])

            self.assertEqual(sum(at(0)), sum(v*v/2 for v in p)
                             + sum(map(W, q))+sum(map(W, r)))
            de = [(a-8*b+8*c-d)/12 for a, b, c, d in
                  zip(at(-2), at(-1), at(1), at(2), strict=True)]
            self.assertEqual(de, [j[i]-j[i+1] for i in range(n)])
            f = [Q((i+1)**2, n*n) for i in range(n)]
            self.assertEqual(sum(a*b for a, b in zip(f, de)),
                             sum(j[i]*(f[i]-f[i-1]) for i in range(1, n)))

    def test_current_majorant(self):
        samples = [Q(v, 3) for v in (-12, -4, -1, 0, 2, 5, 15)]
        for r, p, q in product(samples, repeat=3):
            self.assertLessEqual(force(r)**2, 4*(1+r*r)*W(r))
            left, right = (p*p+W(r))/2, (q*q+W(r))/2
            cap = max(1, left, right)
            j = -(p+q)*force(r)/2
            self.assertLessEqual(j**4, 4**4*cap*(left+right)**4)

    def test_constants(self):
        self.assertLessEqual(Q(16, 128), Q(1, 8))
        self.assertEqual(16*4, 64)  # L=256w
        self.assertLessEqual(32+8+4, 44)
        self.assertLessEqual(44*3, 132)
        self.assertLess(132, 256)
        self.assertLessEqual(32+132+4+2, 170)
        self.assertEqual(8*4*396//64, 198)
        self.assertLessEqual(198+2*170+528, 1400)
        self.assertLessEqual(2*792, 1584)


if __name__ == "__main__":
    unittest.main()
