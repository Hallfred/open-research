"""Check directed path inequalities on small weighted graphs and uniform budgets."""
from fractions import Fraction as Q
from functools import lru_cache
import unittest


def small_torus(u, v, deleted=()):
    """4 by 4. Return each oriented step with weight and lift increment."""
    graph = [[] for _ in range(16)]
    mask = (1 << 16)-1
    for i in deleted:
        mask ^= 1 << i
    for i, row in enumerate(graph):
        y, x = divmod(i, 4)
        dy = 1 if (x+y) % 2 == 0 else -1
        row.extend([(4*y+(x+1) % 4, u, 0), (4*y+(x-1) % 4, u, 0),
                    (4*((y+dy) % 4)+x, v, dy)])
    return graph, mask


def paths(graph, full, root, end):
    """Partition by displacement, directly deleting the vertices of each path."""
    @lru_cache(None)
    def count(mask):
        if not mask:
            return 1
        i = (mask & -mask).bit_length()-1
        rem = mask ^ (1 << i)
        return count(rem) + sum(w*count(rem ^ (1 << j))
                                for j, w, _ in graph[i] if rem & (1 << j))

    totals = {}

    def visit(i, mask, height, weight):
        rem = mask ^ (1 << i)
        if i == end:
            totals[height] = totals.get(height, 0) + weight*count(rem)**2
            return
        for j, w, dy in graph[i]:
            if rem & (1 << j):
                visit(j, rem, height+dy, weight*w)

    visit(root, full, 0, 1)
    z, vacancy = count(full), count(full ^ (1 << root))
    count.cache_clear()
    return totals, z, vacancy


class Tilt(unittest.TestCase):
    def test_directed_paths(self):
        # The chosen tilts satisfy v(t-1)^2 <= 4t by integer arithmetic.
        for u, v, t in [(1, 1, Q(14571, 2500)), (5, 3, Q(3)), (2, 8, Q(2))]:
            self.assertLessEqual(v*(t-1)**2, 4*t)
            for deleted in ((), (2,), (4, 7, 15)):
                graph, mask = small_torus(u, v, deleted)
                # Vertex 0 is even. Cut its outgoing edge towards the odd site.
                total = 0
                for start, w, dy in graph[0]:
                    if not mask & (1 << start):
                        continue
                    sums, z, vacant = paths(graph, mask, start, 0)
                    self.assertTrue(all((key+dy) % 4 == 0 for key in sums))
                    self.assertLessEqual(sum(t**k*c for k, c in sums.items()),
                                         vacant*(z-vacant))
                    hit = 2*w*sum(c for k, c in sums.items() if k+dy >= 4)
                    self.assertLessEqual(2*hit*t**(4-dy), w*z*z)
                    total += hit
                self.assertLessEqual(2*total*t**4, (2*u+v*t)*z*z)
                if u == v == 1 and not deleted:
                    self.assertEqual(z, 11208)
                    self.assertGreater(total, 0)

    def test_budgets(self):
        lo, hi = Q(17, 100), Q(8579, 50000)
        # sigma is the smaller root of x^2-6x+1.
        self.assertGreater(lo*lo-6*lo+1, 0)
        self.assertLess(hi*hi-6*hi+1, 0)
        self.assertLess(hi**2, Q(2944, 100000))
        self.assertLess(144*16*hi**16, Q(131, 10**11))
        a = Q(3, 4)
        self.assertLess(a**8, lo)
        self.assertLess(144*(a**8/lo)**4, 18)
        self.assertLess(256*(1/(16*lo))**4, 5)
        self.assertLessEqual(120+18+5, 144)
        self.assertLessEqual(12*138, 1700)

        h = 8
        self.assertLess(138*h*hi**h, Q(1, 20))
        self.assertLess(200*h*hi**h, Q(1, 10))
        self.assertLess(16*h*(1/(16*lo))**h, 1)
        self.assertLess(16*h*256**h*a**(50*h-1), lo**h)
        self.assertLess(48*h*a**(30*h), lo**h)
        # Direct long-cycle tail at n=100H.
        self.assertLess(800*h*h*Q(1, 4096)**h, Q(1, 100))
        for base in (hi, 1/(16*lo), 256*a**50/lo, a**30/lo, Q(1, 4096)):
            self.assertLess(base*Q(h+1, h)**2, 1)


if __name__ == "__main__":
    unittest.main()
