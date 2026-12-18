"""Small exact checks for conventions, truncation and error directions."""
import unittest
from fractions import Fraction as Q

from radau import annihilator, radau
from verification.hermite import half_log_interval
from verification.packed import strips


def by_edge_subsets(m, n, phase):
    """Literal free-boundary graph on one-based pairs."""
    edges = []
    for i in range(1,m+1):
        for j in range(1,n+1):
            if j < n:
                edges.append(((i,j),(i,j+1)))
            if i < m and (i+j)%2 == phase:
                edges.append(((i,j),(i+1,j)))
    counts = [0]*(m*n//2+1)
    for subset in range(1 << len(edges)):
        vertices = {v for b,edge in enumerate(edges) if subset & (1 << b) for v in edge}
        if len(vertices) == 2*subset.bit_count():
            counts[subset.bit_count()] += 1
    return counts


class Audit(unittest.TestCase):
    def test_boxes(self):
        for m,n in [(1,1),(1,4),(3,1),(2,3),(2,5),(3,4)]:
            for phase in (0,1):
                exact = by_edge_subsets(m,n,phase)
                for order in (1,len(exact)-1):
                    for w,h,across in [(m,n,True),(n,m,False)]:
                        z = list(strips(w,h,across,phase,order))[-1]
                        self.assertEqual(z,(exact+[0]*order)[:order+1])
        self.assertEqual(by_edge_subsets(2,3,0),[1,6,9,2])
        self.assertEqual(by_edge_subsets(2,3,1),[1,5,4,0])

    def test_three_atoms(self):
        # Uniform on 0,3,6 gives M1=3, M2=15. Radau nodes are
        # (0,5) and (9/5,8), with the mean fixing the two weights.
        m = [1,3,15]
        for e,x in [(0,Q(5)),(8,Q(9,5))]:
            self.assertEqual(annihilator(m,e),[e*x,-e-x,1])
            weight = (3-e)/(x-e)
            rule = [weight*a+(1-weight)*b for a,b in zip(
                half_log_interval(x), half_log_interval(Q(e)))]
            low,high = radau(m,e)
            self.assertLessEqual(low,rule[0])
            self.assertLessEqual(rule[1],high)
        exact = [sum(v)/3 for v in zip(*(half_log_interval(Q(x)) for x in (0,3,6)))]
        self.assertLess(radau(m,0)[1],exact[0])
        self.assertLess(exact[1],radau(m,8)[0])

    def test_fail_closed(self):
        with self.assertRaises(ValueError):
            radau([1,3],0)
        with self.assertRaises(ArithmeticError):
            radau([1,3,25],8)
