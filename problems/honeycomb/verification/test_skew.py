"""Small graph, witness and endpoint checks for the skew honeycomb moments."""
from functools import lru_cache
from pathlib import Path
from fractions import Fraction as Q
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import skew
import paired

C = ((2, 1, 1, 1), (1, 0, 1, 0), (1, 1, 0, 0), (1, 0, 0, 0))


def matching_counter(adj):
    @lru_cache(None)
    def count(mask):
        if not mask:
            return 1
        low = mask & -mask
        rest = mask ^ low
        total = count(rest)
        for i in adj[low.bit_length()-1]:
            if (rest >> i) & 1:
                total += count(rest ^ (1 << i))
        return total
    return count


def direct(j, k, n):
    h = 2*j
    adj = [set() for _ in range(n*h)]

    def edge(a, b):
        adj[a].add(b)
        adj[b].add(a)

    for y in range(h):
        for x in range(n):
            edge(y*n+x, y*n+(x+1) % n)
            if (x+y) % 2 == 0:
                target = (y+1)*n+x if y+1 < h else (x-2*k) % n
                edge(y*n+x, target)
    return matching_counter(adj)((1 << (n*h))-1)


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def row_count(j, k, n):
    r = n//2
    count = matching_counter([[(x-1) % n, (x+1) % n] for x in range(n)])

    def row(left, right):
        removed = sum(((left >> i) & 1) << (2*i+1) for i in range(r))
        removed += sum(((right >> i) & 1) << (2*i) for i in range(r))
        return count((1 << n)-1-removed)

    a = [[row(left, right) for right in range(1 << r)] for left in range(1 << r)]
    b = mul(a, list(zip(*a)))
    c = b
    for _ in range(j-1):
        c = mul(c, b)
    return sum(c[i][sum(((i >> y) & 1) << ((y+k) % r) for y in range(r))]
               for i in range(1 << r))


def gates(j, k):
    h = 2*j
    waiting = [set() for _ in range(h)]
    for y in range(h):
        a, b = (y-1) % h, y
        if (y+min(y, 2*k)) % 2:
            a, b = b, a
        waiting[b].add(a)
    sequence = []
    for _ in range(h):
        candidate = next(a for a in range(h) if a not in sequence and
                         all(b in sequence for b in waiting[a]))
        sequence.append(candidate)
    return sequence


def transform(j, k, v, witness=False):
    for s, gate in enumerate(gates(j, k), 1):
        a, b = 1 << gate, 1 << ((gate+1) % (2*j))
        w = [0]*len(v)
        for mask in range(len(v)):
            if mask & (a | b):
                continue
            group = [mask, mask+a, mask+b, mask+a+b]
            for m, row in zip(group, C):
                w[m] = sum(c*v[i] for c, i in zip(row, group))
        if witness and (s % 8 == 0 or s == 2*j):
            shift = max(w).bit_length()-108
            w = [x >> shift for x in w]
        v = w
    return v


def reflected(j, k, m):
    return sum(((m >> y) & 1) << ((2*k-y) % (2*j)) for y in range(2*j))


class Skew(unittest.TestCase):
    def test_graph_and_transfers(self):
        for j, k in ((2, 1), (3, 1), (3, 2)):
            q = 1 << (2*j)
            # image of a basis vector is a column, so t is the transpose
            t = [transform(j, k, [int(a == i) for i in range(q)]) for a in range(q)]
            perm = [reflected(j, k, m) for m in range(q)]
            for a in range(q):
                for b in range(q):
                    self.assertEqual(t[a][b], t[perm[b]][perm[a]])
                    self.assertGreater(t[a][b], 0)
                    self.assertGreaterEqual(t[0][b], t[a][b])
            power = mul(t, t)
            for n in (4, 6):
                if n == 6:
                    power = mul(power, t)
                exact = direct(j, k, n)
                self.assertEqual(exact, sum(power[i][i] for i in range(q)))
                self.assertEqual(exact, row_count(j, k, n))

    def test_exact_witness(self):
        for line in (skew.HERE/"skew-ratios.txt").read_text().splitlines():
            j, k, s, a, b, c, d, *digits = map(int, line.split())
            if j > 5:
                continue
            n = 1 << (2*j)
            v = [1 << 107]*n
            for _ in range(22):
                v = transform(j, k, v, True)
            w = transform(j, k, v)
            self.assertEqual(Q(a, b), min(Q(x >> s, y) for x, y in zip(w, v)))
            self.assertEqual(Q(c, d), max(Q((x >> s)+1, y) for x, y in zip(w, v)))
            z = [v[reflected(j, k, m)] for m in range(n)]
            for r, t in enumerate((v, transform(j, k, [x % (1 << 54) for x in v]),
                                   transform(j, k, [x >> 54 for x in v]))):
                total = sum(x*y for x, y in zip(z, t))
                self.assertEqual(total, paired.decode(digits[8*r:8*r+8]))

    def test_endpoints(self):
        s = skew.traces()
        self.assertEqual(len(s), 50)
        low, high = skew.check(s)
        self.assertEqual((high-low)*10**41, 12140)
        with self.assertRaises(ArithmeticError):
            skew.check(s, left=low+Q(1, 10**41))
        with self.assertRaises(ArithmeticError):
            skew.check(s, right=high-Q(1, 10**41))


if __name__ == "__main__":
    unittest.main()
