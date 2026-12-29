"""Numerical smoke checks of the identities in harmonic.md.
Only NumPy is needed. This is not an interval proof."""
from fractions import Fraction as Q
import unittest

import numpy as np

from .test_stationary import harmonic


def trnorm(x):
    return np.linalg.svd(x, compute_uv=False).sum()


def variation(v):
    return abs(np.diff(v)).sum()


def block(q, p):
    z = np.zeros_like(q)
    return np.block([[q,z],[z,p]])


def check(n, eta, rng):
    T = rng.uniform(1,2,n)
    beta = 1/T
    phi = rng.uniform(-1,1,n)
    U = max(abs(phi))
    D = np.diag(T)
    g = np.zeros(n)
    g[[0,-1]] = rng.uniform(.5,2,2)
    gamma = np.diag(g)

    def stiffness(v, endpoint):
        # Sum individual pins and spring forms.
        m = np.diag(v)
        for i in range(n-1):
            m[i:i+2,i:i+2] += ((v[i]+v[i+1])/2)*np.array([[1,-1],[-1,1]])
        m[0,0] += endpoint*v[0]
        m[-1,-1] += endpoint*v[-1]
        return m

    def M(v):
        return (1+np.sqrt(5))*variation(v)+(1-eta)*(abs(v[0])+abs(v[-1]))

    K = stiffness(np.ones(n), 1.)
    ev, B = np.linalg.eigh(K)
    omega = (B * np.sqrt(ev)) @ B.T
    inv = np.linalg.inv(omega)
    for v in (T,beta,phi):
        V = np.diag(v)
        E = inv @ stiffness(v, eta) @ inv
        assert trnorm(E-V) <= M(v)+1e-10
        assert trnorm(omega@V-V@omega) <= variation(v)+1e-10
    W = block(np.diag(phi),np.diag(phi))
    W0 = block(inv @ stiffness(phi, eta) @ inv, np.diag(phi))
    z = np.zeros_like(K)
    A = np.block([[z, omega],[-omega,-gamma]])
    F = -0.5*np.block([[z,D @ inv],[inv @ D,z]])
    exact = np.block([[-D,D @ inv @ gamma/2],[gamma @ inv @ D/2,
                     (omega @ D @ inv+inv @ D @ omega)/2]])
    diff = A @ F + F @ A.T
    err = abs(exact-diff).max()
    C = block(-omega @ np.linalg.inv(stiffness(beta, eta)) @ omega, D)
    R = C-diff
    assert trnorm(R) <= 8*M(beta)+8+variation(T)+1e-10
    assert trnorm(A.T@W+W@A) <= 2*variation(phi)+8*U+1e-10
    vals, vecs = np.linalg.eig(A)
    for t in (0., 0.1, 1, n, n*n, n**3):
        S = ((vecs * np.exp(t*vals)) @ np.linalg.inv(vecs)).real
        assert np.linalg.norm(S,ord=2) < 1+1e-8
        C_t = S @ C @ S.T
        lhs = np.trace(W @ C_t)
        rhs = np.trace((A.T @ W+W @ A) @ S @ F @ S.T)+np.trace(W @ S @ R @ S.T)
        err = max(err, abs(lhs-rhs))
        assert abs(np.trace(W0 @ C_t)) <= 4*M(phi)+2*variation(phi)+(16+8*M(beta)+variation(T))*U+1e-8
    return err


def recurrence(n, gamma):
    alpha = 3 + 1/gamma**2
    terms = [Q(0), Q(1)]
    for _ in range(2, n+1):
        terms.append(alpha*terms[-1]-terms[-2])
    return [terms[n-i]/terms[n]/(2*gamma) for i in range(n+1)]


class Harmonic(unittest.TestCase):
    def test_preparation_identities(self):
        rng = np.random.default_rng(20261229)
        for n in (2, 3, 4, 8, 16, 32, 64):
            for eta in (.5, 1.):
                self.assertLess(check(n, eta, rng), 1e-8)

    def test_stationary_covariances(self):
        # Unit thermal difference. Check every entry of the q-p and p-p
        # blocks against an independent exact Lyapunov solve.
        for n in range(2, 7):
            for g in (Q(1, 2), Q(1), Q(2)):
                c = harmonic(n, Q(2), Q(1), g, g)
                f = recurrence(n, g)
                entry = [None, None, Q(1, 2)-f[1]/g]
                entry.extend(-f[j]/g for j in range(2, n))
                entry.append(Q(0))
                entry.extend([-entry[i] for i in range(n, 1, -1)])
                self.assertEqual(f[n], 0)
                for i in range(n):
                    for j in range(n):
                        expected = f[j-i] if j > i else (-f[i-j] if j < i else Q(0))
                        self.assertEqual(c[i][n+j], expected)
                        p = entry[i+j+2] + (Q(3, 2) if i == j else Q(0))
                        self.assertEqual(c[n+i][n+j], p)

    def test_exact_unit_current(self):
        currents = (Q(1, 8), Q(2, 15), Q(15, 112), Q(28, 209), Q(209, 1560))
        for n, j in enumerate(currents, 2):
            self.assertEqual(recurrence(n, Q(1))[1], j)


if __name__ == "__main__":
    unittest.main()
