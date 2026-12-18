"""Unit-activity honeycomb entropy per vertex. See README.md for the proof."""
from fractions import Fraction
import json


def pair(v, a, b):
    """Transform two mask bits in place, with a and b their bit values (a < b)."""
    for base in range(0, len(v), 2*b):
        for block in range(base, base+b, 2*a):
            for i in range(block, block+a):
                x, y, z, w = v[i], v[i+a], v[i+b], v[i+a+b]
                v[i] = 2*x + y + z + w
                v[i+a] = x + z
                v[i+b] = x + y
                v[i+a+b] = x


def two_columns(v, height):
    """Even column followed by odd column, including the odd column's seam."""
    for i in range(0, height, 2):
        pair(v, 1 << i, 1 << (i+1))
    for i in range(1, height-1, 2):
        pair(v, 1 << i, 1 << (i+1))
    pair(v, 1, 1 << (height-1))


def ratios(height):
    if height < 4 or height % 2:
        raise ValueError("expected even height at least four")
    v = [1] * (1 << height)
    for _ in range(16):
        two_columns(v, height)
    image = v.copy()
    two_columns(image, height)
    # Compare fractions by cross multiplication before reducing the extremes.
    low = high = 0
    for i, x in enumerate(v):
        if x <= 0:
            raise ArithmeticError("witness must be strictly positive")
        if image[i]*v[low] < x*image[low]:
            low = i
        if image[i]*v[high] > x*image[high]:
            high = i
    return Fraction(image[low], v[low]), Fraction(image[high], v[high])


def log_unit(x):
    """Bound ln(x) for rational 1 <= x <= 2."""
    if not 1 <= x <= 2:
        raise ValueError("log argument outside [1, 2]")
    t = Fraction(x-1, x+1)
    power = t
    partial = 0
    for j in range(1, 72, 2):
        partial += 2*power/j
        power *= t*t
    return partial, partial + 2*power/(73*(1-t*t))


def log_bounds(x):
    if x < 1:
        raise ValueError("expected a ratio at least one")
    x = Fraction(x)
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    a, b = log_unit(x)
    c, d = log_unit(Fraction(2))
    return a+k*c, b+k*d


def enclosure():
    _, upper18 = ratios(18)
    lower20, upper20 = ratios(20)
    lower = log_bounds(lower20/upper18)[0]/4
    upper = log_bounds(upper20)[1]/40
    if not 0 < lower < upper < 1:
        raise ArithmeticError("invalid interval")
    grid = 10**24
    return Fraction((grid*lower)//1, grid), Fraction(-((-grid*upper)//1), grid)


if __name__ == "__main__":
    print(json.dumps({"interval": [str(x) for x in enclosure()]}))
