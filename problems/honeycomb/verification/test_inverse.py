"""Independent checks for inverse activities, reversion, and cycle states."""
from fractions import Fraction as Q
import unittest

from cycles import cycle_graph, exclude_bound, quotient
from support import check_lower, suffix_graph, upper_certificate
from verification.revert import (
    MODULUS, bounded_monic, collect, moments, multiply, recover,
)


def hexagon(order):
    # For one six-cycle all marginals are equal by symmetry.
    # Z=1+6z+9z^2+2z^3.  Solve z(1+3z+z^2)=p Z by substitution.
    z = [0]*(order+1)
    for _ in range(order):
        z2 = multiply(z,z)[:order+1]
        z3 = multiply(z2,z)[:order+1]
        z = [0]+[(k==1)+6*z[k-1]+9*z2[k-1]+2*z3[k-1]-3*z2[k]-z3[k]
                 for k in range(1,order+1)]
    c = multiply(z[1:],[1,-4,4])[:order]
    c[0] -= 1
    c[1] += 1
    return c


class Inverse(unittest.TestCase):
    def test_hexagon(self):
        self.assertEqual(hexagon(6),[0,0,0,0,0,-1])

    def test_reversion(self):
        # With no correction recover returns on the infinite cubic tree.
        # The descendant series is Catalan with two forward directions.
        branch = [1]
        tree = [1]
        for k in range(1,20):
            tree.append(3*sum(branch[j]*tree[k-1-j] for j in range(k)))
            branch.append(2*sum(branch[j]*branch[k-1-j] for j in range(k)))
        self.assertEqual(recover(moments([0]*19)),tree)

    def test_recovery(self):
        for k in range(1,59):
            poly,bound = bounded_monic(k)
            self.assertEqual((len(poly),poly[-1]),(k+1,1))
            self.assertEqual(bound,1 << (k+k.bit_count()))
        for x in (0,1,4,8):
            exact = [x**k for k in range(59)]
            self.assertEqual(recover([a%MODULUS for a in exact]),exact)
        with self.assertRaises(ArithmeticError):
            recover([1]+[0]*59)

    def test_language(self):
        # Merge disjoint copies before refinement. Numeric labels alone
        # depend on encounter order and cannot compare separate quotients.
        for limit in range(6,19,2):
            rows = cycle_graph(limit)
            offset = len(rows)
            suffixes = suffix_graph(limit-1)
            _,labels = quotient(rows+[[j+offset for j in row] for row in suffixes])
            self.assertEqual(labels[0],labels[offset])

    def test_lower_obstruction(self):
        # The one-edge tree has squared radius exactly one.
        rows = [[1],[]]
        exclude_bound(rows,Q(9,10),1,100)
        with self.assertRaises(ArithmeticError):
            exclude_bound(rows,Q(1),5,100)
        with self.assertRaises(ValueError):
            exclude_bound([[1],[]],Q(1),0,100)

    def test_invalid_certificates_and_input(self):
        with self.assertRaises(ValueError):
            upper_certificate([[1],[1,1,1],[]],Q(1),1,100)
        with self.assertRaises(ValueError):
            upper_certificate([[1],[]],Q(1),0,100)
        with self.assertRaises(ArithmeticError):
            check_lower([1,0,0,0,0])
        with self.assertRaises(ValueError):
            collect(iter(()),6)
        with self.assertRaises(ValueError):
            collect(iter(["not a series"]),6)


if __name__ == "__main__":
    # Inspect the actual C++ stream. Two edges of each axis lie on C6.
    # The shifted 2x3 box is a tree. Skip the 1xn and 2x1, 2x2 boxes.
    import sys
    order = int(sys.argv[1])
    for _ in range((order//2+3)*6):
        next(sys.stdin)
    cycle = [2*c%MODULUS for c in hexagon(order)]
    for expected in [cycle]*3+[[0]*order]*3:
        if list(map(int,next(sys.stdin).split()))!=expected:
            raise ArithmeticError("finite hexagon or tree correction mismatch")
