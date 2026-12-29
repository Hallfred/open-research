"""Exact finite checks of the open-path completion and cut bookkeeping."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
import unittest

K = 1536
q = Q(3, 4)


def edges(path):
    return {frozenset((a, b)) for a, b in zip(path, path[1:])}


def torus(n):
    """Six rows and n columns, both directions periodic."""
    return {frozenset(((x, y), other))
            for x in range(n) for y in range(6)
            for other in [((x+1) % n, y),
                          (x, (y+(-1 if (x+y) % 2 else 1)) % 6)]}


def completion(graph, removed):
    # Copies 0..2 have the original bipartition and 3..5 have it reversed.
    ret = {frozenset((i, v) for v in e) for i in range(6)
           for e in graph-removed}
    deficit = Counter(v for e in removed for v in e)
    for v, d in deficit.items():
        for i in range(3):
            for j in range(d):
                ret.add(frozenset(((i, v), (3+(i+j) % 3, v))))
    return ret


class Chaining(unittest.TestCase):
    def test_completion(self):
        # The first case has three removed edges at one outside vertex.
        # In the second a single spare edge serves two path endpoints.
        p = [(1, 2), (0, 2), (0, 3), (1, 3), (2, 3)]
        r = [(3, 2), (4, 2), (5, 2)]
        v = (2, 2)
        removed = edges([p[0], v, p[-1]]) | edges([v, r[0]]) | edges([r[-1], p[1]])
        a, b = [[(x, y) for x in range(29)] for y in (0, 1)]
        shared = edges([a[0], b[0]]) | edges([a[-1], b[-1]])
        for n, paths, drop in [(6, (p, r), removed), (30, (a, b), shared)]:
            g = torus(n)
            self.assertTrue(drop <= g)
            for path in paths:
                self.assertTrue(edges(path) <= g-drop)
            f = completion(g, drop)
            self.assertEqual(len(f), 6*len(g))
            deg = Counter(x for e in f for x in e)
            self.assertEqual(len(deg), 36*n)
            self.assertEqual(set(deg.values()), {3})
            for e in f:
                self.assertEqual({(i//3+x+y) % 2 for i, (x, y) in e}, {0, 1})
            used = set()
            for path in paths:
                for i in range(3):
                    cycle = ([(i, x) for x in path] +
                             [(i+3, x) for x in reversed(path)])
                    self.assertTrue(edges(cycle + cycle[:1]) <= f)
                    self.assertTrue(used.isdisjoint(cycle))
                    self.assertEqual(len(set(cycle)), 2*len(path))
                    if n == 30:
                        self.assertGreaterEqual(len(cycle), 56)
                    used.update(cycle)

    def test_tail_constants(self):
        B, beta, tau = Q(3172, 10000), Q(295, 1000), Q(1108, 10000)
        self.assertLess(2*B*B/(1-B), beta)
        self.assertLess(beta**11, tau**6)
        self.assertLess((2*B)**16, tau**2)
        self.assertEqual(2/(1-q), 8)
        self.assertEqual(2*q/(1-q), 6)
        self.assertEqual(Q(1, 6)-Q(192, K), Q(1, 24))
        # At the three thresholds L >= 16r. The slopes on the left
        # are all larger than 16, so each comparison persists thereafter.
        for slope, loss, r in [(Q(1, 6), 8, 96),
                               (Q(7, 48), 10, 160),
                               (Q(7, 12), 3, 6)]:
            self.assertGreater(K*slope/8, 16)
            self.assertEqual(K*(slope*r-loss)/8, 16*r)

    def test_load_splitting(self):
        # Rotation puts the left boundary at zero. Check each outside
        # vertex separately. Summation then handles any multiplicities.
        for h in (6, 8, 12):
            def load(i, y):
                d = (y-i-1) % h
                return q**d+q**(h-1-d)
            for j in range(2, h+1):
                for y in range(j+1, h+1):
                    for i in range(1, j):
                        self.assertLessEqual(load(i, y),
                                             q**i*load(0, y)+q**(j-i)*load(j, y))
            for y in range(1, h+1):
                self.assertLessEqual(sum(load(i, y) for i in range(h)), 8)

    def test_proxy_preimages(self):
        for h in range(1, 10):
            for mask in range(1 << (h-1)):
                cuts = [0]+[j for j in range(1, h) if mask >> (j-1) & 1]+[h]
                proxy = [max(i for i in cuts if i <= t) for t in range(h+1)]
                # The two-sided interval (i,j] contains exactly the rows
                # y with preceding proxy Y_{y-1}=i. H has its own proxy.
                pre = {i: j-i for i, j in zip(cuts, cuts[1:])}
                pre[h] = 1
                self.assertEqual(Counter(proxy), pre)
                pairs = Counter((proxy[s], proxy[t])
                                for s, t in combinations(range(h+1), 2))
                for i, j in combinations(cuts, 2):
                    self.assertEqual(pairs[i, j], pre[i]*pre[j])
                for s in range(h):
                    for t in range(s+1, h+1):
                        i, j = proxy[s], proxy[t]
                        if i == j:
                            continue
                        a, b = s-i, t-j
                        self.assertEqual(j-i, t-s+a-b)
                        self.assertLessEqual(j-i, t-s+a)

    def test_increment_exponent(self):
        for d in range(1, 23):
            for a in range(24):
                for u in range(1, 33):
                    self.assertGreaterEqual(a+min(Q(u*u, d+a), u),
                                            min(Q(u*u, d), u)*Q(1, 2))


if __name__ == "__main__":
    unittest.main()
