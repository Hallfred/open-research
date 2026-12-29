"""Validated single-temperature thermodynamics of the pinned quartic chain.

All transfer bounds and final comparisons use integers and fractions.
There is no stochastic sampling or numerical eigenvalue solver.
"""
from fractions import Fraction as Q


D = 40
M = 6*D
S = 1 << 200
ERROR = Q(1, 10**45)
STEP = Q(1, 10**13)
RADIUS = Q(1, 256)
GRID = 10**54


def exp_negative(t):
    """Enclose exp(-t) by units of 1/S."""
    t = Q(t)
    if t < 0:
        raise ValueError("expected a nonnegative exponent")
    if t >= 200:
        return 0, 1
    # Alternating series through 51 and 50 at x=t/256.
    x = t/256
    a, b = x.numerator, x.denominator
    p = q = 1
    for j in range(51, 0, -1):
        q *= b*j
        p = q - a*p
    lower = (p*S)//q
    upper = min(S, ((p+a**51)*S + q-1)//q)
    for _ in range(8):
        lower = (lower*lower)//S
        upper = min(S, (upper*upper+S-1)//S)
    return lower, upper


def convolution(kernel, vector):
    """Even arrays indexed by absolute displacement. No circular wrap."""
    m = len(vector)-1
    if len(kernel) != 2*m+1:
        raise ValueError("wrong range for kernel")
    v = vector[1:]
    return [kernel[i]*vector[0]+sum(
        (kernel[abs(i-j)] + kernel[i+j])*a for j, a in enumerate(v, 1))
        for i in range(m+1)]


def product(w, kernel, vector):
    n = len(vector)
    x = convolution(kernel, [w[i]*vector[i] for i in range(n)])
    return [w[i]*x[i] for i in range(n)]


def dot(u, v):
    return 2*sum(a*b for a, b in zip(u, v, strict=True))-u[0]*v[0]


def trial(w, steps=32):
    """Select any nonzero nonnegative trial weights by a truncated iteration."""
    w = [x >> 104 for x in w]
    kernel = [x*x for x in w]
    a = [1]*(M+1)
    for _ in range(steps):
        v = product(w, kernel, a)
        shift = max(v).bit_length()-96
        a = [x >> shift for x in v]
    return a


def moments(w, a):
    # w[i]/S bounds exp(-beta U(i/D)/2) in one direction.
    if min(a) < 0 or max(a) == 0 or len(a) != M+1:
        raise ValueError("expected nonzero nonnegative even weights")
    kernel = [x*x for x in w]
    u = product(w, kernel, a)
    v = product(w, kernel, u)
    z = D*S**4
    m = D*max(a)**2
    h = convolution([x*x for x in kernel], kernel[:M+1])
    return (Q(dot(u, u), m*z**2), Q(dot(u, v), m*z**3),
            Q(dot(v, v), m*z**4), Q(dot(kernel[:M+1], h), z**2))


def enclose(lower, upper):
    if not 0 < lower <= upper:
        raise ArithmeticError("invalid positive interval")
    return Q((lower*GRID)//1, GRID), Q(-((-upper*GRID)//1), GRID)


def perron(beta):
    if D < 40 or M != 6*D:
        raise ValueError("grid outside the proved range")
    beta = Q(beta)
    if not Q(2, 5) <= beta <= Q(11, 10):
        raise ValueError("beta outside the validated range")
    w = [exp_negative(beta*Q(i*i*(2*D*D+i*i), 8*D**4)) for i in range(2*M+1)]
    lo, hi = [list(z) for z in zip(*w, strict=True)]
    a = trial(lo)
    l = [x-ERROR for x in moments(lo, a)]
    u = [x+ERROR for x in moments(hi, a)]
    if not all(0 < x <= y for x, y in zip(l, u, strict=True)):
        raise ArithmeticError("nonpositive moment enclosure")
    left = l[1]/u[0]
    right = u[1]/l[0]
    if left <= 1 or u[3] >= left**2+(left-Q(1, 2))**2:
        raise ArithmeticError("cannot certify half-unit spectral separation")
    variance = u[2]/l[0]-left**2
    if variance < 0:
        raise ArithmeticError("invalid residual bound")
    return enclose(left, right+2*variance)


def log_bounds(x):
    if not 1 < x < 2:
        raise ValueError("expected a number between one and two")
    y = (x-1)/(x+1)
    t = y
    s = 0
    for j in range(1, 122, 2):
        s += 2*t/j
        t *= y*y
    return enclose(s, s+2*t/(123*(1-y*y)))


def pressure(beta):
    a, b = perron(beta)
    return log_bounds(a)[0], log_bounds(b)[1]


def observables(temperature):
    temperature = Q(temperature)
    if not 1 <= temperature <= 2:
        raise ValueError("expected a temperature in [1,2]")
    beta = Q(1, temperature)
    t, r = STEP, RADIUS
    a, b = pressure(beta-t)
    c, d = pressure(beta)
    e, f = pressure(beta+t)
    # Uniform analytic remainder |log lambda(beta+z)-log lambda(beta)| <= 1/7.
    if not 0 < t < r <= Q(1, 256):
        raise ValueError("invalid analytic disk or step")
    r1 = t*t/(7*r**3*(1-(t/r)**2))
    r2 = 2*r1/r
    kinetic = Q(temperature, 2)
    var = Q(temperature**2, 2)
    mean = (kinetic+(a-f)/(2*t)-r1, kinetic+(b-e)/(2*t)+r1)
    gibbs = (var+(a-2*d+e)/t**2-r2, var+(b-2*c+f)/t**2+r2)
    if min(*mean, *gibbs) <= 0:
        raise ArithmeticError("insufficient pressure precision")
    kinetic_only = (2*mean[0]**2, 2*mean[1]**2)
    gap = (kinetic_only[0]-gibbs[1], kinetic_only[1]-gibbs[0])
    return mean, gibbs, kinetic_only, gap


def decimal_range(pair, digits=15):
    def fmt(k):
        return f"{k//scale}.{k%scale:0{digits}d}"
    scale = 10**digits
    lo, hi = pair
    if not 0 < lo <= hi:
        raise ValueError("invalid interval")
    return "["+fmt((lo*scale)//1)+", "+fmt(-((-hi*scale)//1))+"]"


if __name__ == "__main__":
    for T in (1, Q(3, 2), 2):
        print("temperature", T)
        for label, pair in zip(("energy", "Gibbs", "kinetic-only", "gap"),
                               observables(T), strict=True):
            print(label, decimal_range(pair))
