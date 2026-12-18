"""Exact constants for the all-height cylinder estimate in rate.md."""
from fractions import Fraction as F
from math import comb

from winding import B, GAIN, W, check_constants

MIN_HEIGHT = 28
LOWER = F(1108, 10000)
UPPER = F(15353, 100000)


def check_rate():
    check_constants()

    def require(condition):
        if not condition:
            raise ArithmeticError("cylinder rate certificate failed")

    h = MIN_HEIGHT
    tol = F(1, 1000)
    require(0 < LOWER < UPPER < F(1, 2))

    # Lower estimate from monotone cycles with runs of length 1, 3 or 5.
    w = F(231, 1000)
    require((1-w)**2 > F(8, 5)**2*w and w < F(1, 2))
    z = w*w*F(32, 35)**4
    norm = 1+z+z*z
    variance = (1+9*z+25*z*z)/norm
    require(2*w*w*norm >= LOWER)
    require((2*variance-1)*F(78, 100)**2 <= 1)
    pair = 2*B**2*(1+B**2+B**4)
    require(pair**2/LOWER < F(1, 2))
    require(F(78, 100)/(1+F(1, 2)**(2*h))**2
            - 32*h*(pair**2/LOWER)**h >= F(77, 100))

    # Upper estimate from the two vertical directions and horizontal runs.
    horizontal = B/GAIN
    a = 2*B*B/(1-horizontal**2)
    e = a*horizontal
    d = 1+a*a-e*e
    require(0 < horizontal < 1 and 0 < a+e < 1 and d > 2*a)
    # Enclose the small root of a*u^2-d*u+a=0.
    lo, hi = F(225413, 10**6), F(225414, 10**6)
    require(0 < lo < hi < 1 and a*lo*lo-d*lo+a > 0 > a*hi*hi-d*hi+a)
    require((W*GAIN/B)**2 * hi <= UPPER)
    require((1-a*lo)**2 <= F(1006, 1000)**2*(d*d-4*a*a))
    tail = (2*B)**8/UPPER
    require(tail < F(1, 2))
    require(F(1006, 1000)/(1-hi**(2*h))
            + (h+1)*tail**h*B/(1-2*B) < F(101, 100))
    require(64*h*F(101, 100)*UPPER**h < tol)

    # Both finite-size remainders, scaled by H.
    for ratio in (F(1, 2**64)/LOWER, F(1, 16)/UPPER):
        require(ratio < F(1, 2) and (h+1)*ratio**h < tol)
    require(F(77, 200) - tol > F(38, 100))
    require(F(101, 200)/(1-tol) + 2*tol < F(51, 100))


def excess(h):
    if h < MIN_HEIGHT or h % 2:
        raise ValueError("expected even height at least 28")
    central = F(comb(h, h//2), 2**h)
    return F(38, 100)*central*LOWER**h, F(51, 100)*central*UPPER**h


if __name__ == "__main__":
    check_rate()
    print("Two-sided cylinder rate constants verified for all even H >= 28")
