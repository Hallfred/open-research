"""Finite tests of the movable global-minimum bridge in wall-survival.md."""
from collections import Counter
from functools import lru_cache
from itertools import product
import unittest


def neighbors(x, y):
    return ((x-1, y), (x+1, y), (x, y + (1 if (x+y) % 2 == 0 else -1)))


def paths(h):
    """All legal slab paths starting at (0,1) in columns -3 through 2."""
    def extend(p):
        x, y = p[-1]
        if y == h and (x+y) % 2 == 0:
            yield p
        for v in neighbors(x, y):
            if -3 <= v[0] <= 2 and 1 <= v[1] <= h and v not in p:
                yield from extend(p+(v,))
    yield from extend(((0, 1),))


def reverse(p):
    t, h = p[-1]
    return tuple((x-t, h+1-y) for x, y in reversed(p))


def join(a, left, right, b):
    result = []
    dx = dy = 0
    for block in (reverse(a), left, reverse(right), b):
        result.extend((x+dx, y+dy) for x, y in block)
        dx, dy = result[-1]
    return tuple(result)


def recover(output, s, height):
    blocks = []
    for lo, hi in zip((0, s, s+height, s+2*height),
                      (s, s+height, s+2*height, output[-1][1])):
        block = [(x, y) for x, y in output if lo < y <= hi]
        blocks.append(tuple((x-block[0][0], y-lo) for x, y in block))
    return reverse(blocks[0]), blocks[1], reverse(blocks[2]), blocks[3]


def matching_count(vertices):
    """Direct monomer/dimer recursion on a small, free rectangle or subset."""
    @lru_cache(None)
    def z(s):
        if not s:
            return 1
        v = min(s, key=lambda u: (u[1], u[0]))
        t = s-{v}
        return z(t) + sum(z(t-{u}) for u in neighbors(*v) if u in t)
    count = z(frozenset(vertices))
    z.cache_clear()
    return count


class WallSurvival(unittest.TestCase):
    def test_reversal(self):
        for h, expected in enumerate((3, 10, 36, 128), 1):
            slabs = list(paths(h))
            self.assertEqual(len(slabs), expected)
            for p in slabs:
                q = reverse(p)
                self.assertEqual(reverse(q), p)
                self.assertEqual(q[0], (0, 1))
                self.assertEqual(q[-1], (-p[-1][0], h))
                for u, v in zip(q, q[1:]):
                    self.assertIn(v, neighbors(*u))

    def test_global_minimum(self):
        # Outside heights vary independently. The two auxiliary terminal
        # columns need not agree. Count geometric paths, not vertex sets.
        cases = ties = unequal = largest = 0
        for w, h in product((0, 1), (1, 3)):
            outer = [p for j in (1, 2) for p in paths(j) if min(p)[0] >= -w]
            bridge = [p for p in paths(h) if p[-1][0] < -w]
            counts = Counter()
            for inputs in product(outer, bridge, bridge, outer):
                a, left, right, b = inputs
                s = a[-1][1]
                out = join(*inputs)
                self.assertEqual(len(out), sum(map(len, inputs)))
                self.assertEqual(len(out), len(set(out)))
                self.assertEqual(out[-1][1], s+2*h+b[-1][1])
                for u, v in zip(out, out[1:]):
                    self.assertIn(v, neighbors(*u))
                low = min(out)[0]
                rows = [y for x, y in out if x == low]
                self.assertTrue(all(s < y <= s+2*h for y in rows))
                self.assertIn(s, range(min(rows)-2*h, min(rows)))
                self.assertEqual(recover(out, s, h), inputs)
                counts[out] += 1
                cases += 1
                ties += len(rows) > 1
                unequal += left[-1][0] != right[-1][0]
            self.assertLessEqual(max(counts.values()), 2*h)
            largest = max(largest, max(counts.values()))
        self.assertEqual((cases, ties, unequal, largest), (10440, 10440, 2610, 2))

    def test_matching_counts(self):
        # A finite analogue of a four-block comparison. Across the three
        # joins deleting r available edges changes Z by at most 2^r,
        # both before and after deleting the specified path vertices.
        a = ((0, 1), (1, 1))
        b = ((0, 1), (1, 1), (1, 2), (0, 2))
        left = ((0, 1), (-1, 1))
        right = ((0, 1), (-1, 1), (-2, 1), (-3, 1))
        out = join(a, left, right, b)
        g = {(x, y) for x in range(-3, 3) for y in range(1, 6)}
        self.assertTrue(set(out) <= g)
        for sites, expected in [(g, (5920548, 696449, 9)),
                                (g-set(out), (2340, 468, 4))]:
            r = sum((x, y+1) in sites for x, y in sites
                    if y <= 3 and (x+y) % 2 == 0)
            z = matching_count(sites)
            split = 1
            for rows in ((1,), (2,), (3,), (4, 5)):
                split *= matching_count(v for v in sites if v[1] in rows)
            self.assertEqual((z, split, r), expected)
            self.assertLessEqual(split, z)
            self.assertLessEqual(z, (1 << r)*split)


if __name__ == "__main__":
    unittest.main()
