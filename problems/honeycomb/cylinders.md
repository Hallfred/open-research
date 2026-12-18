# Honeycomb entropy from even cylinders

At unit monomer and dimer weights, in natural-log units per vertex, the
heights 22 and 24 give the local candidate

    0.581700366379569565960268 ≤ h ≤ 0.581700366379569565962367.

Run `bash verify-cylinders.sh` from the repository root. This calculation
uses no matching moments, support bound, quadrature data or fitted decay
rate. The inequalities below adapt the periodic-strip trace argument of
[Friedland and Peled](literature.md#periodic-strips--2026-12-18) to the
alternating honeycomb rows.

## The finite-height bound

Use the [free box](proof.md#quantity-and-limit) with both coordinates
shifted down by one, preserving parity. Write T(H,n) for the count after
wrapping both coordinates, with H and n even and at least four. The
horizontal seam adds H edges and the vertical one n/2. Adding an edge
at most doubles the count by deleting that edge from matchings using
it. Thus the per-vertex change lies between zero and
(1/n + 1/(2H)) log 2. This alone is far too large at the tested heights.

For completeness, the free limit needs no spectral assumption. Tile a
large box by disjoint copies of a fixed even a by b box, leaving residual
strips. Keeping only the copies and leaving residual vertices uncovered
bounds the liminf below by the small-box pressure. For an upper bound,
restore the cut edges and all edges touching residual vertices. Their
number per vertex is at most 1/a + 1/b + o(1) as both large sides grow,
since the residual fraction vanishes and degree is bounded. The limsup
and liminf therefore coincide as a,b grow. This also identifies h along
the even square tori.

Fix the even row length n. Between successive rows a state records a
subset of the n/2 possible vertical dimers. Index even and odd columns
separately in increasing order. On an even row the incoming sites are
odd and the outgoing ones even. Let A have entry (I,J) equal to the
number of matchings of the n-cycle after deleting those incoming and
outgoing sites. On an odd row their roles reverse, giving the transpose.
Every matching specifies its seam subsets uniquely, and all remaining
choices are within rows. Hence for r ≥ 2

    B = A Aᵀ,    T(2r,n) = tr B^r.

Write λ for the largest eigenvalue of B. It is positive and all other
eigenvalues are in [0,λ]. Consequently

    λ^r ≤ T(2r,n) ≤ 2^(n/2) λ^r,
    T(2r,n) ≤ λ T(2r−2,n)                 (r ≥ 3).

Taking 2r=n in the first inequality shows that log λ/(2n) tends to h.
For fixed H=2r ≥ 6, let p_H be the limiting log count **per column**
of this cylinder, as n grows through multiples of H. Existence is shown
below. Apply both inequalities along multiples of both H and H−2 to get

    (p_H − p_{H−2}) / 2 ≤ h ≤ p_H / H.                         (1)

The difference removes two whole rows. Dividing it by two and dividing
the single cylinder by H give the same unit. Both bounds converge even
without an empirical rate. Indeed, for fixed n put
s_j = log tr B^j − j log λ, including B^0 = I. The sequence decreases
from (n/2) log 2 to a nonnegative limit and is convex by Cauchy–Schwarz
on the eigenvalue powers. Thus s_{r−1}−s_r ≤ (s_0−s_r)/r. The gap
between the two finite-n bounds is at most s_0/(2nr), hence at most
(log 2)/(4r). We use their computed difference, which is much smaller.

## Computing a cylinder

A column state is an H-bit mask of horizontal edges crossing the cut.
Use incoming masks as columns of the transfer and outgoing masks as rows.
At an even column the vertical edges pair sites (0,1), (2,3), and so on.
On one pair the incoming and outgoing masks must be disjoint. If both
are empty we may also insert the vertical dimer. In order 00,01,10,11
the local operator is

    M = [2 1 1 1]
        [1 0 1 0]
        [1 1 0 0]
        [1 0 0 0].

Thus C is the tensor product of H/2 copies of M. Write Q for the
permutation taking mask i to its cyclic left rotation by one, acting
on basis vectors. The next column has D = Q C Q⁻¹, pairing (1,2)
through (H−1,0). Both operators commute with Q². Set S = Q⁻¹ C.
Then S² = Q⁻² D C. For n divisible by H,

    tr S^n = tr (D C)^(n/2) = T(H,n).

This restriction matters. At H=4,n=6 the rotated trace gives 1,157,484
while graph deletion on the untwisted torus gives 1,158,280.

The intermediate empty mask gives every entry of DC at least one.
Thus S² is strictly positive. By Perron–Frobenius S has a simple
dominant positive eigenvalue ρ_H and tr S^n / ρ_H^n tends to one.
This proves p_H = log ρ_H along the required subsequence. Equivalently
the two-column matrix DC has radius ρ_H² and handles all even n.

For any strictly positive v set L_H and U_H to the least and greatest
component ratios (Sv)_i / v_i. Multiplying the two componentwise
inequalities by a positive left Perron vector gives the Collatz–Wielandt
bounds L_H ≤ ρ_H ≤ U_H. Substitution in (1) yields the computable result

    (log L_H − log U_{H−2}) / 2 ≤ h ≤ (log U_H) / H.            (2)

## Exact certificate and arithmetic

Each [ratio record](cylinder-ratios.txt) gives H followed by the numerator
and denominator of L_H, then those of U_H. The following fixed recipe
encodes the large integer witness without storing it.

1. Start all components at 2^99. Apply C,D alternately, starting with C,
   for 36 columns. After each column shift all entries right by the bit
   length of the largest entry minus 100. Discard low bits. This only
   selects a vector and needs no error estimate.
2. Check v > 0. Apply C once more **without** discarding bits. Compare
   entry Q i of the result to entry i of v at every mask, recording exact
   extremal fractions. No assumption about convergence enters this step.

[The pair implementation](verification/cylinder.cpp) uses two arrays of
2^H unsigned 128-bit words, 512 MiB total at H=24. Each pair multiplies
the maximum by at most five, and 5^12 < 2^28. Every intermediate value
is below 2^128. The empty output includes every input, so the
largest entry never loses bits before normalization. For exact cross
products split each word at base b=2^64. The two mixed products each
receive a carry or digit below b, giving at most (b−1)²+b−1 < b².
The final upper word is the high half of the full product and fits by
construction. The low word retains exactly the two low digits.

[The subset implementation](verification/subsets.cpp) sums v over all
subsets of available sites by adding the value with one bit removed
for each present bit in turn. For each vertical pair fully present,
it adds the value with the pair removed. This counts each compatible
choice of internal dimers once. Looking up the complement of the rotated
outgoing mask now gives Sv. Each partial sum is nonnegative and bounded
by the final sum at the full set, with the same 5^(H/2) bound. This
implementation rotates at every step. After 2j steps its vector differs
from the alternating one by Q^(−2j), since normalization commutes with
permutations. S commutes with that rotation too, so the component ratios
are permuted. Euclidean division compares each fraction to both stated
extremes and checks attainment. The two programs share the strip theorem
and witness recipe.

[The rational replay](cylinders.py) reduces each ratio to 2^k x with
k ≥ 0 and 1 ≤ x < 2. For x and for 2 let t=(x−1)/(x+1). Integrating
the geometric series for 2/(1−t²) gives the log as the sum of
2 t^j / j over positive odd j. After j=71 the remaining sum lies
between zero and 2 t^73 / (73 (1−t²)). In (2) use a lower log for
the positive term of the lower bound and upper logs elsewhere. Round
outwards to multiples of 10^−24.

[Tests](verification/test_cylinders.py) also check both adjacent rounding
boundaries by exponentiation. For 0 ≤ x < 14 the positive series through
degree 100 has tail at most its last term times x/(101−x). Tests compare
row traces and closed column traces to deletion on small tori and repeat
the 10,12 calculation with untruncated Python integers. The [reference
endpoints](expected-cylinders.txt) are regression data from the first
rational replay. See [results](results.md) for comparisons and limitations.
