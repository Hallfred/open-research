"""Exact winding bounds on height 28. See winding.md."""
from fractions import Fraction as F
from math import comb

from cylinders import log_bounds
from necklaces import data, display

H, N, LIMIT = 28, 1024, 192
A = F(1432, 1000)
W, B, GAIN = F(2641, 10000), F(3172, 10000), F(9912, 10000)


def check_constants():
    def require(ok):
        if not ok:
            raise ArithmeticError("invalid winding estimate")

    require(N > 3*LIMIT and LIMIT >= 2*H and H == 28 and N % 2 == 0)
    # Lambda solves x^2 = A x + 1. The smaller root squared is w.
    require(0 < W < B < F(1, 2) and (1-W)**2 < A*A*W)
    pl, pu = F(58216, 100000), F(58217, 100000)
    p2 = A*A/(A*A+4)
    require(pl**2 < p2*((1-W**(2*H))/(1+W**(2*H)))**2 and p2 < pu**2)
    q = F(3, 4) - F(9, 56)*pl
    require(1-2*pl/3 <= q and F(3, 5) <= q)
    require(1+1/(1+2*q) >= A)
    improved = F(1443, 1000)
    require(1+1/(1+q+F(3, 5)) >= improved)
    require(all(k+1 >= A**k for k in range(4)))
    lo = lambda x: log_bounds(x)[0]
    hi = lambda x: log_bounds(x)[1]
    require(2*lo(F(3, 2)/A) >= pu*hi(F(9, 8)))
    require(2*pl*lo(improved/A) >= hi(1/GAIN))
    require(2*pu*hi(A) - pl**2*lo(2) <= lo(B/W))


def returns(limit):
    """First step upward, no immediate reversals, lifted column zero."""
    prev, curr = {}, {(0, 1): 1}
    for length in range(2, limit+1):
        nxt = {}
        for (x, y), count in curr.items():
            for v in ((x-1, y), (x+1, y), (x, y+1-2*((x+y) % 2))):
                nxt[v] = nxt.get(v, 0) + count
        if length == 2:
            del nxt[0, 0]
        else:
            for v, count in prev.items():
                nxt[v] -= 2*count
        prev, curr = curr, nxt
        if length % 2 == 0:
            yield length, [curr.get((0, y), 0) for y in range(length//2+1)]


def monotone(h, t):
    """H odd-length horizontal runs, total length H+2t, net zero."""
    result = 0
    for j in range(t+1):
        positive = h//2 + t - 2*j
        negative = h - positive
        if positive > 0 and negative > 0:
            result += (comb(h, positive) * comb(j+positive-1, j)
                       * comb(t-j+negative-1, t-j))
    return result


def upper_probability():
    # Each term bounds Z(G-C)^2/Z(G)^2, summed over rooted paths.
    total = 0
    for length, row in returns(LIMIT):
        if length < 2*H:
            continue
        t = length//2-H
        paths = sum(row[H::2*H])
        straight = monotone(H, t)
        if not 0 <= straight <= paths:
            raise ArithmeticError("inconsistent walk counts")
        base = W**length
        maximum = W**(2*H)*B**(2*t)
        fraction = min(F(max(0, t-1), H-1), 1)
        average = base + fraction*(maximum-base)
        total += GAIN**max(0, 2*H-2*t) * (
            (paths-straight)*maximum + straight*average)
    # Long cycles use at most 2^(length-1) continuations and B^length.
    total += (2*B)**(LIMIT+1)/(2*(1-2*B))
    return N*total


def lower_probability():
    # Shortest cycles have no chords and distinct outside contacts.
    count = N*comb(H, H//2)//2
    a = F(8, 5)
    z0, z1 = F(2), a
    for _ in range(2, 2*H+1):
        z0, z1 = z1, a*z1+z0
    return count*2/z1**2 - comb(count, 2)*4*B**(4*H)


def corrections():
    check_constants()
    lo, hi = lower_probability(), upper_probability()
    if not 0 < lo < hi < 1:
        raise ArithmeticError("invalid probability bounds")
    seam = F(4, N*2**N)
    lifted = F(2, 2*H*4**(2*H))
    return lo/(2*H*N) - seam, hi/((1-hi)*2*H*N) + seam + lifted


def enclosure():
    low, high = corrections()
    l, u = data()[H]
    return l/H-high, u/H-low


if __name__ == "__main__":
    print("Height 28 winding interval", display(enclosure()))
