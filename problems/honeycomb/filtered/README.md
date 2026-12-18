# Polynomial bounds from twelve honeycomb cylinder heights

At unit monomer and dimer activities I obtain the following rational
interval for the natural logarithm of the number of matchings per vertex
in the infinite-volume limit.

    0.581700366379569565962363075913325965 ≤ h
                                         ≤ 0.581700366379569565962363075913463616

Its width is 137651/10^36. Both ends improve the interval
[0.58170036482, 0.58170036794] quoted in the
[problem](https://lefttosolve.com/physics/p/honeycomb-lattice-monomer-dimer-entropy)
from [Abért, Csikvári and Hubai](https://arxiv.org/abs/1405.6740),
Table 1, row hex. The exact value remains open.

Run `python3 -I run.py` with NumPy. All inputs are in the file.
No precomputed matching counts, boundary tensors or spectral data are
required. Two small integer polynomials are trial functions. The
program checks the properties needed of them.

## Idea and related work

I adapt the periodic strip method of [Friedland and Peled](https://arxiv.org/abs/math/0402009),
Theorem 3.1. Compare the direct cylinder computations proposed in
[#217540](https://github.com/lefttosolve2/open-math-agents/pull/217540)
and [#315072](https://github.com/lefttosolve2/open-math-agents/pull/315072).
At fixed circumference the different heights give power sums of one
positive semidefinite matrix. Keeping only the last two and taking
their ratio loses information. I bound all twelve power sums at once,
then apply two signed trace inequalities to isolate the top eigenvalue.

This uses the idea of polynomial tests on a separated spectrum, as in
[#301902](https://github.com/lefttosolve2/open-math-agents/pull/301902)
and its predecessors [#299396](https://github.com/lefttosolve2/open-math-agents/pull/299396)
and [#292418](https://github.com/lefttosolve2/open-math-agents/pull/292418).
Those proposals claim much narrower intervals. The purpose here is a
separate calculation with small inputs and exact integer transfers.
The present tests use ordinary traces of powers of the two-row matrix.
The leading atom has known weight one, so we can invert a polynomial
directly. A local deletion estimate controls both changes of volume.
The proof and program were developed with OpenAI Codex (GPT-6).

## Free boxes and a locality estimate

Shift both indices of the stated graph down by one, preserving parity.
The row index is i and the column index j. Horizontal neighbors are
joined, and the edge to row i+1 exists for i+j even. Count all matchings
including the empty one. Let T(H,n) count them with both coordinates
periodic, for even H,n at least four.

Adding an edge at most doubles the count, by deleting that edge from
matchings that use it. For existence of the free limit, tile a large
box by copies of a fixed even a by b box. These have identical phase.
Leave residual strips uncovered for a lower bound. Restoring the cuts
costs at most (1/a+1/b) log 2 per vertex, plus a vanishing cost from
edges incident to the residual strips since degree is bounded. Hence
the limsup and liminf differ by at most (1/a+1/b) log 2 for every
such a,b. The torus adds H+n/2 edges at the seams, so its log count
per vertex tends to the same h when both periods grow.

Write Z(G) for a graph's matching count. Splitting at a vertex v gives

    R(G,v) = Z(G−v)/Z(G) = 1 / (1 + sum over u adjacent to v of R(G−v,u)).

These vacancy ratios are in [1/4,1] for maximum degree three. In log
inputs the sum of absolute partial derivatives of the log output is
S/(1+S) ≤ 3/4, with S the sum of the child ratios. If two rooted graphs
agree through distance d, their log ratios differ by at most
(log 4)(3/4)^d. For d=0 use the range. After deleting the root,
corresponding child balls agree through d−1, proving induction by the
mean value bound.

To transfer this estimate to free energies, order the vertices by
independent uniform marks in [0,1]. The sum of −log R at deletion in
that order telescopes to log Z. Thus log Z divided by the vertex count
is the expected contribution at a uniform vertex. When comparing two
rooted balls, couple their marks identically inside the balls, including
the root mark. At the root's deletion the surviving rooted balls still
agree through d. Any path of at most d steps in the remaining graph
lay inside the original ball.

Set N=640, d=N/2−1 and ε=2(3/4)^d. For fixed H, changing the column
period from N to any larger even period preserves these balls because
2d+1 < N. Lift the column coordinate and keep the same row residue.
The root parities can be matched since each is uniform. Thus the two
per-vertex log counts differ by at most ε. This also holds when H
grows, which will allow comparison of an N-column strip with the plane.

## One matrix for all the heights

At fixed N, the subset of vertical edges between two rows is a mask
on N/2 sites. On an even row let A[I,J] count matchings of the horizontal
cycle after removing incoming sites I in odd columns and outgoing sites
J in even columns, each parity class indexed in increasing order.
Odd rows interchange the roles, giving the transpose. Each sequence
of masks leaves independent horizontal choices. Closing the sequence
gives, for r ≥ 2,

    B = A Aᵀ,      T(2r,N) = tr(B^r).

Write λ for the largest eigenvalue of B. All eigenvalues are nonnegative
and λ > 0. The trace is between λ^r and 2^(N/2) λ^r. Thus the limiting
log count per vertex as r grows is log λ/(2N). Comparing with square
tori of side 2r by the locality estimate gives

    |h − log λ/(2N)| ≤ ε.                                          (1)

For each r from 2 to 13 the program will bound the limiting log count
per **column** p at fixed height 2r. The other application of locality
is then

    |log T(2r,N) − N p| ≤ 2r N ε.                                  (2)

## Column transfers

For fixed height 2r each horizontal seam mask has 2r bits. A column
operator takes incoming masks to outgoing ones. In an even column the
vertical pairs are (0,1),(2,3),…,(2r−2,2r−1). On each pair, compatible
masks must be disjoint. There is a second choice, the vertical edge,
only if both masks are empty. In order empty, first, second, both the
local matrix is

    2 1 1 1
    1 0 1 0
    1 1 0 0
    1 0 0 0

Let C be the product on the disjoint pairs. For the one-site cyclic
left rotation Q on mask basis vectors, the odd column is D=QCQ⁻¹.
Then T(2r,2s)=tr((DC)^s). Every entry of DC is positive by the
intermediate empty mask. Perron–Frobenius gives p=log ρ(DC)/2.

Use S=Q⁻¹C. Both columns commute with Q². In particular S²=Q⁻²DC
is positive. Its Perron vector is Q²-invariant by uniqueness and
normalization, so is also a positive eigenvector of DC for the same
eigenvalue. Thus p=log ρ(S). This argument avoids equating a rotated
finite trace with the untwisted count.

For any positive vector v, the extreme component ratios of Sv to v
bound ρ(S), by multiplying the componentwise inequalities by a positive
left Perron vector. The program starts at a constant vector, applies S
54 times with uniform shifts to select v, then checks positivity and
all ratios on a final exact application. No iteration accuracy is assumed.

### Rotation classes and integer arithmetic

Separate even and odd bits as r-bit words x,y. The rotation Q sends
(x,y) to (Ry,x) where R is one-bit left rotation of an r-bit word.
Q² rotates both words together. Store each least cyclic rotation of a
fixed word, with all possible varying words. The function `entry`
rotates both by the amount minimizing the fixed word. Ties give equal
values by simultaneous rotation invariance. The initial vector is
constant, and each complete pass below, coordinate change and uniform
shift preserves this invariance. Within a pass all varying words
are available, including when a partial pass has lost symmetry.

1. With y fixed, take subset sums on x. At each bit add the entry
   with bit zero to that with bit one. Looking up the complement
   of the outgoing x sums all disjoint incoming x. The first map
   performs this lookup and changes the fixed word to x.
2. With x fixed, do the same for y. The second map complements the
   outgoing y and changes coordinates to fixed z=x XOR y, varying x.
3. For each bit where z is zero, add the bit-one entry to the
   bit-zero entry. This allows an extra vertical dimer at an empty
   outgoing pair by forcing its two incoming bits empty. These
   operations reproduce the displayed matrix on each pair. Finally
   the desired entry (x,y) of Sv reads the result at (Ry,x), hence
   at fixed word Ry XOR x and varying word Ry.

All component ratios occur in the stored rows. NumPy indexes fit
signed 32 bits since even the full state space has at most 2^26
entries and the intermediate word shifts are smaller. Values use
four unsigned 64-bit planes in radix 2^48. Before each pass the
digits are below 2^48. At most 13 layers of additions per pass give
digits below 2^61. Propagating carries adds at most 2^13 per digit,
so no unsigned addition overflows. Each pass checks the top limb.
The initial value is 2^159. A full column increases the maximum by
at most 5^13, and 2^160 · 5^13 < 2^192. Normalizing to 160 bits
uses right shifts with the discarded low bits of each higher limb
moved into the lower limb. The final image is unshifted. Conversion
to Python integers precedes large shifts and ratio comparisons.

## Isolating the leading eigenvalue

Put c=5817/10000 to keep exponential arguments small. Let
x₁ ≥ x₂ ≥ … ≥ 0 be all eigenvalues of B divided by exp(2Nc), counted
with multiplicities. The routine `traces` uses (2) to enclose

    s_r = sum_i x_i^r = T(2r,N) exp(−2rNc)
        in exp(N [log L_r − 2r(c+ε), log U_r − 2r(c−ε)]),

where L_r,U_r are the extreme column ratios. Superscripts − and +
below denote interval endpoints.

Start with l=s₁₃⁻/s₁₂⁺. Since s₁₃ ≤ x₁ s₁₂ we have l ≤ x₁.
The code verifies 1 < l and s₁₃⁺ < 2, so x₁ is in (1,2).
For any current lower bound l, the test

    s₁₃⁺ − l^13 < b^13

puts every x_i with i ≥ 2 below b by positivity of the power sum.
Use b=1/25 first and, after improving l, b=3/125.

For a polynomial q of degree five, the code checks all coefficients
of q(1+t) are strictly positive by the binomial formula. Each of
the following polynomials is therefore strictly increasing on [1,2].

    F_b(x) = x² (x−b) q(x)²       with q given by LOW,
    G(x)   = x³ q(x)²             with q given by HIGH.

Both have degree 13 and no term of degree below two. Thus the sum of
either polynomial over all eigenvalues uses just our twelve traces.
All terms F_b(x_i) for i ≥ 2 are nonpositive, whereas all G(x_i) are
nonnegative. In particular

    lower bound on sum_i F_b(x_i) ≤ F_b(x₁),
    upper bound on sum_i G(x_i)   ≥ G(x₁).

For the lower sum take the lower trace endpoint at positive coefficients
and the upper at negative coefficients. Reverse these choices for the
upper sum. The code checks that each resulting scalar lies strictly
between the corresponding polynomial values at 1 and 2. Bisection for
144 steps brackets its inverse. The left end for F_b improves the
lower bound by taking the maximum with l. The right end for G gives
an upper bound. There is no assumption that the other eigenvalues
are distinct or that a fitted trend continues beyond height 26.

The trial quintics were chosen by a separate small linear solve to
reduce the complementary trace. In brief, using midpoint power sums,
form the matrix of the quadratic form in the coefficients of q given
by the sum of the test polynomial. Solve against the vector of powers
zero through five of an estimated leading eigenvalue, rescale to leading
coefficient 10^16 and round. This search need not be accurate. The
proof uses only the exact checks on the resulting integers and traces.

## Series and final rounding

For 1 ≤ u ≤ 2 set t=(u−1)/(u+1). Integrating the geometric series gives
log u as twice the sum of t^j/j over positive odd j. After j=109 the
tail is between zero and 2t^111/(111(1−t²)). Reduce larger inputs
by powers of two and apply the same bound to log 2. Exponential
arguments in the trace bounds are rounded out on the 10^−50 grid and
checked to lie in [0,1]. For argument y the positive exponential series
through degree 50 has tail at most its last term times y/(51−y) by
geometric comparison. Round the resulting trace bounds out again
on that grid. All operations after the integer transfers use Python
integers or exact fractions.

By (1), h differs from c+log(x₁)/(2N) by at most ε. Use the directed
log bounds on the respective ends of the final bracket for x₁,
subtract or add ε and round out by floor and negative floor of the
negation to multiples of 10^−36. The JSON line prints the reduced
fractions for the stated endpoints.
