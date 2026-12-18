"""Audit the original and extended bounds via cardinal polynomials and a different log series."""
import ast
import json
from fractions import Fraction as Q
from pathlib import Path
from math import lcm

ROOT = Path(__file__).resolve().parents[1]


def half_log_interval(x):
    # log(1+x) = shifts*log(2) - log(1-u), 0 <= u <= 1/2.
    y, shifts = 1+x, 0
    while y > 2:
        y /= 2
        shifts += 1
    u = 1-1/y
    terms = 96
    low = sum((u**k + shifts*Q(1, 2**k))/k for k in range(1, terms+1))/2
    return low, low + Q(shifts+1, (terms+1)*2**(terms+1))


def linear(p, root):
    return [a-root*b for a,b in zip([0]+p, p+[0])]


def value(p, x):
    y = 0
    for a in reversed(p):
        y = x*y + a
    return y


def rounded_nodes(e, m, scale):
    """Stieltjes recurrence followed by sign isolation on a rational grid."""
    u = [abs(b-e*a) for a,b in zip(m,m[1:])]

    def inner(p, q):
        return sum(a*b*u[i+j] for i,a in enumerate(p) for j,b in enumerate(q))

    prev, curr = [], [Q(1)]
    for _ in range(len(m)//2):
        norm = inner(curr,curr)
        alpha = inner([0]+curr,curr)/norm
        beta = norm/inner(prev,prev) if prev else 0
        prev, curr = curr, [a-beta*b for a,b in zip(linear(curr,alpha),prev+[0,0])]

    denominator = lcm(*(c.denominator for c in curr))
    polynomial = [int(c*denominator) for c in curr]
    nodes = []
    # Each strict sign change gives one distinct root. Require full degree.
    for j in range(800):
        left, right = Q(j,100), Q(j+1,100)
        sign = value(polynomial,left)
        if sign*value(polynomial,right) < 0:
            for _ in range(100):
                if round(left*scale) == round(right*scale):
                    break
                mid = (left+right)/2
                if sign*value(polynomial,mid) > 0:
                    left = mid
                else:
                    right = mid
            else:
                raise ArithmeticError("ambiguous rounding")
            nodes.append(round(left*scale))
    if len(nodes) != len(m)//2:
        raise ArithmeticError("failed to isolate roots")
    return nodes


def audit(e, nodes, moments, scale=10**8):
    points = [Q(e)] + [Q(i,scale) for i in nodes]
    if (2*len(points)-1 != len(moments) or len(points) != len(set(points))
            or any(not 0<x<(e or 8) for x in points[1:])):
        raise ValueError("invalid interpolation nodes")

    def integral(p):
        if len(p) > len(moments):
            raise ValueError("degree too high")
        return sum(a*b for a,b in zip(p, moments))

    low = high = 0
    for x in points:
        # B vanishes with the required multiplicities at every other node.
        p = [Q(1)]
        for y in points:
            if y != x:
                p = linear(p, y)
                if y != e:
                    p = linear(p, y)
        normalizer = value(p, x)
        basis = [a/normalizer for a in p]
        if x != e:
            tangent = linear(basis, x)
            slope = value([k*a for k,a in enumerate(basis)][1:], x)
            basis = [a-slope*b for a,b in zip(basis+[0], tangent)]
            low += integral(tangent)/(2*(1+x))
            high += integral(tangent)/(2*(1+x))
        weight = integral(basis)
        if weight <= 0:
            raise ArithmeticError("nonpositive value weight")
        a,b = half_log_interval(x)
        low += weight*a
        high += weight*b
    # Allow the full original atanh tail in either direction. Value weights
    # sum to 1 by constant interpolation, and t <= 4/5.
    t = Q(4,5)
    error = t**241 / (241*(1-t*t))
    return low-error, high+error


def main():
    # Reuse only node data, without executing the original calculation.
    tree = ast.parse((ROOT/"run.py").read_text())
    nodes, = [ast.literal_eval(stmt.value) for stmt in tree.body
              if isinstance(stmt, ast.Assign) and isinstance(stmt.targets[0], ast.Name)
              and stmt.targets[0].id == "nodes"]
    moments = list(map(int, (ROOT/"moments.txt").read_text().split()))
    expected = json.loads((ROOT/"expected.json").read_text())
    unit = Q(1,10**15)
    lower, upper = Q(expected["lower"]), Q(expected["upper"])
    a,b = audit(0, nodes[0], moments)
    c,d = audit(8, nodes[8], moments)
    if not lower < a <= b < lower+unit < upper-unit < c <= d < upper:
        raise ArithmeticError("endpoint bins disagree")
    for e in (0,8):
        if nodes[e] != rounded_nodes(e,moments,10**8):
            raise ArithmeticError("original node provenance mismatch")
    print("Direct Hermite audit passed")

    moments.extend(map(int,(ROOT/"moments-29-42.txt").read_text().split()))
    scale = 10**14
    a,b = audit(0, rounded_nodes(0,moments,scale), moments, scale)
    c,d = audit(8, rounded_nodes(8,moments,scale), moments, scale)
    unit = Q(1,10**20)
    if not 58170036637956762867*unit < a <= b < 58170036637956762868*unit:
        raise ArithmeticError("order 42 lower bin mismatch")
    if not 58170036637957172885*unit < c <= d < 58170036637957172886*unit:
        raise ArithmeticError("order 42 upper bin mismatch")
    print("Order 42 Hermite audit passed")

    moments.extend(map(int,(ROOT/"moments-43-48.txt").read_text().split()))
    for e, bin_floor in [(0,58170036637956954093), (8,58170036637956959395),
                         (Q(389,50),58170036637956959148)]:
        a,b = audit(e, rounded_nodes(e,moments,scale), moments, scale)
        if not bin_floor*unit < a <= b < (bin_floor+1)*unit:
            raise ArithmeticError(f"order 48 bin mismatch for endpoint {e}")
    print("Order 48 Hermite audit passed")

    moments.extend(map(int,(ROOT/"moments-49-58.txt").read_text().split()))
    unit = Q(1,10**24)
    for e, bin_floor in [(0,581700366379569565943972), (8,581700366379569565982949),
                         (Q(3887,500),581700366379569565980994)]:
        a,b = audit(e, rounded_nodes(e,moments,scale), moments, scale)
        if not bin_floor*unit < a <= b < (bin_floor+1)*unit:
            raise ArithmeticError(f"order 58 bin mismatch for endpoint {e}")
    print("Order 58 Hermite audit passed")


if __name__ == "__main__":
    main()
