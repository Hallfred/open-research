"""Total variation from two Poisson laws on the finite crossover torus.

Run beside crossover.py and loop_counts.py with Python 3.10 or later.
All bounds use integer or rational arithmetic.
"""
from fractions import Fraction
from math import ceil, factorial, floor

if __package__:
    from .crossover import H, N, SCALE, _generating_bounds
else:
    from crossover import H, N, SCALE, _generating_bounds


def _probabilities(evaluate):
    # Retain coefficients through degree k of the degree-m interpolation
    # of the truncated generating function at z = 0, h, ..., m*h.
    k, m, h = 22, 36, Fraction(1, 1 << 20)
    low = [Fraction(0)]*(k+1)
    high = [Fraction(0)]*(k+1)
    for j in range(m+1):
        a, b = evaluate(j*h)
        # Discarded terms have mass at most (j*h)^(m+1) at this node.
        yl, yh = Fraction(a, SCALE)-(j*h)**(m+1), Fraction(b, SCALE)
        # Numerator of L_j(x) = product_{l!=j} (x-l)/(j-l), x = z/h.
        poly = [1]
        for l in range(m+1):
            if j != l:
                poly = [u-l*v for u, v in zip([0]+poly, poly+[0])]
        den = (-1)**(m-j)*factorial(j)*factorial(m-j)
        for i in range(k+1):
            weight = Fraction(poly[i], den)/h**i
            low[i] += min(weight*yl, weight*yh)
            high[i] += max(weight*yl, weight*yh)
    return list(zip(low, high))


def _mean(evaluate):
    h = Fraction(1, 1 << 100)
    a, b = evaluate(1-h)
    low = (1-Fraction(b, SCALE))/h
    high = (1-Fraction(a, SCALE))/h + h*(N//2)**2
    unit = 10**20
    return Fraction(floor(low*unit), unit), Fraction(ceil(high*unit), unit)


def _exp_minus(x, terms):
    return sum((-x)**j/factorial(j) for j in range(terms))


def _distance(p, mean):
    a, b = mean
    if not 0 <= a <= b <= 2:
        raise ArithmeticError("Poisson parameter outside the checked range")
    # The exponential series has decreasing terms past index two.
    exp_low, exp_high = _exp_minus(b, 82), _exp_minus(a, 81)
    low = high = Fraction(0)
    for i, (l, u) in enumerate(p):
        if not 0 <= l <= u <= 1:
            raise ArithmeticError("Insufficient coefficient precision")
        qlow = exp_low*a**i/factorial(i)
        qhigh = exp_high*b**i/factorial(i)
        low += max(0, l-qhigh)
        high += max(0, u-qlow)
    # TV is the sum of positive mass discrepancies. Beyond the computed
    # prefix the total positive discrepancy is bounded by the actual tail.
    tail = 1-sum(l for l, _ in p)
    if not 0 <= tail <= Fraction(1, 10**15):
        raise ArithmeticError("Insufficient tail bound")
    return low, high+tail


def check():
    evaluate = _generating_bounds()
    p = _probabilities(evaluate)
    unit = 10**16
    print(f"H={H} N={N}")
    print("Upper bound on P(W>=23) in units of 1e-20:",
          ceil((1-sum(l for l, _ in p))*10**20))
    for name, mu in [("2", (Fraction(2), Fraction(2))),
                     ("E[W]", _mean(evaluate))]:
        a, b = _distance(p, mu)
        if not 0 <= b-a < Fraction(1, unit):
            raise ArithmeticError("Insufficient TV precision")
        lo, hi = floor(a*unit), ceil(b*unit)
        print(f"TV to Poisson({name}) in [0.{lo:016d}, 0.{hi:016d}]")


if __name__ == "__main__":
    check()
