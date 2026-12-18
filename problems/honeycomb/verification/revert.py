"""Recover honeycomb moments from finite inverse marginal series."""
import sys

MODULUS = 1 << 64


def collect(lines, order):
    if not isinstance(order, int) or order < 1:
        raise ValueError("invalid series order")
    # Remove proper subboxes in each translation phase, before summing.
    exact = {}
    totals = [[0]*order for _ in range(3)]
    for m in range(1,order//2+2):
        for n in range(1,order//2+3-m):
            for phase in (0,1):
                for axis in range(3):
                    try:
                        line = next(lines)
                    except StopIteration:
                        raise ValueError("missing finite series") from None
                    try:
                        row = list(map(int,line.split()))
                    except ValueError:
                        raise ValueError("invalid finite series") from None
                    if len(row)!=order or any(not 0<=a<MODULUS for a in row):
                        raise ValueError("invalid finite series")
                    for a in range(1,m+1):
                        for b in range(1,n+1):
                            if (a,b)==(m,n):
                                continue
                            placements = (m-a+1)*(n-b+1)
                            for shift in (0,1):
                                count = (placements+1-shift)//2
                                for k,c in enumerate(exact[a,b,phase^shift,axis]):
                                    row[k] -= count*c
                    row = [v%MODULUS for v in row]
                    minimum = max(5,2*(m+n-2)-1)
                    if any(row[:minimum]) or ((m==1 or n<3) and any(row)):
                        raise ArithmeticError(f"geometric cutoff at {(m,n,phase,axis)}")
                    exact[m,n,phase,axis] = row
                    for k,c in enumerate(row):
                        totals[axis][k] += c
    if next(lines,None) is not None:
        raise ValueError("unexpected trailing data")
    x,y,z = [[v%MODULUS for v in row] for row in totals]
    if x!=y or x!=z:
        raise ArithmeticError("edge orientations disagree")
    return x


def moments(correction):
    # p = t(1-3p)^2 + p^2 - p correction(p). Compute one column of
    # the table [t^k]p(t)^j at a time, only using earlier columns.
    order = len(correction)
    if correction[0]!=0:
        raise ValueError("nonzero constant correction")
    powers = [[0]*(order+1) for _ in range(order+1)]
    p, square = powers[1:3]
    for k in range(1,order+1):
        for j in range(2,k+1):
            powers[j][k] = sum(p[i]*powers[j-1][k-i] for i in range(1,k))%MODULUS
        p[k] = ((k==1)-6*p[k-1]+9*square[k-1]+square[k]
                -sum(correction[j-1]*powers[j][k] for j in range(2,k+1)))%MODULUS
    return [1]+[(-1)**(k-1)*3*p[k]%MODULUS for k in range(1,order+1)]


def multiply(f, g):
    product = [0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):
            product[i+j] += a*b
    return product


def bounded_monic(k):
    # Build only degrees 1,2,4,... by squaring and recentering.
    # Products of these factors suffice through degree 58.
    factor, norm = [-4,1], 4
    poly, bound = [1], 1
    while k:
        if k%2:
            poly = multiply(poly,factor)
            bound *= norm
        k //= 2
        if k:
            factor = multiply(factor,factor)
            norm = norm**2//2
            factor[0] -= norm
    return poly,bound


def recover(residues):
    if not residues or residues[0]!=1:
        raise ValueError("invalid total mass")
    result = [1]
    for k,v in enumerate(residues[1:],1):
        poly,bound = bounded_monic(k)
        if 2*bound >= MODULUS:
            raise ArithmeticError("ambiguous recovery")
        offset = sum(a*b for a,b in zip(poly,result))
        integral = (v+offset+MODULUS//2)%MODULUS-MODULUS//2
        if abs(integral)>bound or not 0<=integral-offset<=8**k:
            raise ArithmeticError(f"invalid integral at {k}")
        result.append(integral-offset)
    return result


if __name__=="__main__":
    series = collect(iter(sys.stdin),int(sys.argv[1]))
    for value in recover(moments(series)):
        print(value)
