"""Exact checks of the stationary estimates on the pinned path."""
from fractions import Fraction as Q
import unittest


def solve(rows):
    """Small dense rational system with an augmented right-hand side."""
    n = len(rows)
    for col in range(n):
        pivot = next(i for i in range(col, n) if rows[i][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        diag = rows[col][col]
        rows[col] = [x/diag for x in rows[col]]
        for i in range(n):
            if i != col and rows[i][col]:
                c = rows[i][col]
                rows[i] = [x-c*y for x, y in zip(rows[i], rows[col], strict=True)]
    return [row[-1] for row in rows]


def harmonic(n, a, b, gl, gr):
    """Stationary covariance in q,p coordinates from the Lyapunov equation."""
    m = 2*n
    drift = [[0]*m for _ in range(m)]
    noise = [0]*m
    for i in range(n):
        drift[i][n+i] = 1
        drift[n+i][i] = -3
        for k in (i-1, i+1):
            if 0 <= k < n:
                drift[n+i][k] = 1
    drift[n][n], drift[-1][-1] = -gl, -gr
    noise[n], noise[-1] = 2*gl*a, 2*gr*b
    index = {(i, j): 0 for i in range(m) for j in range(i, m)}
    for d, pair in enumerate(index):
        index[pair] = d

    def k(i, j):
        return index[min(i, j), max(i, j)]

    rows = []
    for i, j in index:
        row = [Q(0)]*(len(index)+1)
        for l in range(m):
            row[k(l, j)] += drift[i][l]
            row[k(i, l)] += drift[j][l]
        row[-1] = Q(-noise[i] if i == j else 0)
        rows.append(row)
    c = solve(rows)
    return [[c[k(i, j)] for j in range(m)] for i in range(m)]


def two_site_floor(temp, gl, gr):
    g, r0 = gl+gr, 1/gl+1/gr
    y = temp/(2+Q(21, 8)*temp)
    d = 9*g/2 - 42*r0/5
    c = 36/g - 27*r0/5 - 9*g/8
    b = r0*(1+36*temp/5)+g*(3+3*temp/2)
    upper = b+d*(temp/2 if d > 0 else y)+max(0, c)*4*(temp-2*y)/3
    return (1+3*y)**2/upper


class Stationary(unittest.TestCase):
    def test_harmonic_control(self):
        # This independent covariance calculation also checks current direction.
        for gl, gr in [(Q(1), Q(1)), (Q(1, 2), Q(2)), (Q(5, 4), Q(3, 2))]:
            resistance = 1/gl + 1/gr + 3*(gl+gr)
            for n in range(2, 6):
                a, b = Q(7, 4), Q(5, 4)
                c = harmonic(n, a, b, gl, gr)
                current = gl*(a-c[n][n])
                self.assertEqual(current, gr*(c[-1][-1]-b))
                for i in range(n-1):
                    self.assertEqual(current, -(c[n+i][i+1]+c[n+i+1][i+1]
                                                -c[n+i][i]-c[n+i+1][i])/2)
                self.assertGreaterEqual(current/(a-b), 1/resistance)
                if n == 2:
                    self.assertEqual(current/(a-b), 1/resistance)

    def test_force_majorant(self):
        self.assertLess(Q(11, 15)**2, 12*Q(38, 585))
        k = Q(2)
        for _ in range(30):
            self.assertGreaterEqual(k, Q(8, 5))
            k = 1+k/(1+k)
        for y in (Q(0), Q(1, 100), Q(11, 90), Q(2), Q(7, 3)):
            gap = (Q(5, 13)+Q(17, 9)*y+y*y)*(Q(13, 5)+3*y)-(1+3*y)**2
            self.assertEqual(gap, y*(3*y*y-Q(11, 15)*y+Q(38, 585)))
            self.assertGreaterEqual(gap, 0)

    def test_quartic_two_site(self):
        def w(r):
            return r*r/2 + r**4/4

        for q1, q2 in [(Q(-1), Q(5, 3)), (Q(1, 2), Q(3, 4)), (Q(1), Q(1))]:
            y, z = q2-q1, q1+q2
            u = 2*w(q1)+2*w(q2)+w(y)
            self.assertEqual(u, y*y+z*z/2+(5*y**4+6*y*y*z*z+z**4)/16)
            self.assertEqual(6*(q2*q2-q1*q1), 6*y*z)
        for a in (Q(1), Q(3, 2), Q(2)):
            for gl, gr in ((Q(1, 2), Q(1, 2)), (Q(1), Q(1)), (Q(2), Q(2)),
                           (Q(1, 2), Q(2))):
                lower = two_site_floor(a, gl, gr)
                upper = 1/(1/gl+1/gr+(gl+gr)/(a+Q(5, 13)))
                self.assertLess(lower, upper)
                self.assertGreater(lower, Q(1, 100))

    def test_two_site_table(self):
        for temp, lower, upper in [
            (Q(1), Q(3721, 37592), Q(9, 31)),
            (Q(3, 2), Q(27889, 349220), Q(49, 150)),
            (Q(2), Q(2809, 42224), Q(31, 88)),
        ]:
            self.assertEqual(two_site_floor(temp, Q(1), Q(1)), lower)
            self.assertEqual(1/(2+2/(temp+Q(5, 13))), upper)

    def test_coefficient_constants(self):
        # Lower-bound coefficient envelope, checked here at small N.
        for n in range(2, 20):
            lhs = 2+3*5**n*(6000*n)**(3*n+1)*(84*n)**(5*n)
            self.assertLess(lhs, (10**4*n)**(10*n))


if __name__ == "__main__":
    unittest.main()
