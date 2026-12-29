"""Paired positive vectors and signed degree-14 honeycomb trace tests."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path

from necklaces import radii

N = 128
C = Q(5817, 10000)
E = Q(4, N << N)
GRID = 10**56
H_LO = Q("0.58170036637956956596236307591342446927")
H_HI = Q("0.58170036637956956596236307591342472882")

# Ascending trial polynomials. The replay validates signs, spectral support
# and both resulting endpoints without trusting the coefficient search.
B = Q(185, 10000)
G = Q(200018759513705151977779110051, 200000000000000000000000000000)
GAP = [-8215866188534625231, 14952123654898134999509, -5509184705980413040555383,
       775087335165767333637442626, -46488131685915208499460152147, 10**30]
LOW = [6692053276743837, -53705481757917943090, 37459423374852351006429,
       -9243484728711855180247883, 1025279347103412228935004731,
       -52322317041329038296064810744, 10**30]
HIGH = [56743705361737413, -144591824878307767214, 70911917959028280007638,
        -13946455781787342266976113, 1307193974456788454840766530,
        -58383787322312529672446039670, 10**30]


def decode(digits):
    """Eight unreduced base-2^32 digits, most significant first."""
    if len(digits) != 8 or any(not 0 <= x < (1 << 60) for x in digits):
        raise ValueError("invalid dot-product encoding")
    return sum(x << (32*(7-j)) for j, x in enumerate(digits))


def paired(line, h):
    """Inputs come from the C++ replay of the full witness."""
    fields = line.split()
    if len(fields) != 34:
        raise ValueError("expected ten ratio fields and three accumulators")
    lo, hi = radii(" ".join(fields[:10]), h)
    sums = list(map(int, fields[10:]))
    den, a, b = (decode(sums[i:i+8]) for i in (0, 8, 16))
    if den <= 0:
        raise ValueError("nonpositive denominator")
    average = Q(a+(b << 57), den)
    if not lo <= average <= hi:
        raise ArithmeticError("average outside component envelope")
    k = (2 << h)*(hi-lo)/lo
    if k >= 1:
        raise ArithmeticError("insufficient contraction")
    radius = (hi-lo)*k/(1-k)
    if average <= radius:
        raise ArithmeticError("nonpositive radius endpoint")
    return average-radius, average+radius


def outward(a, b):
    if not 0 < a <= b:
        raise ArithmeticError("invalid positive interval")
    return Q((a*GRID)//1, GRID), Q(-((-b*GRID)//1), GRID)


def exp_bounds(x):
    """Positive Taylor series on [0,1], then five squarings."""
    if not 0 <= x <= 32:
        raise ValueError("argument out of range")
    y = x/32
    total = term = Q(1)
    for j in range(1, 55):
        term *= y/j
        total += term
    a, b = outward(total, total+term*y/(55-y))
    return outward(a**32, b**32)


def ladder(n):
    """Exact trace #1, counting the periodic ladder with n columns."""
    if n < 4 or n % 2:
        raise ValueError("invalid width")
    def product(a, b):
        return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]
    c = [[2, 1, 1, 1], [1, 0, 1, 0], [1, 1, 0, 0], [1, 0, 0, 0]]
    power = [[int(i == j) for j in range(4)] for i in range(4)]
    while n:
        if n % 2:
            power = product(c, power)
        c = product(c, c)
        n //= 2
    return sum(power[i][i] for i in range(4))


def traces(records):
    a, b = exp_bounds(2*C)
    t = ladder(N)
    s = {1: outward(t/b**N, t/a**N)}
    for r, line in zip(range(2, 15), records, strict=True):
        lo, hi = outward(*paired(line, 2*r))
        a, b = exp_bounds(2*r*C)
        delta = 4*r*N*E
        if not 0 < delta < 1:
            raise ArithmeticError("locality allowance too large")
        s[r] = outward((lo/b)**N*(1-delta), (hi/a)**N*(1+delta))
    return s


def positive_shift(q, origin):
    for j in range(len(q)):
        if sum(comb(i, j)*q[i]*origin**(i-j) for i in range(j, len(q))) <= 0:
            raise ArithmeticError("trial polynomial sign")


def value(q, x):
    return sum(a*x**k for k, a in enumerate(q))


def trace_form(s, q, factors, upper):
    """Bound the trace of q^2 times the supplied sparse polynomial."""
    total = 0
    for i, a in enumerate(q):
        for j, b in enumerate(q):
            for k, c in factors:
                coeff = a*b*c
                total += coeff*s[i+j+k][int((coeff > 0) == upper)]
    return total


def check(s, left=H_LO, right=H_HI):
    if not C < left < right < 1:
        raise ArithmeticError("invalid endpoints")
    floor = s[14][0]/s[13][1]
    coarse = Q(1, 25)
    if not (1 < floor and 0 <= s[14][1]-floor**14 < coarse**14
            and 0 < B < coarse < G/2):
        raise ArithmeticError("initial spectral separation")
    positive_shift(GAP, B)
    gap = trace_form(s, GAP, [(4, 1), (3, -2*G), (2, G*G)], True)
    if not 0 < gap < (B*(G-B)*value(GAP, B))**2:
        raise ArithmeticError("complementary eigenvalue may exceed cutoff")
    positive_shift(LOW, 1)
    positive_shift(HIGH, 1)
    lo = trace_form(s, LOW, [(2, 1), (1, -B)], False)
    hi = trace_form(s, HIGH, [(2, 1)], True)
    x = exp_bounds(2*N*(left+E-C))[1]
    y = exp_bounds(2*N*(right-E-C))[0]
    if not 1 < x < y:
        raise ArithmeticError("invalid trial bracket")
    if lo <= x*(x-B)*value(LOW, x)**2:
        raise ArithmeticError("lower endpoint not certified")
    if hi >= y*y*value(HIGH, y)**2:
        raise ArithmeticError("upper endpoint not certified")
    return left, right


if __name__ == "__main__":
    records = Path(__file__).with_name("paired-ratios.txt").read_text().splitlines()
    left, right = check(traces(records))
    print("height 2 through 28, paired column witnesses")
    print(f"[0.{int(left*10**38):038d}, 0.{int(right*10**38):038d}]")
    print("width in units of 10^-38:", (right-left)*10**38)
