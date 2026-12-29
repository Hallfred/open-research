"""Rational checks of the soft-wall derivative bounds on finite slabs."""
from fractions import Fraction as F
from functools import lru_cache
from random import Random


if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def slab(height, seed):
    # Width six, coordinates x=-2..3, y=1..height. The tested paths
    # use only the central two columns, with degree-three exterior neighbors.
    n = 6 * height
    columns = [i % 6 - 2 for i in range(n)]
    weights = [32 ** max(0, x) * 33 ** (3-max(0, x)) for x in columns]
    scale = 33**3  # weights are f times scale
    rng = Random(seed)
    if seed == 0:
        monomers = [1] * n
    elif seed == 1:
        monomers = [2] * n
    else:
        monomers = [rng.randrange(1, 3) for i in range(n)]

    adj = [[] for i in range(n)]

    def connect(i, j):
        adj[i].append(j)
        adj[j].append(i)
        assert max(weights[i], weights[j])*32 <= min(weights[i], weights[j])*33

    for i in range(n):
        x, y = columns[i], 1+i//6
        if x < 3:
            connect(i, i+1)
        if y < height and (x+y)%2 == 0:
            connect(i, i+6)

    @lru_cache(None)
    def zd(mask):
        # Partition count and its derivative for monomer weights
        # a(v)*exp(t*f(v)), evaluated at zero, derivative times scale.
        if not mask:
            return 1, 0
        e = mask & -mask
        i = e.bit_length()-1
        rem = mask ^ e
        z, d = zd(rem)
        z, d = monomers[i]*z, monomers[i]*(d + z*weights[i])
        for j in adj[i]:
            if (rem >> j) & 1:
                z1, d1 = zd(rem ^ (1 << j))
                z += z1
                d += d1
        return z, d

    def mean(mask):
        z, d = zd(mask)
        return F(d, z)

    full = (1 << n)-1
    for rep in range(18):
        mask = full
        for _ in range(rep):
            mask &= ~(1 << rng.randrange(n))
        j = rng.choice([x for x in range(n) if (mask >> x) & 1])
        diff = abs(mean(mask)-mean(mask ^ (1 << j)))
        assert 29*diff <= 32*weights[j]

    def check(paths):
        flat = [i for p in paths for i in p]
        assert len(set(flat)) == len(flat)
        assert all(j in adj[i] for p in paths for i,j in zip(p, p[1:]))
        assert all(len(adj[j]) == 3 for i in flat for j in adj[i] if j not in flat)
        w = sum(weights[i] for i in flat)
        delta = mean(full)-mean(full ^ sum(1 << i for i in flat))
        assert 116*delta >= 7*w-176*scale*len(paths)
        assert abs(delta) <= 4*w

    path = []
    for y in range(2, height):
        x = 1 if y % 2 == 0 else 0
        path.extend((6*(y-1)+2+x, 6*(y-1)+3-x))
    check([path])
    check([path[:2], path[2:]])
    check([path[:1], path[-1:]])
    if height >= 32:
        assert 7*sum(weights[i] for i in path)>176*scale
    zd.cache_clear()


if __name__ == '__main__':
    for h in [6, 34]:
        for seed in range(6):
            slab(h, seed)
    print('216 one-site and 36 path-set derivative checks passed.')
