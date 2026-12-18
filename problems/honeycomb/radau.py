"""Extremal entropy bounds from an even-order moment sequence. See proof.md."""
from fractions import Fraction as Q
from pathlib import Path


def annihilator(m, endpoint):
    """Return (x-endpoint) times the monic orthogonal polynomial, low order first."""
    n = (len(m)-1)//2
    u = [Q(b-endpoint*a) for a,b in zip(m, m[1:])]
    rows = [u[i:i+n+1] for i in range(n)]
    for i in range(n):
        pivot = rows[i][i]
        if not pivot or (pivot < 0) != (endpoint != 0):
            raise ArithmeticError("unexpected Hankel pivot")
        rows[i] = [v/pivot for v in rows[i]]
        for j in range(n):
            if i != j:
                rows[j] = [a-rows[j][i]*b for a,b in zip(rows[j], rows[i])]
    p = [-row[-1] for row in rows] + [Q(1)]
    h = [a-endpoint*b for a,b in zip([0]+p, p+[0])]
    if any(sum(a*b for a,b in zip(h,m[i:])) for i in range(n)):
        raise ArithmeticError("orthogonality failure")
    return h


def radau(m, endpoint, terms=84, *, support=8):
    """Enclose the extremal integral, without approximating any algebraic node."""
    # The caller must establish the supplied support independently.
    if not isinstance(support, (int,Q)) or not 0 < support <= 8:
        raise ValueError("expected a rational support bound in (0,8]")
    if (not isinstance(endpoint, (int,Q)) or endpoint not in (0,support)
            or len(m)%2 != 1 or m[0] != 1
            or not isinstance(terms, int) or terms < len(m)):
        raise ValueError("invalid moment or series parameters")
    h = annihilator(m, endpoint)
    # All higher moments of the Radau measure follow from h(x)=0 on its support.
    d = len(h)-1
    moments = list(m[:d])
    for k in range(d,terms+1):
        moments.append(-sum(a*b for a,b in zip(h[:-1],moments[-d:])))
    if moments[:len(m)] != list(m):
        raise ArithmeticError("quadrature lost an input moment")

    # P_k(x) = 2^(k+1) T_k((x-4)/4), in ascending powers of x.
    prev, curr = [2], [-4,1]
    total = Q(0)
    for k in range(1,terms+1):
        value = sum(a*b for a,b in zip(curr,moments))
        if abs(value) > 2**(k+1):
            raise ArithmeticError("Chebyshev moment outside support bound")
        total += Q(1,k*2**k) + (-1)**(k+1)*value / Q(2*k*4**k)
        prev, curr = curr, [a-4*b-4*c for a,b,c in
                            zip([0]+curr, curr+[0], prev+[0,0])]
    return total, total+Q(2,(terms+1)*2**terms)


def read_moments():
    directory = Path(__file__).resolve().parent
    m = []
    for name, size in [("moments.txt",29), ("moments-29-42.txt",14)]:
        data = list(map(int, (directory/name).read_text().split()))
        if len(data)!=size:
            raise ValueError(name)
        m.extend(data)
    return m


def enclosure(m, places=20, *, support=8):
    lo, lo_max = radau(m,0)
    hi_min, hi = radau(m,support,support=support)
    scale = 10**places
    a,b = lo*scale//1, -((-hi*scale)//1)
    if not lo_max*scale < a+1 <= b-1 < hi_min*scale:
        raise ArithmeticError("unresolved endpoint rounding or overlapping bins")
    return a,b


if __name__ == "__main__":
    data = read_moments()
    for order in (24,28,42):
        a,b = enclosure(data[:order+1])
        print(f"{order}  [0.{a:020d}, 0.{b:020d}]")
