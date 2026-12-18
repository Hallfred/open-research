# Rotation classes and a bound from uncomputed heights

For the same unit-activity [honeycomb model](proof.md#quantity-and-limit)
in natural-log units per vertex, the local candidate is

    0.581700366379569565962362867588 ≤ h ≤ 0.581700366379569565962363076737.

Run `bash verify-necklaces.sh` from the repository root. This uses
[the cylinder theorem](cylinders.md) and an analytic consequence of
the [path-tree identity](proof.md#quantity-and-limit). It needs no
enumerated moments. The direct strip interval below also dispenses
with the path-tree argument.

## Diagnosing the previous width

Write p_H for log count per column on an even cylinder of height H.
The upper and lower bounds p_H/H and (p_H−p_{H−2})/2 would have width

    W = p_{H−2}/2 − (1/2 − 1/H) p_H

even with perfect Perron roots. For the [old ratios](cylinder-ratios.txt)
at 22,24, substituting the unfavorable endpoints in both directions
gives 2097326880 ≤ 10^30 W ≤ 2097630904. The interval from the ratio
bounds before decimal display has width at most 2097649499 in these
units. Thus perfecting those ratios alone saves less than 0.016%.
The older printed width also includes rounding to 24 places.

## What can multiple heights prove?

The row Gram trace gives convexity of p_H in steps of two by
Cauchy–Schwarz, taking common multiples of the heights before passing
to the limit. The excess p_H−Hh is nonnegative and nonincreasing.
Thus the latest secant gives the largest lower bound among secants,
and p_H/H the smallest upper bound among normalized heights. An
average of these bounds cannot improve them.

Here is an additional constraint for every even H ≥ 4,

    0 ≤ p_H − Hh ≤ E_H = 2 / 4^H.                              (1)

Take a torus of height H and even length n > 2H. Any path segment
identifying distinct vertices of the infinite brick wall must change
column by at least n or row by at least H. In the latter case its
length is at least 2H. Indeed a simple path cannot take consecutive
vertical steps, and the segment has even length since its ends have
the same parity. Thus projection and unique lifting identify simple
path trees through depth 2H−1. A closed tree walk of length 2j reaches
depth at most j. By the path-tree formula, the probability measures
on squared roots x in [0,8] for the torus and the bulk agree on every
polynomial of degree less than 2H. This uses locality alone.

Put x = 4 + 4 cos θ. Since 1+x = 4 |1+exp(iθ)/2|², the convergent
log series gives

    log(1+x)/2 = log 2 + Σ_{j≥1} (−1)^(j−1) cos(jθ)/(j 2^j).

Each cosine is a degree-j polynomial in cos θ by the addition formulas.
The uniform tail from j=2H is at most 1/(H 4^H). The two probability
integrals therefore differ by at most 2/(H 4^H). Let n grow through
multiples of H and multiply by H to get (1), using the trace upper
bound for the sign. In particular W ≤ 4^(−H+2). This gives a rigorous
rate even though it is conservative at the computed heights.

For H ≥ 6 let d = p_H−p_{H−2}. For every integer k ≥ 0, convexity
and (1) sandwich the unmeasured pressure,

    p_H + k d ≤ p_{H+2k} ≤ (H+2k) h + E_{H+2k}.

With measured column intervals [l_H,u_H] this proves

    ((k+1) l_H − k u_{H−2} − E_{H+2k})/(H+2k) ≤ h ≤ u_H/H.     (2)

At H=28 we use k=7. The number 42 labels an inequality only. The
direct bound at 26,28 without (1) has width 619968/10^30. Applying
(2) reduces this to 209149/10^30.

### Optimality within the stated inequalities

[The replay](necklaces.py) checks sharpness before display rounding
for each measured prefix ending at H=24,26,28. Consider all real
sequences q_j on even j ≥ 4 satisfying the measured intervals through
H, convexity, nonincreasing excess and (1) with some entropy e. For
each endpoint e of (2), choose q_j=u_j for j<H and take q_H equal to
the corresponding interval endpoint l_H or u_H. With D=q_H−q_{H−2}
extend by

    q_{H+2i} = max(q_H+iD, (H+2i)e)   for i ≥ 1.

The checker verifies D < 2e and tests all constraints through the
first contact with the bulk line. Thereafter the line satisfies every
condition and its slope is at least the preceding one. Both extremal
entropies are therefore feasible for this relaxation. Combining all
the recorded heights cannot tighten (2) under these constraints alone.
The constructed sequences need not be pressures of actual lattices.

## Reducing the transfer without dropping ratios

Use H=2r and the one-column operator S=Q⁻¹C from [the cylinder
proof](cylinders.md#computing-a-cylinder). Write the even and odd bits
of a mask as r-bit words x and y. Rotating the H bits by one sends
(x,y) to (R y,x), where R rotates an r-bit word left by one. Q²
therefore rotates both words together. C and S commute with Q².

On a pair, first apply F(a,b)=(a+b,a) to each individual bit.
This sums all disjoint incoming masks. For outgoing 00 add the value
at 11, which counts the extra option of a vertical dimer. This is
exactly the four-state matrix M in the cylinder proof. Taking tensor
products gives three passes with these table coordinates.

| Pass | Fixed word | Varying word | Local operation |
|---|---|---|---|
| Even horizontal bits | y | x | F on every bit |
| Odd horizontal bits | x | y | F on every bit |
| Vertical choices | z=x XOR y | x | (a,b) ↦ (a+b,b) where the bit of z is zero |

At z=0 on a bit, toggling x also toggles y. Thus the last pass sums
the vertical subsets. To produce entry (y,x) of the next table, read
the last table at (R y XOR x, R y). This implements (Sv)_i=(Cv)_{Qi}.

For each fixed word store its least cyclic rotation, a binary necklace,
with **all** varying words. To look up any pair, rotate both words
by the same amount that minimizes the fixed word. The initial vector
is constant. Each complete pass, change of coordinates and uniform
normalization commutes with simultaneous rotation. Within a pass all
varying words are present and no access to other rows is needed.
This proves inductively that lookups give the full vector. Ties
between rotations can duplicate entries, which agree by invariance.
The numerator and denominator of every ratio are constant on the same
orbit, so taking extrema over the stored table is exact.

Counting fixed words for each rotation gives Σ_{s=0}^{r−1} 2^gcd(s,r)
divided by r rows, since each orbit contributes r fixed-word incidences.
At H=28 the table has 1182 × 16384 = 19,365,888 entries, compared
with 268,435,456 for the full vector. Four 128-bit tables require
1182 MiB at peak in the audit, plus small indexing arrays.

Reflection J sending site j to 1−j modulo H preserves C and sends Q
to Q⁻¹. Thus JSJ=Q²S agrees with S on rotation-invariant vectors.
However J exchanges the two horizontal passes. Shifting between them
can break reflection symmetry. The actual H=8 witness differs by one
on masks 1 and 2. No reflection quotient is used.

### Twists along the long direction

For fixed H the two-column matrix DC is positive. For any permutation
P of the seam masks, the trace of P(DC)^m divided by ρ(DC)^m tends to
a positive constant by the positive left and right Perron vectors.
There are only finitely many permutations at fixed H, so even varying
P with m leaves the same limiting log count per column. This explains
why the rotated trace has the correct limit for all even lengths
despite its [finite counterexample](cylinders.md#computing-a-cylinder).
It gives no extra limiting data from such seams. A twist around the
short circumference is a different question.

## Integer certificate

The [producer](verification/necklaces.cpp) starts at 2^113 in every
entry and uses 40 iterations. After each of the three passes, shift
right by the bit length of the maximum minus 114, discarding low bits.
The witness can be any positive vector. On the final application,
shift only after the two horizontal passes. These shifts need explicit
error bounds. For a pass output w, shift s and v=floor(w/2^s), put
m=min v. For m>0,

    2^s v ≤ w ≤ 2^s (1+1/m) v.

All remaining maps are nonnegative and linear before rounding.
If the shifts and minima are i,m and j,n and the final scaled image
has extreme ratios a/b and c/d to the input witness, it follows by
propagating the two inequalities and applying Collatz–Wielandt that

    2^(i+j) a/b ≤ ρ(S) ≤ 2^(i+j) (c/d) (1+1/m)(1+1/n).

Each [record](necklace-ratios.txt) contains H, row count, i,m,j,n,a,b,c,d
in that order. Each pass adds at most 2^r terms per component, so
inputs below 2^114 and r ≤ 14 keep even partial sums below 2^128.
The maximum cannot decrease before normalization. Mask shifts use
at most 28 bits and table offsets fit signed 32-bit integers.

The [second implementation](verification/check_necklaces.hpp) takes
the witness as given. It follows right rotations to construct the
orbits, checks periodic rows for consistency, uses subset sums followed
by complementation for the horizontal passes and checks the vertical
sums against the image by the inverse rotation. It checks every ratio
by base-2^32 cross products independently of continued fractions.
A digit product, previous digit and carry sum to at most 2^64−1.
Both implementations share the operator factorization and the
rotational argument.

[Python tests](verification/test_necklaces.py) repeat through H=14
without the quotient and check the overlap with prior certificates.
The [endpoint code](necklaces.py) uses the [rational logarithm](cylinders.md#exact-certificate-and-arithmetic)
and rounds pressures outward to multiples of 10^−34 before applying
(2). The tests verify the pressure inequalities by exponentiating
the grid endpoints. For 0 < x < 17 the positive series through degree
120 has tail bounded by its last term times x/(121−x). Final entropy
bounds are rounded outward to 30 places. The [expected output](expected-necklaces.txt)
records the initial replay. See [results](results.md) for status.
