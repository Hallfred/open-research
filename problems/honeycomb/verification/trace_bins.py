"""Direct power enclosures for the filtered result, avoiding logs and root search."""
from fractions import Fraction as Q


def exp_pair(x):
    # Scale down, use the positive Taylor series, and square back.
    if not 0 <= x <= 16:
        raise ValueError("exponential outside range")
    y = x/16
    term = total = Q(1)
    for k in range(1, 57):
        term *= y/k
        total += term
    grid = 10**59
    return (Q((total*grid)//1, grid)**16,
            Q(-((-(total+2*term*y/57)*grid)//1), grid)**16)


def check(ratios, low, high, claim):
    c, n = Q(5817, 10000), 640
    error = 2*Q(3, 4)**319
    grid = 10**54
    power = {}
    for r, (l, u) in ratios.items():
        # Bound exp(+-2r*N*error) by 1 +- 4r*N*error.
        delta = 4*r*n*error
        a, b = exp_pair(2*r*c)
        left = (l/b)**n*(1-delta)
        right = (u/a)**n*(1+delta)
        power[r] = Q((left*grid)//1, grid), Q(-((-right*grid)//1), grid)

    def check_at(q, z, cutoff):
        # Evaluate a quadratic form from interval power sums without
        # expanding the polynomial coefficients or isolating its roots.
        lower = cutoff != 0
        x = exp_pair(2*n*(z-c))[int(lower)]
        value = sum(a*x**i for i, a in enumerate(q))**2
        value *= x*x*(x-cutoff)
        trace = 0
        for i, a in enumerate(q):
            for j, b in enumerate(q):
                k = i+j+2
                index = int((a*b < 0) == lower)
                trace += a*b*(power[k+1][index] - cutoff*power[k][1-index])
        return trace > value if lower else trace < value

    a, b = claim
    x = power[13][0]/power[12][1]
    if not 1 < x or not power[13][1]-x**13 < Q(1, 25)**13:
        raise ArithmeticError("initial gap")
    # Coarse directed bound for the first signed test.
    z = Q("0.58170036637956956596236307591")
    if not check_at(low, z, Q(1, 25)):
        raise ArithmeticError("first lower test")
    x = exp_pair(2*n*(z-c))[0]
    if power[13][1]-x**13 >= Q(3, 125)**13:
        raise ArithmeticError("refined gap")
    if not check_at(low, a+error, Q(3, 125)) or not check_at(high, b-error, 0):
        raise ArithmeticError("claimed endpoints")
