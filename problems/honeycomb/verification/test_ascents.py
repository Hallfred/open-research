"""Compare the short recursion with exact path probabilities in finite boxes."""
from fractions import Fraction as Q
from functools import cache
from io import StringIO
import os
from pathlib import Path
import unittest

from verification.ascents import parse, transition


def finite_hits(word, missing):
    # Incoming vertical edge points down at (0,0). Work in a free box
    # containing every site of all depth-eight queries in this orientation.
    radius = 8
    edges = {}
    for y in range(-radius, radius+1):
        for x in range(-radius, radius+1):
            v = x, y
            edges[v] = {(x-1, y), (x+1, y), (x, y+2*((x+y)%2)-1)}
    past = {(0, -1)}
    x = 0
    for j, run in enumerate(word, 1):
        dx = -1 if run > 0 else 1
        past.update((x+dx*i, -j) for i in range(abs(run)+1))
        x -= run
    past.update(v for v in edges if v[1] < -len(word) and missing(*v))
    # Exact vacancy in a finite depth-eight path tree. The values at
    # its leaves can be chosen in [1/3,1]. Keep them equal to one.
    @cache
    def ratios(path):
        v = path[-1]
        if len(path) == 9:
            return Q(1)
        return 1/(Q(1)+sum(ratios(path+(w,)) for w in edges[v]-past-set(path)))

    hits = {r: Q(0) for r in (0, -5, -3, -1, 1, 3, 5)}
    stack = [((0, 0),)]
    while stack:
        path = stack.pop()
        x, y = path[-1]
        if y == 1:
            key = x if abs(x) <= 5 and min(j for i, j in path) == 0 else 0
            probability = Q(1)
            for i in range(1, len(path)):
                probability *= ratios(path[:i])*ratios(path[:i+1])
            hits[key] += probability
        elif len(path) < 9:
            stack.extend(path+(w,) for w in edges[x, y]-past-set(path))
    ratios.cache_clear()
    return hits


class Ascents(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.table = Path(os.environ["SMALL_ASCENTS"]).read_text()
        cls.unit, cls.budget, cls.rows = parse(StringIO(cls.table), small=True)

    def test_tree(self):
        for word, bounds in self.rows.items():
            for mask in (lambda x, y: True, lambda x, y: False,
                         lambda x, y: (x+2*y) % 3 == 0):
                values = finite_hits(word, mask)
                for (a, b), exact in zip(bounds, values.values(), strict=True):
                    self.assertLessEqual(a, self.unit*exact)
                    self.assertLessEqual(self.unit*exact, b)

    def test_history(self):
        self.assertEqual(transition((1, 3), -1, 6), (-1, 1))
        self.assertEqual(transition((3, -1), -3, 6), (-3,))
        self.assertEqual(transition((1,), 0, 6), ())

    def test_reject(self):
        lines = self.table.splitlines(keepends=True)
        for broken in (lines[:-1], lines+lines[-1:], lines[:1]+["0 1 0\n"]+lines[2:]):
            with self.assertRaises(ValueError):
                parse(iter(broken), small=True)
