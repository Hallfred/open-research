"""Honeycomb entropy by polynomial tests on positive torus traces."""
from fractions import Fraction as Q
from math import comb
import json

import numpy as np


def layout(r):
    """Three gather maps. Fixed words are represented by their least rotation."""
    n = 1 << r
    mask = n - 1
    words = np.arange(n, dtype=np.int32)
    rotations = np.array([((words << i) | (words >> (r-i))) & mask for i in range(r)])
    shifts = rotations.argmin(axis=0)
    least = rotations[shifts, words]
    reps, rank = np.unique(least, return_inverse=True)
    base = n * rank.astype(np.int32)

    def entry(fixed, varying):
        return base[fixed] + rotations[shifts[fixed], varying]

    # Row coordinate changes (y,x) -> (x,y) -> (x xor y,x) -> (y,x).
    # Complement the horizontal output bits after each subset sum.
    maps = np.empty((3, len(reps), n), dtype=np.int32)
    for row, w in enumerate(reps):
        maps[0, row] = entry(words, mask ^ w)
        maps[1, row] = entry(words, mask ^ w ^ words)
        ry = rotations[1, w]
        maps[2, row] = entry(ry ^ words, ry)
    return reps, maps.reshape(3, -1)


BITS = 48
MASK = (1 << BITS)-1


def column(v, r, reps, maps):
    """One exact rotated column, in four unsigned integer planes."""
    for stage, indices in enumerate(maps):
        for i in range(r):
            step = 1 << i
            if stage < 2:
                t = v.reshape(4, -1, 2, step)
                t[:, :, 1] += t[:, :, 0]
            else:
                t = v.reshape(4, len(reps), -1, 2, step)
                free = (reps & step) == 0
                t[:, free, :, 0] += t[:, free, :, 1]
        for j in (0, 1, 2):
            v[j+1] += v[j] >> BITS
            v[j] &= MASK
        if int(v[3].max()) > MASK:
            raise ArithmeticError("four limbs exceeded")
        v = np.take(v, indices, axis=1)
    return v


def integers(v):
    # Convert in small batches, promoting each limb before shifting.
    for i in range(0, v.shape[1], 8192):
        for a, b, c, d in zip(*v[:, i:i+8192].tolist()):
            yield a + (b << BITS) + (c << (2*BITS)) + (d << (3*BITS))


def ratios(r):
    if not 2 <= r <= 13:
        raise ValueError("unsupported half height")
    reps, maps = layout(r)
    v = np.zeros((4, maps.shape[1]), dtype=np.uint64)
    v[3] = 1 << 15
    for _ in range(54):
        v = column(v, r, reps, maps)
        shift = int(v[3].max()).bit_length()-16
        if not 0 <= shift < BITS:
            raise ArithmeticError("invalid shift")
        for j in (0, 1, 2):
            v[j] = (v[j] >> shift) + ((v[j+1] & ((1 << shift)-1)) << (BITS-shift))
        v[3] >>= shift
    image = column(v.copy(), r, reps, maps)
    lo = hi = Q(1)
    for i, (x, y) in enumerate(zip(integers(v), integers(image), strict=True)):
        if x <= 0 or y <= 0:
            raise ArithmeticError("nonpositive entry")
        if i == 0 or y*lo.denominator < x*lo.numerator:
            lo = Q(y, x)
        if i == 0 or y*hi.denominator > x*hi.numerator:
            hi = Q(y, x)
    return lo, hi


N = 640
CENTER = Q(5817, 10000)
ERROR = 2*Q(3, 4)**(N//2-1)
GRID = 10**50


def log_unit(x):
    if not 1 <= x <= 2:
        raise ValueError("expected a number in [1, 2]")
    t = Q(x-1, x+1)
    power = t
    total = 0
    for j in range(1, 110, 2):
        total += 2*power/j
        power *= t*t
    return total, total + 2*power/(111*(1-t*t))


def log_bounds(x):
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if k >= 0 and x < (1 << k):
        k -= 1
    if k < 0:
        raise ValueError("small transfer ratio")
    a, b = log_unit(x/(1 << k))
    c, d = log_unit(Q(2))
    return a+k*c, b+k*d


def exp_bounds(x):
    if not 0 <= x <= 1:
        raise ValueError("exponential outside [0, 1]")
    total = term = Q(1)
    for j in range(1, 51):
        term *= x/j
        total += term
    return total, total + term*x/(51-x)


def traces(r, bounds):
    """Enclose the r-th power sum after scaling the row Gram matrix."""
    lower, upper = bounds
    a = N*(log_bounds(lower)[0] - 2*r*(CENTER+ERROR))
    b = N*(log_bounds(upper)[1] - 2*r*(CENTER-ERROR))
    lo = exp_bounds(Q((a*GRID)//1, GRID))[0]
    hi = exp_bounds(Q(-((-b*GRID)//1), GRID))[1]
    return Q((lo*GRID)//1, GRID), Q(-((-hi*GRID)//1), GRID)


def polynomial(q, cutoff):
    """Ascending coefficients of x^k q(x)^2 with optional factor (x-cutoff)."""
    if any(sum(comb(i, j)*q[i] for i in range(j, len(q))) <= 0
           for j in range(len(q))):
        raise ArithmeticError("q(1+t) must have positive coefficients")
    p = [0]*(2*len(q)-1)
    for i, a in enumerate(q):
        for j, b in enumerate(q):
            p[i+j] += a*b
    if cutoff:
        p = [a-cutoff*b for a, b in zip([0]+p, p+[0])]
    return [0]*(14-len(p)) + p


def root(s, q, cutoff):
    """Bound the leading normalized eigenvalue from below if cutoff is positive."""
    p = polynomial(q, cutoff)
    lower = cutoff > 0
    # Minimize the signed trace for a lower bound, maximize otherwise.
    target = 0
    for j, a in enumerate(p):
        if a:
            left, right = s[j]
            target += a * (left if (a > 0) == lower else right)

    def value(x):
        total = 0
        for a in reversed(p):
            total = total*x+a
        return total

    lo, hi = Q(1), Q(2)
    if not value(lo) < target < value(hi):
        raise ArithmeticError("missing root bracket")
    for _ in range(144):
        mid = (lo+hi)/2
        if value(mid) < target:
            lo = mid
        else:
            hi = mid
    return lo if lower else hi


# Trial polynomials only. Their signs are checked in polynomial().
LOW = [-46944, 148829321, -57538349370, 8065645168705, -475297857859474, 10**16]
HIGH = [-409545, 353812956, -92968576415, 10462354258189, -530962113873416, 10**16]


def enclosure(s):
    floor = s[13][0]/s[12][1]
    upper = s[13][1]
    if not 1 < floor < upper < 2:
        raise ArithmeticError("leading eigenvalue outside initial range")
    for cutoff in (Q(1, 25), Q(3, 125)):
        if not 0 <= upper-floor**13 < cutoff**13:
            raise ArithmeticError("complementary spectrum cutoff failed")
        floor = max(floor, root(s, LOW, cutoff))
    ceiling = root(s, HIGH, 0)
    if not floor < ceiling:
        raise ArithmeticError("inverted bounds")
    lower = CENTER + log_unit(floor)[0]/(2*N) - ERROR
    upper = CENTER + log_unit(ceiling)[1]/(2*N) + ERROR
    scale = 10**36
    return Q((lower*scale)//1, scale), Q(-((-upper*scale)//1), scale)


if __name__ == "__main__":
    sums = {r: traces(r, ratios(r)) for r in range(2, 14)}
    print(json.dumps({"interval": [str(x) for x in enclosure(sums)]}))
