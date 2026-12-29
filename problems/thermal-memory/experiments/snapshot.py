"""Classify one observed quartic energy profile, or a batch on the last axis.

The theorem is asymptotic. The caller selects an integer block length.
"""
from math import comb, sqrt
from operator import index

import numpy as np


def site_energy(q, p):
    """Include both wall bonds in full, sharing only the interior bonds."""
    q, p = np.asarray(q, dtype=float), np.asarray(p, dtype=float)
    if q.shape != p.shape or not q.ndim or q.shape[-1] < 2:
        raise ValueError("expected equal shapes with at least two sites")

    def potential(x):
        return x*x/2 + x**4/4

    pins = potential(q)
    e = p*p/2 + pins
    half = potential(np.diff(q, axis=-1))/2
    e[..., :-1] += half
    e[..., 1:] += half
    e[..., 0] += pins[..., 0]
    e[..., -1] += pins[..., -1]
    return e


def contrast(energies, length, order=1, *, tapered=False):
    """Return group means and normalized finite differences in the middle half."""
    e = np.asarray(energies, dtype=float)
    if not e.ndim or not np.isfinite(e).all() or np.any(e < 0):
        raise ValueError("require finite nonnegative site energies")
    m, r = index(length), index(order)
    if m < 1 or r < 1:
        raise ValueError("length and order must be positive integers")
    n = e.shape[-1]
    start, end = (n+3)//4, (3*n)//4
    groups = (end-start)//((r+1)*m)
    if groups < 1:
        raise ValueError("no complete group in the middle half")
    sample = e[..., start:start + groups*(r+1)*m]
    blocks = sample.reshape((*e.shape[:-1], groups, r+1, m))
    sums = blocks.sum(axis=-1)
    mean = sums.mean(axis=-1)/m
    if tapered:
        k = np.arange(1, m+1)
        taper = np.minimum(1., np.minimum(k, m+1-k)/(1+m//100))
        sums = blocks @ taper
    # Divide by the central binomial scale before forming a float.
    peak = comb(r, r//2)
    coeff = np.array([(-1)**h * (comb(r, h)/peak) for h in range(r+1)])
    coeff /= np.linalg.norm(coeff)
    average = sums.mean(axis=-1)
    delta = ((sums-average[..., None]) @ coeff) / sqrt(m)
    return mean, delta


def score(energies, length, order=1, *, tapered=False):
    """Positive predicts local Gibbs, nonpositive predicts kinetic."""
    mean, delta = contrast(energies, length, order, tapered=tapered)
    return (5*mean**2/3 - delta**2).mean(axis=-1)


def classify(energies, length, order=1, *, tapered=False):
    result = np.where(score(energies, length, order, tapered=tapered) > 0, "G", "K")
    return result.item() if result.ndim == 0 else result
