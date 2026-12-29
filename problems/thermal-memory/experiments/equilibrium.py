"""Exploratory Gauss-Legendre calculation of equilibrium energy and variance.

This is floating point quadrature. It does not certify digits or dynamics.
"""
from math import log, pi
import numpy as np


def potential(x):
    return x*x/2 + x**4/4


def grid(n, radius):
    if not isinstance(n, int) or n < 2 or radius <= 0:
        raise ValueError("positive radius and at least two nodes required")
    x, weights = np.polynomial.legendre.leggauss(n)
    return x*radius, weights*radius


def kernel(x, weights, a, b):
    pins = potential(x)
    bonds = potential(x[:, None] - x[None, :])
    cost = (a*pins[:, None]+b*pins[None, :]+(a+b)*bonds)/2
    return np.sqrt(weights[:, None]*weights[None, :])*np.exp(-cost)


def wall(x, weights, beta):
    return np.sqrt(weights)*np.exp(-1.5*beta*potential(x))


def log_partition(x, weights, betas):
    """Inhomogeneous finite chain with both wall bonds included in full."""
    if len(betas) < 2 or not all(b > 0 for b in betas):
        raise ValueError("positive inverse temperatures required")
    state = wall(x, weights, betas[0])
    shift = sum(log(2*pi/b)/2 for b in betas)
    for a, b in zip(betas, betas[1:]):
        state = state @ kernel(x, weights, a, b)
        norm = np.linalg.norm(state)
        shift += log(norm)
        state /= norm
    return shift + log(state @ wall(x, weights, betas[-1]))


def bulk(temp, n=128, radius=5):
    """Pressure, e, Gibbs variance, kinetic variance, virial diagnostic."""
    if temp <= 0:
        raise ValueError("positive temperature required")
    x, weights = grid(n, radius)
    beta = 1/temp
    k = kernel(x, weights, beta, beta)
    vals, vecs = np.linalg.eigh(k)
    lam, u = vals[-1], vecs[:, -1]
    if lam <= 0 or vals[-2] >= lam:
        raise ArithmeticError("top eigenvalue not numerically separated")
    y = x[:, None] - x[None, :]
    pins = potential(x)
    interaction = (pins[:, None]+pins[None, :])/2 + potential(y)
    df = -(interaction*k) @ u
    first = u @ df
    projected = vecs[:, :-1].T @ df
    second = u @ ((interaction**2*k) @ u) + 2*np.sum(projected**2/(lam-vals[:-1]))
    pressure = log(2*pi*temp)/2 + log(lam)
    energy = temp/2-first/lam
    variance = temp**2/2+second/lam-(first/lam)**2
    # Pin distribution is u^2. The bond pair has weights u_i K_ij u_j/lambda.
    virial = (u**2) @ (x*x+x**4) + u @ (((y*y+y**4)*k) @ u)/lam
    return pressure, energy, variance, 2*energy**2, virial-temp


if __name__ == "__main__":
    print("nodes  T     energy       var(G)       var(K)       gap          virial residual")
    for nodes in (64, 96, 128, 160):
        for temp in (1.0, 1.5, 2.0):
            _, e, v, k, residual = bulk(temp, nodes)
            print(f"{nodes:5d} {temp:.1f} {e:12.8f} {v:12.8f} {k:12.8f} "
                  f"{k-v:12.8f} {residual: .2e}")
