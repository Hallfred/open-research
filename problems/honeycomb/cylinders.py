"""Outward rational bounds for the cylinder transfer. See cylinders.md."""

from fractions import Fraction
from pathlib import Path


def log_unit(x):
    """Enclose log(x) on [1, 2] by positive terms and a geometric tail."""
    if not 1 <= x <= 2:
        raise ValueError("log argument outside [1, 2]")
    t = Fraction(x - 1, x + 1)
    power = t
    lower = 0
    for k in range(1, 72, 2):
        lower += 2 * power / k
        power *= t * t
    return lower, lower + 2 * power / (73 * (1 - t*t))


LOG_TWO = log_unit(Fraction(2))


def log_bounds(x):
    if x < 1:
        raise ValueError("expected a transfer ratio of at least one")
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < 1 << k:
        k -= 1
    a, b = log_unit(Fraction(x, 1 << k))
    return a + k * LOG_TWO[0], b + k * LOG_TWO[1]


def ratios(line, height):
    h, a, b, c, d = map(int, line.split())
    if h != height or min(a, b, c, d) <= 0 or a*d > b*c:
        raise ValueError("invalid cylinder certificate")
    return Fraction(a, b), Fraction(c, d)


def enclosure(height, previous, current):
    """previous and current enclose the one-column radii at H-2 and H."""
    if height < 6 or height % 2:
        raise ValueError("expected an even height of at least six")
    for lo, hi in (previous, current):
        if not 1 <= lo <= hi:
            raise ValueError("invalid radius interval")
    lower = (log_bounds(current[0])[0] - log_bounds(previous[1])[1]) / 2
    upper = log_bounds(current[1])[1] / height
    if lower > upper:
        raise ArithmeticError("inconsistent cylinder bounds")
    return lower, upper


def endpoints(bounds):
    scale = 10**24
    lo, hi = bounds
    return (lo * scale) // 1, -((-hi * scale) // 1)


def certificate():
    lines = Path(__file__).with_name("cylinder-ratios.txt").read_text().splitlines()
    return {h: ratios(line, h) for h, line in
            zip((8, 10, 12, 20, 22, 24), lines, strict=True)}


if __name__ == "__main__":
    radii = certificate()
    for h in (10, 12, 22, 24):
        a, b = endpoints(enclosure(h, radii[h-2], radii[h]))
        if not 0 <= a <= b < 10**24:
            raise ArithmeticError("unexpected range")
        print(f"{h-2:2d},{h:2d}  [0.{a:024d}, 0.{b:024d}]")
