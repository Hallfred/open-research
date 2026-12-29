"""Geometry of the close-minimum test on a six-row cylinder.

Both axes use the brick-wall convention from the proof.  The cylinder
is infinite in the horizontal direction. Each individual enumeration
is confined to four consecutive columns.
"""

from collections import defaultdict
from itertools import product
import unittest

H = 6


def shapes():
    def walk(path, crossing):
        x, y = path[-1]
        v = (y+(1 if (x+y) % 2 == 0 else -1)) % H
        for nxt in ((x, v), (x-1, y), (x+1, y)):
            if not 0 <= nxt[0] < 4 or nxt < path[0]:
                continue
            odd = crossing ^ (abs(y-nxt[1]) == H-1)
            if nxt == path[0]:
                if odd:
                    yield path
            elif nxt not in path:
                yield from walk(path+(nxt,), odd)

    for y in range(H):
        yield from walk(((0, y), (1, y)), False)


def cuts(path):
    levels = defaultdict(list)
    for (x, y), (u, v) in zip(path, path[1:]+path[:1]):
        if u == x:
            levels[y if (v-y) % H == 1 else v].append(x)
    return levels


def regular(path, w, r):
    return all(abs(x-u) < w for (x, y), (u, v) in product(path, repeat=2)
               if min((y-v) % H, (v-y) % H) <= r)


class Threshold(unittest.TestCase):
    def test_minima_and_order(self):
        paths = list(shapes())
        self.assertEqual(len(paths), 56)
        pairs = regular_cases = checked_cuts = 0
        for d in range(1, 5):
            for a, b in product(paths, repeat=2):
                c = tuple((x+d, (y+d) % H) for x, y in b)
                if not set(a).isdisjoint(c):
                    continue
                self.assertGreaterEqual(d, 2)
                pairs += 1
                left, right = cuts(a), cuts(c)
                common = {j for j in range(H) if len(left[j]) == len(right[j]) == 1}
                for j in common:
                    self.assertLess(left[j][0], right[j][0])
                    self.assertEqual((right[j][0]-left[j][0]) % 2, 0)
                for r in (1, 2):
                    w = d
                    if not regular(c, w, r):
                        continue
                    regular_cases += 1
                    for x, y in c:
                        if x != d:
                            continue
                        for i in range(r):
                            j = (y+i) % H
                            if j in common:
                                root, end = left[j][0], right[j][0]
                                self.assertLessEqual(end, 2*w)
                                self.assertLessEqual(end-root, 2*w)
                                self.assertGreaterEqual(min(u-root for u, _ in a+c), -2*w)
                                checked_cuts += 1
        self.assertGreater(pairs, 1000)
        self.assertGreater(regular_cases, 1000)
        self.assertGreater(checked_cuts, 1000)


if __name__ == "__main__":
    unittest.main()
