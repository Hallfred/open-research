"""Small exact checks for conventions, truncation and error directions."""
import unittest
from fractions import Fraction as Q

from radau import annihilator, radau
from verification.hermite import half_log_interval
from verification.packed import strips
from verification.lift import lift
from support import suffix_graph, upper_certificate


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
        with self.assertRaises(ValueError):
            radau([1,3,15],0,terms=2)
        with self.assertRaises(ValueError):
            radau([1,3,15],0,support=0)
        with self.assertRaises(ArithmeticError):
            radau([1,3,25],8)

    def test_lifting(self):
        # Point masses at both endpoints saturate the Chebyshev bound.
        for x in (0,3,8):
            m = [x**j for j in range(49)]
            self.assertEqual(lift([a % 2**64 for a in m]),m)
        with self.assertRaises(ValueError):
            lift([1,3,15],bits=4)
        self.assertEqual(lift([1,3],bits=4),[1,3])
        with self.assertRaises(ValueError):
            lift([1,3],bits=3)
        with self.assertRaises(ValueError):
            lift([1],bits=0)
        with self.assertRaises(ValueError):
            lift([1,16],bits=4)
        with self.assertRaises(ArithmeticError):
            lift([1,9])

    def test_strip_arguments(self):
        for args in [(0,2,True,0,1),(2,0,True,0,1),
                     (2,2,True,2,1),(2,2,True,0,-1)]:
            with self.assertRaises(ValueError):
                list(strips(*args))

    def test_memory(self):
        # Include paths long enough that old sites can be revisited.
        for memory, horizon in [(5,12),(17,20)]:
            rows = suffix_graph(memory)
            counts = [1]+[0]*(len(rows)-1)
            expected = [0]*(horizon+1)

            def visit(path, depth):
                expected[depth] += 1
                if depth == horizon:
                    return
                x,y = path[-1]
                for v in ((x-1,y),(x+1,y),(x,y+(-1 if (x+y)%2 else 1))):
                    if v not in path[-(memory+1):]:
                        visit(path+(v,), depth+1)

            visit(((0,0),), 0)
            for depth in range(1,horizon+1):
                nxt = [0]*len(rows)
                for count,children in zip(counts,rows):
                    for child in children:
                        nxt[child] += count
                counts = nxt
                self.assertEqual(sum(counts),expected[depth])

    def test_edge_inequalities(self):
        upper_certificate(suffix_graph(5),Q(391,50),230,10**6)
        with self.assertRaises(ArithmeticError):
            upper_certificate(suffix_graph(5),Q(389,50),10,10**6)
