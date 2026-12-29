"""Check odd, diagonal and rotated periods and the signed angular tests."""
from fractions import Fraction as Q
from functools import lru_cache
import unittest

import angular as a
from paired import decode


def adjacency(h, d, n):
    rows = [set() for _ in range(h*n)]

    def link(i, j):
        rows[i].add(j)
        rows[j].add(i)

    for i in range(h*n):
        y, x = divmod(i, n)
        link(i, n*y+(x+1) % n)
        if (x+y) % 2 == 0:
            link(i, i+n if y+1 < h else (x-d) % n)
    return rows


def counter(graph):
    @lru_cache(None)
    def count(m):
        if not m:
            return 1
        bit = m & -m
        rest = m ^ bit
        return count(rest) + sum(count(rest ^ (1 << j))
                                 for j in graph[bit.bit_length()-1] if rest >> j & 1)
    return count


def mul(x, y):
    return [[sum(u*v for u, v in zip(r, c)) for c in zip(*y)] for r in x]


def row_count(h, d, n):
    r = n//2
    count = counter([[(x-1) % n, (x+1) % n] for x in range(n)])

    def cell(i, j):
        removed = sum(((i >> k) & 1) << (2*k+1) for k in range(r))
        removed += sum(((j >> k) & 1) << (2*k) for k in range(r))
        return count((1 << n)-1-removed)

    matrix = [[cell(i, j) for j in range(1 << r)] for i in range(1 << r)]
    power = matrix
    for i in range(1, h):
        power = mul(power, list(zip(*matrix)) if i % 2 else matrix)
    shift = (d+1)//2
    return sum(power[i][sum(((i >> j) & 1) << ((j+shift) % r) for j in range(r))]
               for i in range(1 << r))


def normalize(v, keep):
    shift = max(v).bit_length()-keep
    return [x >> shift for x in v]


def transform(v, h, d, keep=None):
    """Python integers with explicit sums over disjoint gate masks."""
    def gate(x, y, w):
        mask = (1 << x) | (1 << y)
        subs = [s for s in (0, 1 << x, 1 << y, mask)]
        return [sum(w[(m & ~mask) | s] for s in subs if not m & s)
                + (0 if m & mask else w[m]) for m in range(1 << h)]

    if d == h:
        def endpoint(x, w, occupied):
            return [(0 if occupied else w[m ^ x]) if m & x else
                    (w[m] if occupied else w[m]+w[m ^ x]) for m in range(1 << h)]

        result = [0]*(1 << h)
        for occupied in (0, 1):
            w = endpoint(1, v, occupied)
            for y in range(h-1):
                w = gate(y, y+1, w)
            w = endpoint(1 << (h-1), w, occupied)
            result = [t+u for t, u in zip(result, w)]
        return normalize(result, keep) if keep else result

    required = [set() for _ in range(h)]
    for y in range(h):
        i, j = (y-1) % h, y
        if (y+min(y, d)) % 2:
            i, j = j, i
        required[j].add(i)
    done = set()
    while len(done) < h:
        i = next(i for i in range(h) if i not in done and required[i] <= done)
        done.add(i)
        v = gate(i, (i+1) % h, v)
        if keep and (len(done) % 8 == 0 or len(done) == h):
            v = normalize(v, keep)
    return v


def reflection(h, d, x):
    pivot = h-1 if h == d else d
    return sum(((x >> i) & 1) << ((pivot-i) % h) for i in range(h))


class Angular(unittest.TestCase):
    def test_direct_and_transfer(self):
        for h, d in [(2, 2), (3, 1), (3, 3), (4, 4), (5, 1), (5, 3), (5, 5)]:
            size = 1 << h
            # Each row contains the image of a basis vector.
            t = [transform([int(i == k) for k in range(size)], h, d)
                 for i in range(size)]
            perm = [reflection(h, d, i) for i in range(size)]
            for i in range(size):
                for j in range(size):
                    self.assertEqual(t[i][j], t[perm[j]][perm[i]])
                    self.assertGreater(t[i][j], 0)
            u = mul(t, t)
            for n in (4, 6):
                if n == 6:
                    u = mul(u, t)
                value = counter(adjacency(h, d, n))((1 << (h*n))-1)
                self.assertEqual(value, row_count(h, d, n))
                self.assertEqual(value, sum(u[i][i] for i in range(size)))

    def test_rotation(self):
        for h, d in a.coefficients(a.LOW, True):
            if d <= h:
                continue
            g, k = (d+h)//2, (d-3*h)//2
            source = adjacency(h, d, 2*g)
            target = adjacency(g, k, 2*h)
            image = []
            for i in range(len(source)):
                y, x = divmod(i, 2*g)
                odd = (x+y) % 2
                xx = (x-3*y+odd)//2+1
                yy = (x+y-odd)//2
                wraps, row = divmod(yy, g)
                image.append(2*h*row+(xx-k*wraps) % (2*h))
            self.assertEqual(sorted(image), list(range(len(target))))
            for i, neighbors in enumerate(source):
                self.assertEqual({image[j] for j in neighbors}, target[image[i]])

    def test_witness(self):
        for line in (a.HERE/"angular-ratios.txt").read_text().splitlines():
            h, d, s, l, b, u, e, *sums = map(int, line.split())
            if h > 9:
                continue
            keep = min(108, 125-(7*h+2)//3) if d == h else 108
            v = [1 << (keep-1)]*(1 << h)
            for _ in range(34):
                v = transform(v, h, d, keep)
            image = transform(v, h, d)
            self.assertEqual(Q(l, b), min(Q(y >> s, x) for x, y in zip(v, image)))
            self.assertEqual(Q(u, e), max(Q((y >> s)+1, x) for x, y in zip(v, image)))
            z = [v[reflection(h, d, i)] for i in range(1 << h)]
            for i, y in enumerate((v, transform([x % (1 << 54) for x in v], h, d),
                                   transform([x >> 54 for x in v], h, d))):
                self.assertEqual(sum(t*r for t, r in zip(z, y)),
                                 decode(sums[i*8:i*8+8]))

    def test_power_and_cosines(self):
        for k in range(1, 23):
            for n in (0, 1, 109, 10**53):
                self.assertEqual(a.root_floor((n+1)**k-1, k), n)
        for low, q in ((True, a.LOW), (False, a.HIGH)):
            terms = a.coefficients(q, low)
            for b in (Q(-1), Q(3, 5), Q(1)):
                c = [1, b]
                for _ in range(28):
                    c.append(2*b*c[-1]-c[-2])
                t = Q(3, 4)
                value = sum(w*t**m*c[k] for w, (m, k) in zip(q, a.BASIS))
                target = value**2*t**2*(t**2-(a.B if low else 0))
                self.assertEqual(sum(w*t**m*c[k] for (m, k), w in terms.items()), target)

    def test_endpoints(self):
        s = a.traces()
        self.assertEqual(len(s), 208)
        left, right = a.check(s)
        self.assertEqual((right-left)*10**48, 35985)
        with self.assertRaisesRegex(ArithmeticError, "endpoint not certified"):
            a.check(s, left=left+Q(1, 10**48))
        with self.assertRaisesRegex(ArithmeticError, "endpoint not certified"):
            a.check(s, right=right-Q(1, 10**48))


if __name__ == "__main__":
    unittest.main()
