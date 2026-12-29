"""Check mixed trace inequalities for vertical periods (2k,2j)."""
from fractions import Fraction as Q
from pathlib import Path

import paired as p

HERE = Path(__file__).resolve().parent
BASIS = ([(a, 0) for a in range(7)]
         + [(a, k) for a in range(1, 4) for k in range(1, a+1)])
H_LO = Q("0.58170036637956956596236307591342461218706")
H_HI = Q("0.58170036637956956596236307591342461230846")
LOW = [
    22694274503847052260, -1249577873896716707491423, 9916783233419781315792835882,
    -21940030475453915657292251884138, 2690945489167085991763196497656817,
    -20352081598756877018160443559828692, 10**35, -686886964166951114591549,
    8189926015489798274593417758, 844852072686900003495657693,
    -19365600094157481585922539637165, -1917762077757929534916135313195,
    -116512260649989929143200353702,
]
HIGH = [
    87848927894676591144, -124565479506290897690287, 1155068532818888690649622876,
    -11712772825776094427810032294808, 1589587567256207967104676777848846,
    -15499733277541141343883841168662080, 10**35, -91711732898943284665267,
    3981056359198738522430749637, 2382852913343730983885747591,
    -11825222359698677005367784427256, -938457840274750999457069623515,
    -40779446881222332842513147462,
]


def witness(record, index):
    """Bound the two-column root from the exact reflected scalar products."""
    j, k, s, a, b, c, d, *digits = map(int, record.split())
    if ((j, k) != index or s != max(0, (14*j+2)//3-18)
            or min(a, b, c, d) <= 0 or len(digits) != 24):
        raise ValueError("invalid skew record")
    lower, upper = Q(a << s, b), Q(c << s, d)
    den, lo, hi = (p.decode(digits[i:i+8]) for i in (0, 8, 16))
    if den <= 0:
        raise ValueError("nonpositive denominator")
    avg = Q(lo + (hi << 54), den)
    scale = (2 << (2*j))*(upper-lower)/lower
    if not lower <= avg <= upper or not 0 <= scale < 1:
        raise ArithmeticError("invalid paired envelope")
    error = (upper-lower)*scale/(1-scale)
    return p.outward(avg-error, avg+error)


def traces():
    base = p.traces(Path(p.__file__).with_name("paired-ratios.txt").read_text().splitlines())
    p.check(base)  # Includes support and gap tests at the same N and scale.
    result = {(j, 0): v for j, v in base.items()}
    indices = [(j, k) for k in range(1, 7)
               for j in range(k+1, 12 if k <= 3 else 9)]
    rows = (HERE/"skew-ratios.txt").read_text().splitlines()
    for index, line in zip(indices, rows, strict=True):
        j, k = index
        lo, hi = witness(line, index)
        a, b = p.exp_bounds(2*j*p.C)
        delta = 4*j*p.N*p.E
        if not (0 < delta < 1 and p.N % 2 == 0):
            raise ArithmeticError("invalid trace parameters")
        result[j, k] = p.outward((lo/b**2)**(p.N//2)*(1-delta),
                                 (hi/a**2)**(p.N//2)*(1+delta))
    return result


def coefficients(q, lower):
    """Collect equal mixed moments before choosing interval endpoints."""
    terms = list(zip(BASIS, q, strict=True))
    factors = [(2, 1), (1, -p.B)] if lower else [(2, 1)]
    result = {}
    for (a, k), x in terms:
        for (b, l), y in terms:
            for m in (k+l, abs(k-l)):
                for r, z in factors:
                    key = (a+b+r, m)
                    result[key] = result.get(key, 0) + Q(x*y, 2)*z
    return result


def leading(q):
    """At the positive Perron vector every cosine is one."""
    result = [0]*7
    for (a, _), x in zip(BASIS, q, strict=True):
        result[a] += x
    p.positive_shift(result, 1)
    return result


def check(s, left=H_LO, right=H_HI):
    if not p.H_LO < left < right < p.H_HI:
        raise ArithmeticError("invalid refinement")
    low, high = coefficients(LOW, True), coefficients(HIGH, False)
    lo = sum(c*s[key][int(c < 0)] for key, c in low.items())
    hi = sum(c*s[key][int(c > 0)] for key, c in high.items())
    x = p.exp_bounds(2*p.N*(left+p.E-p.C))[1]
    y = p.exp_bounds(2*p.N*(right-p.E-p.C))[0]
    if not 1 < x < y:
        raise ArithmeticError("invalid trial bracket")
    if lo <= x*(x-p.B)*p.value(leading(LOW), x)**2:
        raise ArithmeticError("lower endpoint not certified")
    if hi >= y*y*p.value(leading(HIGH), y)**2:
        raise ArithmeticError("upper endpoint not certified")
    return left, right


if __name__ == "__main__":
    left, right = check(traces())
    print("fourteen straight moments and thirty-six skew moments")
    print(f"[0.{int(left*10**41):041d}, 0.{int(right*10**41):041d}]")
    print("width in units of 10^-41:", (right-left)*10**41)
