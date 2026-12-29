"""Independent small-graph checks of the marked contact transfer."""
from fractions import Fraction as Q
from pathlib import Path
from functools import lru_cache
import unittest

if __package__:
    from .test_exclusion import leftmost_loops, translate
    from .marked import slab, estimate, bounds
else:
    from test_exclusion import leftmost_loops, translate
    from marked import slab, estimate, bounds


def deletion(h, width, buffer, gap=None):
    """Prescribe each geometric cycle once and count by deleting vertices."""
    n = width + 2*buffer
    def idx(x, y):
        return (x+buffer)*h + y
    neighbors = []
    for x in range(-buffer, width+buffer):
        for y in range(h):
            z = (y + (1 if (x+y)%2 == 0 else -1)) % h
            adj = [idx(x,z)]
            if x > -buffer:
                adj.append(idx(x-1, y))
            if x < width+buffer-1:
                adj.append(idx(x+1, y))
            neighbors.append(adj)

    @lru_cache(None)
    def count(mask):
        if not mask:
            return 1
        v = (mask & -mask).bit_length()-1
        rest = mask ^ (1 << v)
        return count(rest) + sum(count(rest ^ (1 << u))
                                 for u in neighbors[v] if rest & (1 << u))

    def loops(i):
        for c in leftmost_loops(h, width-i):
            yield sum(1 << idx(x,y) for x,y in translate(c,i,h))

    full = (1 << (n*h))-1
    if gap is None:
        total = sum(2*count(full ^ c)**2 for c in loops(0))
    else:
        other = list(loops(gap))
        total = sum(4*count(full ^ c ^ d)**2 for c in loops(0)
                    for d in other if not c & d)
    probability = Q(total, count(full)**2)
    count.cache_clear()
    return probability


class Contact(unittest.TestCase):
    def test_direct_counts(self):
        for h, width, buffer in ((4,4,0),(4,5,1),(4,6,2),(6,4,0),(6,5,1)):
            for gap in [None,*range(1,width-1)]:
                with self.subTest(h=h, width=width, buffer=buffer, gap=gap):
                    direct = deletion(h,width,buffer,gap)
                    if gap == 1:
                        self.assertEqual(direct,0)
                    else:
                        self.assertGreater(direct,0)
                    self.assertEqual(slab(h,width,buffer,gap),direct)

    def test_saved_height_eight(self):
        saved = Path(__file__).resolve().parents[1] / "marked-8.txt"
        first, second = saved.read_text(encoding='ascii').splitlines()
        self.assertTrue(first.startswith("one ") and second.startswith("two "))
        one, two = Q(first.split()[1]), Q(second.split()[1])
        low, high = bounds(8, 20, 50, 2, one, two)[2]
        self.assertTrue(Q(158978126, 10**8) < low < high < Q(158997310, 10**8))

    def test_invalid_gap(self):
        for gap in (-1, 0, 6):
            with self.assertRaises(ValueError):
                slab(4,6,2,gap)
            with self.assertRaises(ValueError):
                estimate(4,6,20,gap)

    def test_shifted_windows(self):
        a = estimate(4, width=24, buffer=60)
        b = estimate(4, width=25, buffer=53)
        for (p,q),(r,s) in zip(a,b):
            self.assertLessEqual(max(p,r),min(q,s))
        self.assertGreater(a[2][0],Q(211725757,10**8))
        self.assertLess(a[2][1],Q(211725758,10**8))


if __name__ == '__main__':
    unittest.main()
