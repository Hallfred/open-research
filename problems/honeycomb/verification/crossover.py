"""Rational enclosures of winding probabilities on the 4 by 18830 torus.

Run with Python 3.10+ from the directory containing loop_counts.py.
See ../loop-counts.md for the corrections for a horizontal winding
and for the trace bound. No estimated pressure or bulk entropy is an input.
"""
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, factorial

if __package__:
    from .loop_counts import H, _step
else:
    from loop_counts import H, _step

N = 18_830
SCALE = 1 << 540


def _links(stubs):
    """All partial pairings of single incoming edges with a parity on each pair."""
    if not stubs:
        yield ()
        return
    first, *rest = stubs
    yield from _links(rest)
    for i, partner in enumerate(rest):
        for tail in _links(rest[:i]+rest[i+1:]):
            for bit in (0, 1):
                yield ((first, partner, bit),) + tail


_STATES = [(seam, links) for seam in product(range(3), repeat=H)
           for links in _links([j+H for j, x in enumerate(seam) if x == 1])]
_INDEX = {s: i for i, s in enumerate(_STATES)}


@cache
def _edges(phase):
    # The periodic carry equals the parity of the number of single stubs.
    # Nothing is connected to a special starting seam in this transfer.
    return [[(_INDEX[end], odd, count << ((state[0].count(1) % 2)*bit))
             for end, odd, count, bit in _step(phase, state)] for state in _STATES]


def _apply(matrix, v):
    return [sum(weight*v[j] for j, weight in row) for row in matrix]


def _row_bounds(z):
    """Return the extremal ratios of B(z)v/v, for B a two-column transfer."""
    if not 0 <= z <= 1:
        raise ValueError("Tilt outside [0,1]")
    # At most H/2 new cycles close at one boundary. Multiply one column by d^2.
    num, den = z.numerator, z.denominator
    weights = [num**i * den**(2-i) for i in range(3)]
    a, b = [[[(j, c*weights[i]) for j, i, c in row] for row in _edges(phase)]
            for phase in range(2)]

    def apply(v):
        return _apply(a, _apply(b, v))

    v = [1]*len(_STATES)
    for _ in range(120):
        w = apply(v)
        shift = max(0, max(w).bit_length()-570)
        v = [x >> shift for x in w]
    # Only this final exact check matters. No power method convergence assumed.
    if min(v) <= 0:
        raise ArithmeticError("Need a strictly positive test vector")
    w = apply(v)
    empty = apply([1]+[0]*(len(v)-1))
    if not all(8*e*v[0] >= y > 0 for e, y in zip(empty, w)):
        raise ArithmeticError("Empty-state minorization below 1/8")
    bounds = [Fraction(y, x*den**4) for x, y in zip(v, w)]
    return min(bounds), max(bounds)


def _power(x, k, up):
    """Enclose SCALE*x**k by directed integer arithmetic."""
    def divide(a, b):
        return (a+b-1)//b if up else a//b
    base = divide(SCALE*x.numerator, x.denominator)
    result = SCALE
    while k:
        if k % 2:
            result = divide(result*base, SCALE)
        base = divide(base*base, SCALE)
        k //= 2
    return result


def _generating_bounds():
    k = N//2
    size = len(_STATES)
    if H != 4 or N % 2 or _STATES[0] != ((0,)*H, ()):
        raise ValueError("Unexpected torus dimensions or empty state")
    if 15*H*N*size*4**N*SCALE > 5**N:
        raise ArithmeticError("Horizontal winding correction too large")
    if size*7**k*SCALE > 8**k:
        raise ArithmeticError("Mixing correction too large")
    m, M = _row_bounds(Fraction(1))

    def evaluate(z):
        if z == 1:
            return SCALE, SCALE
        lo, hi = _row_bounds(z)
        if not 0 < lo <= hi <= m:
            raise ArithmeticError("Expected a resolving tilt below one")
        # In units of 1/SCALE allow four for the trace ratio and four for
        # the exceptional horizontal winding configurations.
        return _power(lo/M, k, False)-8, _power(hi/m, k, True)+8
    return evaluate


def _difference(values):
    k = len(values)-1
    low = high = 0
    for j, (a, b) in enumerate(values):
        c = comb(k, j)*(-1)**(k-j)
        low += min(c*a, c*b)
        high += max(c*a, c*b)
    return Fraction(low, SCALE), Fraction(high, SCALE)


def enclosures():
    """Map each statistic to a pair of inclusive rational endpoints."""
    evaluate = _generating_bounds()
    h = Fraction(1, 1 << 100)
    values = [evaluate(1-i*h) for i in range(3)]
    result = {}
    for k in (1, 2):
        # Backward differences divide out a factor h^k and average F^(k)
        # over points within k*h of one. W cannot exceed N/2.
        a, b = _difference(values[k::-1])
        error = k*h*(N//2)**(k+1)
        result[f"factorial moment {k}"] = (a/h**k, b/h**k+error)
    h = Fraction(1, 1 << 64)
    values = []
    for k in range(8):
        # For j <= k, the sum of terms of degree > k at j*h is at most
        # (k*h)^(k+1). Lower degrees vanish in this difference.
        values.append(evaluate(k*h))
        a, b = _difference(values)
        error = (2**k)*(k*h)**(k+1)
        denom = factorial(k)*h**k
        result[f"P(W={k})"] = ((a-error)/denom, (b+error)/denom)
    return result


def check():
    unit = 10**12
    print(f"H={H} N={N} states={len(_STATES)}")
    for key, (lo, hi) in enclosures().items():
        if not 0 <= hi-lo < Fraction(1, unit):
            raise ArithmeticError(f"Insufficient resolution for {key}")
        a = (lo*unit).__floor__()
        b = (hi*unit).__ceil__()
        print(f"{key:<20} [{a//unit}.{a%unit:012d}, {b//unit}.{b%unit:012d}]")


if __name__ == "__main__":
    check()
