"""Exact checks of the negative-root cap and the through-vertex bound.

Run directly with Python 3.10 or newer.  No external packages are required.
The path and pair sums are computed by enumeration, without the covariance
identity. Matching counts use an independent deletion recurrence.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from random import Random


if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


class Graph:
    def __init__(self, n, edges):
        self.n = n
        self.full = (1 << n) - 1
        self.adj = [[] for _ in range(n)]
        self.edges = tuple(edges)
        for x, y, weight in self.edges:
            assert weight and x != y  # Only an artificial edge may be negative.
            self.adj[x].append((y, weight))
            self.adj[y].append((x, weight))

        @lru_cache(None)
        def matching(mask):
            if not mask:
                return 1
            bit = mask & -mask
            x = bit.bit_length() - 1
            rest = mask ^ bit
            return matching(rest) + sum(
                w * matching(rest ^ (1 << y))
                for y, w in self.adj[x] if (rest >> y) & 1
            )

        self.match = matching
        self.z = matching(self.full)
        self.cache = {}

    def delete(self, *points):
        return self.match(self.full ^ sum(1 << p for p in points))

    def paths(self, a, b):
        if (a, b) not in self.cache:
            def walk(x, seen, weight):
                if x == b:
                    yield seen, weight
                    return
                for y, w in self.adj[x]:
                    if not ((seen >> y) & 1):
                        yield from walk(y, seen | (1 << y), weight * w)
            self.cache[a, b] = tuple(walk(a, 1 << a, 1))
        return self.cache[a, b]

    def single(self, a, b, via=None):
        return sum(
            w * self.match(self.full ^ seen) ** 2
            for seen, w in self.paths(a, b)
            if via is None or (seen >> via) & 1
        )

    def pair(self, a, b, c, d):
        return sum(
            f * g * self.match(self.full ^ p ^ q) ** 2
            for i, j in [(c, d), (d, c)]
            for p, f in self.paths(a, i)
            for q, g in self.paths(b, j)
            if not p & q
        )


def check(g, a, b, c, d):
    z = g.z
    pair = g.pair(a, b, c, d)
    ac, bd, ad, bc = (g.single(i, j) for i, j in
                       [(a, c), (b, d), (a, d), (b, c)])
    for i, j in combinations((a, b, c, d), 2):
        same = {i, j} in ({a, b}, {c, d})
        cov = z * g.delete(i, j) - g.delete(i) * g.delete(j)
        assert g.single(i, j) == (-cov if same else cov)
        for v in range(g.n):
            if v not in (i, j):
                assert (g.single(i, j, v) * g.delete(v) ** 2
                        <= g.single(i, v) * g.single(v, j))

    gap = z ** 2 * pair - ac * bd - ad * bc
    assert gap ** 2 <= 4 * ac * bd * ad * bc

    def coordinate(seen, target):
        rest = g.full ^ seen
        bit = 1 << target
        deleted = g.match(rest ^ bit) if rest & bit else 0
        return z * deleted - g.delete(target) * g.match(rest)

    cc = cd = dd = 0
    for seen, w in g.paths(a, b):
        x, y = coordinate(seen, c), coordinate(seen, d)
        cc += w * x * x
        cd += w * x * y
        dd += w * y * y
    assert (cc, 2 * cd, dd) == (ac * bc, -gap, ad * bd)
    for t, u in ((1, 1), (2, 5), (3, -2)):
        v = g.n
        aug = Graph(v + 1, g.edges + ((v, c, t), (v, d, u)))
        root = -F(t * g.delete(c) + u * g.delete(d), z)

        def at_root(mask):
            value = aug.match(mask)
            if (mask >> v) & 1:
                value += (root - 1) * aug.match(mask ^ (1 << v))
            return value

        assert at_root(aug.full) == 0
        through = avoid = 0
        for seen, w in aug.paths(a, b):
            value = w * at_root(aug.full ^ seen) ** 2
            if (seen >> v) & 1:
                through += value
            else:
                avoid += value
        assert through == t * u * pair
        assert avoid >= 0
        assert z**2 * avoid == t*t*cc + 2*t*u*cd + u*u*dd
        assert z ** 2 * (through + avoid) == (t * ac + u * ad) * (t * bc + u * bd)
    return z, pair, ac, bd, ad, bc, gap


def slab(w, h):
    edges = []
    for i in range(w * h):
        x, y = i % w, 1 + i // w
        if x + 1 < w:
            edges.append((i, i + 1, 1))
        if y < h and (x + y) % 2 == 0:
            edges.append((i, i + w, 1))
    return Graph(w * h, edges)


def main():
    # All subgraphs of K_2,2, including disconnected examples.
    potential = [(a, c, 1) for a in (0, 1) for c in (2, 3)]
    for mask in range(16):
        check(Graph(4, [e for i, e in enumerate(potential) if mask >> i & 1]),
              0, 1, 2, 3)

    # A tree with a transverse edge between the two chains.
    tree = Graph(8, [(x, x+1, 1) for x in (0, 1, 2, 4, 5, 6)] + [(1, 6, 1)])
    _, _, ac, bd, ad, bc, gap = check(tree, 0, 4, 3, 7)
    assert gap > 0 and gap ** 2 == 4 * ac * bd * ad * bc

    # Differences in weights, multiple paths, both pairings and missing paths.
    rng = Random(20261229)
    for j in range(100):
        m = 3 + j % 2
        edges = [(i, k, rng.randrange(1, 6))
                 for i in range(m) for k in range(m, 2*m) if rng.random() < .5]
        check(Graph(2*m, edges), 0, 1, m, m+1)

    # Direct finite checks on the unit-weight honeycomb lattice.
    count = 0
    for w, h in [(4, 2), (4, 4), (4, 6), (6, 2), (6, 4)]:
        g = slab(w, h)
        for a, b in combinations(range(0, w, 2), 2):
            for c, d in combinations(range(w*(h-1), w*h, 2), 2):
                result = check(g, a, b, c, d)
                count += 1
                if (w, h) == (4, 4):
                    assert result == (2679, 1, 1718, 1989, 1479, 1479, 1572498)
                    print('4 by 4: Z, T, S_ac, S_bd, S_ad, S_bc, gap =', result)
    print('Passed 16 small subgraphs, one equality tree, 100 weighted graphs,',
          count, 'slab choices.')


if __name__ == '__main__':
    main()
