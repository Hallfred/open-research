"""Finite-size stress test for the flat-temperature snapshot rule.

Quadrature for the Gibbs initial positions, then a BAOAB approximation to
the endpoint Langevin equations. No quadrature or dynamics error certificate.
Run as python3 -m experiments.trial from the thermal-memory directory.
"""
from argparse import ArgumentParser
from math import exp, expm1, sqrt

import numpy as np

from .equilibrium import bulk, grid, kernel, wall
from .snapshot import score, site_energy


def messages(n, temp, nodes):
    """Right messages for a finite homogeneous quadrature chain with full walls."""
    if n < 2 or temp <= 0:
        raise ValueError("invalid chain")
    x, weights = grid(nodes, 5)
    matrix = kernel(x, weights, 1/temp, 1/temp)
    end = wall(x, weights, 1/temp)
    right = np.empty((n, nodes))
    right[-1] = end
    for i in range(n-2, -1, -1):
        y = matrix @ right[i+1]
        right[i] = y / y.max()
    return x, matrix, end, right


def gibbs_positions(rng, draws, n, temp, nodes):
    x, matrix, end, right = messages(n, temp, nodes)
    q = np.empty((draws, n))
    p = end[None, :]
    for i in range(n):
        cdf = np.cumsum(p*right[i], axis=-1)
        cuts = rng.random((draws, 1))*cdf[:, -1:]
        state = np.minimum((cdf <= cuts).sum(axis=-1), nodes-1)
        q[:, i] = x[state]
        p = matrix[state]
    return q


def force(q):
    """Negative potential gradient of all chains. Only the last axis is spatial."""
    f = -q*(1+q*q)
    f[..., 0] *= 2
    f[..., -1] *= 2
    r = np.diff(q, axis=-1)
    bond = r*(1+r*r)
    f[..., :-1] += bond
    f[..., 1:] -= bond
    return f


def evolve(q, p, bath, dt, noises, steps):
    """Return snapshots at sorted integer step numbers, with unit frictions."""
    if (not steps or steps[0] != 0 or any(b <= a for a, b in zip(steps, steps[1:]))
            or q.shape != p.shape or q.ndim != 2 or q.shape[1] < 2 or dt <= 0):
        raise ValueError("invalid states, step or output schedule")
    q, p = q.copy(), p.copy()
    decay = exp(-dt)
    sigma = np.sqrt(np.asarray(bath)*(-expm1(-2*dt)))
    heat = np.zeros(len(q))
    half_step = dt/2
    f = force(q)
    yield 0, site_energy(q, p), heat.copy()
    for first, stop in zip(steps, steps[1:]):
        for _ in range(first, stop):
            p += half_step*f
            q += half_step*p
            u = p[:, (0, -1)]
            v = decay*u + sigma*next(noises)
            heat += ((v*v-u*u)/2).sum(axis=-1)
            p[:, (0, -1)] = v
            q += half_step*p
            f = force(q)
            p += half_step*f
        yield stop, site_energy(q, p), heat.copy()


def coupled_noise(seed, draws, fine_dt, multiple):
    """Coarse OU increments from consecutive fine standard normal pairs."""
    rng = np.random.default_rng(seed)
    d = exp(-fine_dt)
    if multiple not in (1, 2):
        raise ValueError("use refinement 1 or 2")
    while True:
        z = rng.standard_normal((draws, 2))
        if multiple == 2:
            z = (d*z+rng.standard_normal((draws, 2)))/sqrt(1+d*d)
        yield z


def experiment(n, draws, temp, nodes, seed, steps_per_unit, final):
    if n < 16 or draws < 1 or not 1 <= temp <= 2 or steps_per_unit < 2:
        raise ValueError("invalid run parameters")
    sizes = [k for k in (4, 8, 16, 32, 64, 128) if 2*k <= 3*n//4-(n+3)//4]
    mean = bulk(temp)[1]
    print(f"N={n} draws={draws} T={temp} nodes={nodes} seed={seed} blocks={sizes}", flush=True)
    print("law dt s mean_energy max_abs_balance_per_site correct_counts_by_block", flush=True)
    seq = np.random.SeedSequence(seed).spawn(5)
    for law, shift in (("G", 0), ("K", 1)):
        q = (gibbs_positions(np.random.default_rng(seq[0]), draws, n, temp, nodes)
             if law == "G" else np.zeros((draws, n)))
        scale = sqrt(temp if law == "G" else 2*mean)
        p = np.random.default_rng(seq[1+shift]).normal(0, scale, q.shape)
        start = site_energy(q, p).sum(axis=1)
        for mul in (2, 1):
            dt = mul/(2*steps_per_unit)
            steps = [round(s/dt) for s in sorted({0, 1, 4, 16, 64, final}) if s <= final]
            noise = coupled_noise(seq[3+shift], draws, 1/(2*steps_per_unit), mul)
            for k, energy, heat in evolve(q, p, temp, dt, noise, steps):
                counts = [int(((score(energy, m) > 0) == (law == "G")).sum()) for m in sizes]
                error = np.max(np.abs(energy.sum(axis=1)-start-heat))/n
                print(law, dt, int(k*dt), f"{energy.mean():.6f}", f"{error:.3e}",
                      *counts, flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--sites", type=int, default=2048)
    parser.add_argument("--draws", type=int, default=128)
    parser.add_argument("--temperature", type=float, default=1.5)
    parser.add_argument("--nodes", type=int, default=80)
    parser.add_argument("--seed", type=int, default=29122026)
    parser.add_argument("--steps", type=int, default=32)
    parser.add_argument("--final", type=int, default=64)
    args = parser.parse_args()
    experiment(args.sites, args.draws, args.temperature, args.nodes, args.seed, args.steps, args.final)
