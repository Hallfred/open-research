"""Combinatorial cross-checks for the double cover and the winding sums."""
from collections import Counter, defaultdict
from functools import cache
from math import comb
from fractions import Fraction
import unittest

from necklaces import bounds, data
from verification.test_cylinders import torus
from winding import B, GAIN, H, LIMIT, W, enclosure, monotone, returns


def graph(h, n):
    adjacency = [[] for _ in range(h*n)]
    for i in range(h):
        for j in range(n):
            v = n*i+j
            for u in [n*i+(j+1)%n] + ([n*((i+1)%h)+j] if (i+j)%2 == 0 else []):
                adjacency[v].append(u)
                adjacency[u].append(v)

    @cache
    def match(mask):
        if not mask:
            return 1
        v = mask.bit_length()-1
        rest = mask ^ (1 << v)
        return match(rest) + sum(match(rest ^ (1 << u))
                                 for u in adjacency[v] if rest & (1 << u))

    return adjacency, match


def odd_cycles():
    """Enumerate all simple cycles meeting the vertical seam oddly on 4 by 4."""
    adjacency, match = graph(4, 4)
    oriented = Counter()

    def visit(start, v, mask, odd):
        for u in adjacency[v]:
            parity = odd ^ (abs(u-v) == 12)
            if u == start and parity:
                oriented[mask] += 1
            elif u > start and not mask & (1 << u):
                visit(start, u, mask | (1 << u), parity)

    for start in range(16):
        visit(start, start, 1 << start, False)

    # Each unoriented cycle has two directions and two alternating colorings.
    # Three disjoint odd cycles cannot fit since each has at least 8 sites.
    full = (1 << 16)-1
    singles = doubles = 0
    for mask, count in oriented.items():
        singles += count * match(full ^ mask)**2
        for other, ways in oriented.items():
            if mask < other and not mask & other:
                doubles += count * ways * match(full ^ mask ^ other)**2
    return match(full), singles, doubles


class Winding(unittest.TestCase):
    def test_cover(self):
        z, first, second = odd_cycles()
        self.assertEqual(z, torus(4, 4))
        self.assertGreater(second, 0)
        self.assertEqual(z*z - first + second, torus(8, 4))

    def test_deletion_weights(self):
        # Direct stress cases for (3), even on cycles shorter than required.
        adjacency, match = graph(6, 8)
        full = (1 << 48)-1
        for runs, chords, shared in (((1, 1, 1, -1, -1, -1), 0, False),
                                     ((1, 1, 1, 1, 1, -5), 0, True),
                                     ((1, 1, 1, -3, 5, -5), 3, True)):
            x, sites = 1, []
            for y, run in enumerate(runs):
                step = 1 if run > 0 else -1
                sites.extend(8*y+(i % 8) for i in range(x, x+run+step, step))
                x += run
            self.assertEqual(len(set(sites)), len(sites))
            self.assertTrue(all(sites[i-1] in adjacency[v] for i, v in enumerate(sites)))
            m = [sum(w in sites for w in row) for row in adjacency]
            outside = set(range(48)) - set(sites)
            self.assertEqual(sum(m[v]-2 for v in sites), 2*chords)
            self.assertEqual(any(m[v] > 1 for v in outside), shared)
            good = sum(m[v] == 1 and any(not m[w] for w in adjacency[v]) for v in outside)
            ratio = Fraction(match(sum(1 << v for v in outside)), match(full))
            self.assertLessEqual(ratio**2, W**len(sites)*(B/W)**(2*chords)*GAIN**good)

    def test_walks(self):
        walk_rows = returns(LIMIT)
        # Keep the last direction. Pack coefficients by horizontal displacement
        # in base 2^LIMIT. No digit exceeds 2^(LIMIT-1) (two choices per step).
        unit = 1 << (LIMIT*LIMIT)
        counts = {(1, 0): unit}  # height, last horizontal increment (0 if vertical)
        for length in range(2, LIMIT+1):
            new = defaultdict(int)
            for (y, dx), value in counts.items():
                if dx >= 0:
                    new[y, 1] += value << LIMIT
                if dx <= 0:
                    new[y, -1] += value >> LIMIT
                if dx:
                    new[y + (1 if length % 2 else -1), 0] += value
            counts = new
            if length % 2 == 0:
                for j, value in enumerate(next(walk_rows)[1]):
                    total = sum(counts.get((j, d), 0) for d in (-1, 0, 1))
                    self.assertEqual((total // unit) % (1 << LIMIT), value)

    def test_runs(self):
        # Append odd signed runs and track the total number of extra pairs.
        counts = {(0, 0): 1}
        for h in range(1, H+1):
            new = defaultdict(int)
            for (x, t), value in counts.items():
                for more in range(LIMIT//2-H-t+1):
                    for sign in (-1, 1):
                        new[x+sign*(1+2*more), t+more] += value
            counts = new
        for t in range(LIMIT//2-H+1):
            self.assertEqual(monotone(H, t), counts[0, t])
        self.assertEqual(monotone(H, 0), comb(H, H//2))

    def test_nesting(self):
        l, u = bounds(data(), H, 7)
        a, b = enclosure()
        self.assertTrue(l < a < b < u)
