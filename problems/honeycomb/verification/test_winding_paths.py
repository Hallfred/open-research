"""Independent checks of deletion, exceptional rows and winding walk filters."""
from collections import Counter, defaultdict
from fractions import Fraction as F
import unittest

from cycle_weights import DEPTH, HISTORY, row_weight
from winding import B, GAIN, H, N, W
from winding_paths import blocks, filtered_walks, single_descent


def explicit_rows(runs):
    # Retain the entire deleted set on the torus. Use 50 fractional bits.
    scale = 1 << 50
    removed = set()

    def visit(x, y, depth):
        v = (x % N, y % H)
        if v in removed:
            return 0, 0
        if depth == 0:
            return scale//3, scale
        removed.add(v)
        lo = hi = scale
        for a, b in ((x-1, y), (x+1, y), (x, y-1+2*((x+y) % 2))):
            l, u = visit(a, b, depth-1)
            lo += l
            hi += u
        removed.remove(v)
        return scale**2//hi, -((-scale**2)//lo)

    start = 0
    for i, run in enumerate(runs):
        sign = 1 if run > 0 else -1
        low = high = 1
        for j in range(abs(run)+1):
            x = start+sign*j
            l, u = visit(x, i, DEPTH)
            low *= l
            high *= u
            removed.add((x % N, i))
        denominator = scale**(2*(abs(run)+1))
        yield start, F(low*low, denominator), F(high*high, denominator)
        start += run


def enumerate_descents(h, limit):
    # Fix a downward edge. Enumerate simple paths on the cylinder itself,
    # using no further downward step. Count all internal unused edges.
    counts, weights = Counter(), Counter()
    seen = {(0, 0)}

    def neighbors(x, y):
        return ((x-1, y), (x+1, y), (x, (y+2*((x+y) % 2)-1) % h))

    def walk(x, y, height):
        if (x, y) == (0, 0) and height == h:
            chords = sum(w in seen for v in seen for w in neighbors(*v))//2 - len(seen)
            t = len(seen)//2-h
            counts[t] += 1
            weights[t] += W**(len(seen)-2*chords)*B**(2*chords)
            return
        if (x, y) in seen or len(seen)+abs(x)+h-height > limit:
            return
        seen.add((x, y))
        for a, b in neighbors(x, y):
            if b == y:
                walk(a, b, height)
            elif (b-y) % h == 1:
                walk(a, b, height+1)
        seen.remove((x, y))

    walk(0, h-1, -1)
    return counts, weights


class Paths(unittest.TestCase):
    def test_full_history(self):
        for runs in ([1, -1]*14, [3, 1, -3, -1]*7, [1]*13 + [-1]*13 + [-7, 7]):
            self.assertEqual(sum(runs), 0)
            for i, (x, l, u) in enumerate(explicit_rows(runs)):
                prior = tuple(reversed(runs[max(0, i-HISTORY):i]))
                a, b = row_weight(prior, runs[i], min(H-i, DEPTH+1), -x if H-i <= 4 else 0)
                scale = 1 << (48+2*abs(runs[i]))
                self.assertLessEqual(a, l*scale)
                self.assertGreaterEqual(b, u*scale)

    def test_one_descent(self):
        h, max_t = 6, 5
        count, weight = enumerate_descents(h, 2*(h+max_t))
        groups = blocks(max_t)
        self.assertGreater(sum(count.values()), 0)
        for t in range(max_t+1):
            n, budget = single_descent(h, t, groups)
            self.assertEqual(n, count[t])
            self.assertGreaterEqual(budget, weight[t]*GAIN**max(0, 2*h-2*t+4))

    def test_filter(self):
        # Unpacked recurrence. Retain the last five sites and reject any
        # return of length six by checking the sixth previous position.
        h, limit = 4, 26
        states = {(0, 1, ((0, 0),), 0): 1}
        expected = {}
        for length in range(2, limit+1):
            nxt = defaultdict(int)
            counts = Counter()
            for (x, y, history, down), mult in states.items():
                for a, b in ((x+1, y), (x-1, y), (x, y+1-2*((x+y) % 2))):
                    if (a, b) in history:
                        continue
                    d = min(2, down + int(b < y))
                    if a == 0 and b == y and b > 0 and b % (2*h) == h:
                        counts[b//h, d] += mult
                    nxt[a, b, (history+((x, y),))[-5:], d] += mult
            states = nxt
            if length >= 2*h and length % 2 == 0:
                expected[length] = counts
        self.assertEqual(dict(filtered_walks(h, limit)), expected)

    def test_uniform_bound(self):
        from rate import check_rate, excess
        from winding import corrections

        check_rate()
        l, u = excess(H)
        a, b = corrections()
        self.assertTrue(0 < l < u < 2*F(1, 4)**H)
        self.assertTrue(l/H <= b and u/H >= a)
        for bad in (26, 29):
            with self.assertRaises(ValueError):
                excess(bad)
