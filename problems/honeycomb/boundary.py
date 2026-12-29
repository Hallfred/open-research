"""Finite rank-one thresholds from the project's existing cylinder brackets."""
from fractions import Fraction as Q

from cylinders import log_bounds
from necklaces import data

MIN_WIDTH = 1000
PAD = Q(1, 10**50)


def rates(pressures):
    """Bound F_N(j)/N directly, eliminating the unknown Perron root.

    For N >= 1000 and 2 <= j <= 14, |log T(2j,N)/N - p_(2j)|
    is at most 28 log(4) (3/4)^(N/2-1). Use a common rational pad.
    """
    if 56*Q(3, 4)**(MIN_WIDTH//2-1) >= PAD:
        raise ArithmeticError("locality allowance too small")
    w = {}
    for j in range(2, 15):
        lo, hi = pressures[2*j]
        if not 0 < lo <= hi:
            raise ValueError("invalid pressure interval")
        w[j] = lo-PAD, hi+PAD
    # Tr(M^14)/Tr(M^13) <= lambda_max <= Tr(M^14)^(1/14).
    lower = w[14][0] - w[13][1]
    upper = w[14][1] / 14
    if not 0 < lower <= upper:
        raise ArithmeticError("inconsistent Perron bounds")
    return {j: (max(Q(0), lo-j*upper), hi-j*lower)
            for j, (lo, hi) in w.items()}


def classify(width, tolerance, bounds):
    """Only return a depth when both sides of the crossing are certified."""
    if not isinstance(width, int) or width % 2 or width < MIN_WIDTH:
        raise ValueError("expected even width >= 1000")
    if not isinstance(tolerance, Q) or not 0 < tolerance < 1:
        raise ValueError("expected a rational tolerance in (0,1)")
    t_lo, t_hi = log_bounds(1/(1-tolerance**2))
    for j in sorted(bounds):
        lo, hi = bounds[j]
        if not 0 <= lo <= hi:
            raise ArithmeticError("invalid log mass interval")
        if width*hi <= t_lo:
            if j == 2 or width*bounds[j-1][0] > t_hi:
                return j
            return None
    return None


def cutoffs(bounds, tolerance=Q(1, 100)):
    """For each depth give the last certified success and first certified failure."""
    lo, hi = log_bounds(1/(1-tolerance**2))
    for j, (a, b) in sorted(bounds.items()):
        if a <= 0:
            continue
        fits = 2*(lo//(2*b))
        fails = 2*(hi//(2*a)+1)
        if fits >= MIN_WIDTH:
            yield j, fits, fails


if __name__ == "__main__":
    table = rates(data())
    print("N   minimum L at 1%, conditional on necklace-ratios.txt")
    for k in range(3, 22, 3):
        n = 10**k
        print(n, classify(n, Q(1, 100), table))
    print("L   success through N   failure from N")
    for item in cutoffs(table):
        print(*item)
