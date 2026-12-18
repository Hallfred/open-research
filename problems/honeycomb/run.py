"""Exact Hermite bounds. Run with Python 3, without optimization flags."""
from fractions import Fraction as F
from pathlib import Path
import json

published = [1,3,15,87,543,3543,23817,163551,1141119,8060343,57494385,413383875,2991896721,21774730539,159227948055,1169137211487,8615182401087,63683991513351,472072258519041,3508080146139867,26127841824131313,194991952493587371,1457901080870060919,10918612274039599755,81898043907874542705]
m = list(map(int,Path(__file__).with_name("moments.txt").read_text().split()))
if m[:25] != published or len(m)!=29:
    raise ValueError("Moment regression failed")
nodes = {
    0: [9116204, 35194021, 77510715, 134485811, 202042004, 282275928, 361671699, 443425695, 523589776, 597874707, 662628859, 714820764, 752054114, 772635505],
    8: [2554376, 20410574, 55271088, 105761019, 168697290, 243812743, 325072960, 406975260, 489516745, 568110787, 638777208, 698065966, 743016429, 770543800]
}

def half_log(x, upper):
    t = x/(2+x)
    return sum(t**(2*i+1)/(2*i+1) for i in range(120)) + (
        t**241/(241*(1-t*t)) if upper else 0)

def bound(e):
    X = [F(i,10**8) for i in nodes[e]]
    if len(set(X))!=14 or not 0<min(X)<=max(X)<8:
        raise ValueError("Invalid nodes")
    # Solve for the weights of function values and first derivatives
    # by requiring exact integration of each monomial up to degree 28.
    rows = [[F(e)**k]+[x**k for x in X]+[k*x**(k-1) for x in X]
            for k in range(29)]
    A = [row+[F(y)] for row,y in zip(rows,m)]
    for i in range(29):
        A[i] = [z/A[i][i] for z in A[i]]
        for j in range(29):
            if i!=j:
                A[j] = [a-A[j][i]*b for a,b in zip(A[j],A[i])]
    w = [r[-1] for r in A]
    if min(w[:15])<=0 or any(sum(a*b for a,b in zip(row,w))!=y
                             for row,y in zip(rows,m)):
        raise ArithmeticError("Invalid quadrature weights")
    return (sum(a*half_log(b,e==8) for a,b in zip(w,[F(e)]+X))
            + sum(a/(2*(1+b)) for a,b in zip(w[15:],X)))

scale = 10**15
lo, hi = bound(0), bound(8)
if not F(58170036482,10**11)<lo<hi<F(58170036794,10**11):
    raise ArithmeticError("Check interval")
print(json.dumps({"lower":str(lo*scale//1)+"/"+str(scale),
                  "upper":str(-((-hi*scale)//1))+"/"+str(scale)}))

