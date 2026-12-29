"""Exact finite checks for boundary.md. Only the Python standard library."""
from fractions import Fraction as Q
from pathlib import Path
import sys
from functools import lru_cache
from itertools import combinations
import unittest

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from boundary import classify, cutoffs, rates
from necklaces import data


def direct_torus(height, width, horizontal=1, vertical=1):
    """Exact deletion recursion. No masks for a row transfer are used here."""
    assert min(height, width) >= 4 and height % 2 == width % 2 == 0
    neighbors = []
    for y in range(height):
        for x in range(width):
            z = (y + (1 if (x + y) % 2 == 0 else -1)) % height
            neighbors.append((y * width + (x - 1) % width,
                              y * width + (x + 1) % width, z * width + x))

    @lru_cache(None)
    def count(mask):
        if not mask:
            return 1
        a = (mask & -mask).bit_length() - 1
        sub = mask ^ (1 << a)
        return count(sub) + sum(weight * count(sub ^ (1 << b))
                             for b, weight in zip(neighbors[a], (horizontal, horizontal, vertical))
                             if sub & (1 << b))
    total = count((1 << (height * width)) - 1)
    count.cache_clear()
    return total


def row(width, horizontal=1, half_vertical=1):
    """A cycle split at every removed vertex. Vertical weight is half_vertical**2."""
    path = [1, 1]
    for _ in range(2, width+1):
        path.append(path[-1] + horizontal*path[-2])

    def entry(i, j):
        mask = [((i if k % 2 else j) >> (k//2)) & 1 for k in range(width)]
        if not any(mask):
            return path[width] + horizontal*path[width-2]
        cut = mask.index(1)
        z = half_vertical**sum(mask)
        length = 0
        for used in mask[cut+1:] + mask[:cut+1]:
            if used:
                z *= path[length]
                length = 0
            else:
                length += 1
        return z

    slots = range(1 << (width//2))
    return [[entry(i, j) for j in slots] for i in slots]


def transpose(a):
    return list(map(list, zip(*a)))


def product(a, b):
    columns = transpose(b)
    return [[sum(x*y for x, y in zip(r, c)) for c in columns] for r in a]


def trace(a):
    return sum(r[i] for i, r in enumerate(a))


def odd_cycle_counts():
    """Count 4x4 odd winding cycles, sum inclusion-exclusion on prescribed cycles."""
    graph = [[] for _ in range(16)]
    for a in range(16):
        y, x = divmod(a, 4)
        b = 4*y + (x+1)%4
        graph[a].append((b, 0))
        graph[b].append((a, 0))
        if (y+x)%2 == 0:
            b = 4*((y+1)%4)+x
            graph[a].append((b, int(y==3)))
            graph[b].append((a, int(y==3)))

    @lru_cache(None)
    def count(mask):
        if not mask:
            return 1
        a = (mask & -mask).bit_length()-1
        sub = mask ^ (1 << a)
        return count(sub) + sum(count(sub ^ (1 << b)) for b, _ in graph[a]
                                if sub & (1 << b))
    # One orientation per cycle. Distinct cycles may have the same vertex mask.
    cycles = []

    def grow(root, first, a, used, parity):
        for b, crosses in graph[a]:
            if b == root and a > first and (parity ^ crosses):
                cycles.append(used)
            if b > root and not (used >> b) & 1:
                grow(root, first, b, used | (1 << b), parity ^ crosses)

    for root in range(16):
        for first, crosses in graph[root]:
            if first > root:
                grow(root, first, first, (1 << root) | (1 << first), crosses)

    full = (1 << 16)-1
    assert min(c.bit_count() for c in cycles) >= 8  # at most two disjoint
    w2 = sum(4*count(full ^ c ^ d)**2 for c, d in combinations(cycles, 2)
             if not c & d)
    w1 = sum(2*count(full ^ c)**2 for c in cycles)-2*w2
    w0 = count(full)**2 - w1 - w2
    return w0, w1, w2


class Boundary(unittest.TestCase):
    def test_thresholds(self):
        bounds = rates(data())
        eps = Q(1, 100)
        self.assertEqual([classify(10**k, eps, bounds) for k in range(3, 22, 3)],
                         [4, 6, 7, 9, 11, 12, None])
        self.assertEqual(list(cutoffs(bounds))[:4],
                         [(4, 8362, 8364), (5, 522682, 522684),
                          (6, 31987462, 31987464), (7, 1929336172, 1929336174)])
        self.assertEqual(classify(8362, eps, bounds), 4)
        self.assertEqual(classify(8364, eps, bounds), 5)
        self.assertIsNone(classify(115140457882, eps, bounds))
        for n in (998, 1001):
            with self.assertRaises(ValueError):
                classify(n, eps, bounds)
        self.assertIsNone(classify(1000, eps, {2: (Q(0), Q(1))}))
        damaged = data()
        damaged[26] = (100, 101)
        with self.assertRaises(ArithmeticError):
            rates(damaged)

    def test_counts(self):
        # Includes an odd number of rows and unequal edge activities.
        for n, ell, h, b in ((4, 2, 1, 1), (4, 3, 1, 1), (6, 2, 1, 1),
                             (4, 3, 2, 3), (6, 2, 3, 2)):
            with self.subTest(n=n, ell=ell, horizontal=h, vertical=b*b):
                a = row(n, h, b)
                m = product(a, transpose(a))
                r, p = a, m
                for t in range(1, ell):
                    r = product(r, transpose(a) if t % 2 else a)
                    p = product(p, m)
                self.assertEqual(product(r, transpose(r)), p)
                self.assertEqual(trace(p), direct_torus(2*ell, n, h, b*b))
                self.assertEqual(trace(product(p, p)), direct_torus(4*ell, n, h, b*b))

    def test_winding_by_inclusion_exclusion(self):
        counts = odd_cycle_counts()
        self.assertEqual(counts, (125522208, 97024, 32))
        self.assertEqual(sum(counts), direct_torus(4, 4)**2)
        self.assertEqual(counts[0], direct_torus(8, 4))


if __name__ == "__main__":
    unittest.main()
