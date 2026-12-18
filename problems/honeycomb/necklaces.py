"""Replay the rotation quotient and fixed convex bounds. See necklaces.md."""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

from cylinders import certificate, log_bounds

GRID = 10**34
PLACES = 30


def radii(line, h):
    k, rows, i, m, j, n, a, b, c, d = map(int, line.split())
    r = h // 2
    if (h != k or h % 2 or not 4 <= h <= 28 or
            rows*r != sum(1 << gcd(s, r) for s in range(r)) or
            not 0 <= i <= r or not 0 <= j <= r or
            min(m, n, a, b, c, d) <= 0 or a*d > b*c):
        raise ValueError("invalid quotient certificate")
    lower = Q(a << (i+j), b)
    upper = Q(c << (i+j), d) * Q(m+1, m) * Q(n+1, n)
    return lower, upper


def pressure(interval):
    lo, hi = interval
    return (Q((GRID * log_bounds(lo)[0]) // 1, GRID),
            Q(-((-GRID * log_bounds(hi)[1]) // 1), GRID))


def data():
    lines = Path(__file__).with_name("necklace-ratios.txt").read_text().splitlines()
    return {h: pressure(radii(line, h))
            for h, line in zip(range(4, 29, 2), lines, strict=True)}


def error(h):
    return Q(2, 4**h)


def bounds(p, h, k):
    if k < 0 or h < 6 or h % 2:
        raise ValueError("invalid height or increment")
    lo, hi = p[h]
    slope = lo - p[h-2][1]
    return ((lo + k*slope - error(h+2*k)) / (h+2*k), hi/h)


def width_budget(p, h):
    # Range of the ideal two-height width, then actual unrounded bound.
    a, b = p[h-2]
    c, d = p[h]
    return (a/2 - (Q(1, 2)-Q(1, h))*d, b/2 - (Q(1, 2)-Q(1, h))*c,
            d/h - (c-b)/2)


def check_extremes(p, h, k):
    """Exhibit extensions achieving each endpoint in the stated relaxation."""
    for side, entropy in enumerate(bounds(p, h, k)):
        q = {j: p[j][1] for j in range(4, h, 2)}
        q[h] = p[h][side]
        slope = q[h] - q[h-2]
        if slope >= 2*entropy:
            raise ValueError("expected strict slope slack")
        # A line of slope 'slope' eventually falls below the bulk line.
        j = h
        while q[j] > j*entropy:
            if j >= h+2*(k+1):
                raise ValueError("extension did not reach bulk line by step k+1")
            j += 2
            q[j] = max(j*entropy, q[j-2]+slope)
        for t in range(4, j+1, 2):
            if not 0 <= q[t] - t*entropy <= error(t):
                raise ValueError("outside finite-height envelope")
            if t >= 6 and q[t] - q[t-2] > 2*entropy:
                raise ValueError("excess increases")
            if t >= 8 and q[t] + q[t-4] < 2*q[t-2]:
                raise ValueError("convexity failure")


def display(interval):
    a, b = interval
    if not 0 < a <= b < 1:
        raise ValueError("invalid entropy interval")
    scale = 10**PLACES
    lo, hi = (a*scale)//1, -((-b*scale)//1)
    return f"[0.{lo:0{PLACES}d}, 0.{hi:0{PLACES}d}]"


if __name__ == "__main__":
    old = {h: pressure(q) for h, q in certificate().items()}
    low, high, actual = width_budget(old, 24)
    if not 0 < low <= high <= actual or (actual-low)*100000 >= 16*actual:
        raise ArithmeticError("height-gap diagnosis failed")
    print("22,24  ideal width in units of 10^-30:",
          low * 10**30 // 1, -((-high * 10**30) // 1))
    p = data()
    for h, k in ((24, 6), (26, 6), (28, 7)):
        check_extremes(p, h, k)
        plain = (p[h][0]-p[h-2][1])/2, p[h][1]/h
        print(f"{h-2},{h}  direct  {display(plain)}")
        print(f"{h-2},{h}  H={h+2*k}    {display(bounds(p, h, k))}")
