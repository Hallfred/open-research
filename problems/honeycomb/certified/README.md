# A two-cylinder bound for honeycomb monomer–dimer entropy

Run `python3 -I run.py`. Only the Python standard library is used.
The program computes the following closed interval from scratch.

    0.581700366379569558751156 ≤ h ≤ 0.581700366379569565974835

The endpoints are rational and the width is 7223679/10^24.
Both ends improve the interval [0.58170036482, 0.58170036794] quoted
in the [problem statement](https://lefttosolve.com/physics/p/honeycomb-lattice-monomer-dimer-entropy)
from [Abért, Csikvári and Hubai](https://arxiv.org/abs/1405.6740),
Table 1, row hex. The proof adapts the periodic strip argument of
[Friedland and Peled](https://arxiv.org/abs/math/0402009), Theorem 3.1,
to the alternating rows of this graph. The only numerical inputs are
the strip heights, iteration count, series length and output scale.

## Model and boundary conditions

Number both rows and columns from zero. This shifts both indices by one
from the statement and preserves their sum modulo two. In a free m by n
box join consecutive columns in each row. Join (i,j) to (i+1,j) when
i+j is even and both vertices are present. Count every matching once,
including the empty one. Both activities are one. Write h for the limit
of the natural logarithm of the count divided by mn as both sides grow.

Adding one edge at most doubles the count, by removing it from matchings
that use it. To see existence of h, tile a large box with disjoint copies
of a fixed even a by b box and leave the residual strips uncovered.
Even translations preserve parity. The liminf of the log count per
vertex is at least that for the small box. Restoring cut edges costs
at most (1/a + 1/b) log 2 per vertex, plus a vanishing term because
the residual fraction tends to zero and degree is bounded. This bounds
the limsup from above by the small-box value plus that cost. Let a,b grow.

Let T(H,n) count matchings on the torus with even H,n at least four.
The two seams add H + n/2 edges, so log T(n,n)/n² tends to h along
even n. We use two different decompositions of the same torus.

## Reading rows

Fix n. Between consecutive rows, a state records the chosen subset of
the n/2 possible vertical edges, indexed by increasing column within
their parity class. On an even row, incoming sites lie in odd columns
and outgoing sites in even columns. Let A[I,J] count matchings of the
horizontal n-cycle after deleting the incoming sites I and outgoing
sites J. The next row uses A transposed. Each choice of the states
leaves independent horizontal matching choices. Closing the sequence
of rows therefore gives

    T(2r,n) = tr(B^r),    B = A Aᵀ,    r ≥ 2.

The eigenvalues of B are nonnegative. With λ its largest eigenvalue,
λ > 0 since A has a positive entry. Summing eigenvalue powers gives

    λ^r ≤ T(2r,n) ≤ 2^(n/2) λ^r,
    T(2r,n) ≤ λ T(2r−2,n)    for r ≥ 3.

Taking r=n/2 in the first line shows log λ/(2n) tends to h, since
the error after division by n² is at most (log 2)/(2n). For fixed
H=20 and each even n these same inequalities imply

    log(T(H,n)/T(H−2,n))/(2n) ≤ log λ/(2n) ≤ log T(H,n)/(Hn).   (1)

## Reading columns

A state is now an H-bit mask of horizontal edges crossing a column
boundary. Rows of a column matrix index outgoing masks and columns
index incoming masks. Within an even column the vertical pairs are
(0,1), (2,3), …, (H−2,H−1). An odd column uses (1,2), (3,4), …,
(H−1,0). On each pair, intersecting incoming and outgoing masks
are forbidden. For disjoint masks there is one choice, plus another
if both masks are empty because the vertical edge may be used. In
the order empty, first site, second site, both, the local matrix is

    2 1 1 1
    1 0 1 0
    1 1 0 0
    1 0 0 0

The pairs are disjoint, so applying this matrix to each pair in turn
applies their product on the separate bit positions. In `pair`, a
and b are powers of two with a < b. The three nested ranges enumerate
exactly the indices i with these two bits clear. The outer range skips
the half with bit b set, the middle range steps over blocks of size 2a,
and the inner range takes the half with bit a clear. Each group of
four components is read before being replaced. The same rule covers
the pair across the seam.

Write P for the even column followed by the odd column as implemented
by `two_columns`. The intermediate empty mask works for every pair
of outer masks, so all entries of P are at least one. The closing
horizontal mask is the initial mask, giving T(H,2s) = tr(P^s).

## Certifying the growth rate

Use v = P^16 1, where 1 is the all-ones vector. Check v > 0 and take
L and U to be the minimum and maximum of (Pv)[i]/v[i] over all masks.
These depend on H. All comparisons use integer cross products.
Nonnegativity gives L^s v ≤ P^s v ≤ U^s v componentwise by induction.

Each diagonal entry of P^s is at most U^s. In the other direction,

    tr(P^s) ≥ sum of all entries of P^(s−1)
            ≥ L^(s−1) (sum of v[i]) / (max of v[i]).

The first inequality uses P[i,j] ≥ 1. The second follows by applying
P^(s−1) to v ≤ (max v) 1. Thus the liminf and limsup of log T(H,n)/n
along even n are between (log L)/2 and (log U)/2. All prefactors
are constant for fixed H. Taking limits in (1) now gives

    log(L_20 / U_18) / 4 ≤ h ≤ log(U_20) / 40.

The factors account for two columns per application and two rows per
height increment. Any strictly positive vector would give valid bounds.
No rate of convergence of the iteration or of finite strips is assumed.

## Exact arithmetic and rounding

All transfer entries are Python integers. There are two main vectors
of at most 2^20 components. Each pair update grows the maximum by at
most five. Through the last image the maximum is at most 5^(17·20)
since there are H pair updates per two columns. Python integers also
handle the cross products without fixed-width overflow.

For a positive ratio at least one, divide by two k times to reach
1 ≤ x < 2 and add k log 2 to log x. For x in [1,2] set t=(x−1)/(x+1).
Integrating the geometric series for 2/(1−t²) gives

    log x = 2 sum over positive odd j of t^j / j.

After j=71 the remainder lies between zero and
2t^73 / (73(1−t²)), since t is between zero and 1/3. This includes
the calculation of log 2. The program uses exact rational arithmetic,
takes the lower log endpoint for the lower bound and the upper endpoint
for the upper bound, then rounds outwards on the 10^−24 grid by floor
and negative floor of the negation. The final JSON expresses these
same rationals as reduced fractions.
