"""Holdout comparison for the three rules fixed in trial.md."""
import numpy as np

from .equilibrium import bulk
from .snapshot import contrast
from .trial import coupled_noise, evolve, gibbs_positions


def rules(energy, m):
    """Return scores for the unmodified, cross-product and flat pooled tests."""
    mean, d = contrast(energy, m, order=1)
    original = (5*mean**2/3-d**2).mean(axis=-1)
    corrected = original - (5/(6*m))*(d*d).mean(axis=-1)
    # Recover each block mean from the pair mean and normalized difference.
    half = d/np.sqrt(2*m)
    blocks = np.concatenate((mean+half, mean-half), axis=-1)
    pooled = 1.5*blocks.mean(axis=-1)**2 - m*blocks.var(axis=-1, ddof=1)
    return np.stack((original, corrected, pooled), axis=-1)


def main():
    n, draws, temp, nodes, seed = 2048, 128, 1.5, 80, 29122027
    seq = np.random.SeedSequence(seed).spawn(5)
    sizes = (4, 8, 16, 32, 64, 128)
    print("law dt s M original cross pooled cross_gain cross_loss pool_gain pool_loss")
    for law, shift in (("G", 0), ("K", 1)):
        q = (gibbs_positions(np.random.default_rng(seq[0]), draws, n, temp, nodes)
             if law == "G" else np.zeros((draws, n)))
        scale = np.sqrt(temp if law == "G" else 2*bulk(temp)[1])
        p = np.random.default_rng(seq[1+shift]).normal(0, scale, q.shape)
        for mul in (2, 1):
            dt = mul/64
            steps = [int(s/dt) for s in (0, 1, 4)]
            noise = coupled_noise(seq[3+shift], draws, 1/64, mul)
            for k, energy, _ in evolve(q, p, temp, dt, noise, steps):
                for m in sizes:
                    correct = (rules(energy, m) > 0) == (law == "G")
                    base, cross, pool = correct.T
                    print(law, dt, int(k*dt), m, *correct.sum(axis=0),
                          (cross & ~base).sum(), (base & ~cross).sum(),
                          (pool & ~base).sum(), (base & ~pool).sum(), flush=True)


if __name__ == "__main__":
    main()
