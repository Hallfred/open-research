# Inverse edge activities and a smaller rectangle cutoff

This is a second derivation of the [moments](proof.md) for the same model,
with separate edge variables used only in formal power series. We recover
the unit-activity entropy by the existing integral. Neither the inverse
series nor the ordinary activity series is evaluated at activity one.

**Main claim.** To recover M_1 through M_K on the honeycomb lattice it
suffices to invert edge marginals in free rectangles with m+n ≤ ⌊K/2⌋+2.
For comparison, the earlier log-partition method uses m+n ≤ K+2. Both
enumerate finite matchings and use translation counts. The new cutoff
comes from eliminating attachments at a vertex in the inverse problem.
The computation uses no log-partition coefficients of rectangles and
does not use the four-diagonal formula.

## 1. A local identity for general finite graphs

Write Z for the matching polynomial in positive activity convention,
so the weight of a matching is the product of its edge variables z_e.
The edge marginal and free-vertex probability are

    p_e = z_e (∂_e Z)/Z,                   q_u = 1 − Σ_{e incident to u} p_e.

All denominators used below have constant term one. The inverse
z_e = p_e B_e exists uniquely over integer formal series in the
independent variables p_f. In fact B_e ∂_e Z = Z after substitution.
At degree j the right hand side and the derivative through degree j
need only B_f of degrees below j because z_f carries a factor p_f.
The constant term of the derivative is one. Thus the degree-j part of
B_e is determined by subtraction alone. This also proves compatibility
with reduction modulo any integer. Setting p_f to zero deletes edge f
in the equations for all surviving edges.

For a marked edge e=uv define the series

    C_e = B_e q_u q_v − (1−p_e).

**Attachment lemma.** Attaching any graph at a single vertex of the
marked graph leaves C_e unchanged, with the same marginals on the
original edges.

To see this, let G be the union of A (containing e) and H with just
vertex w in common. In summing over H, an A-matching gets a factor Z_H
if it leaves w free in A, and Z_{H−w} otherwise. Put b=Z_{H−w}/Z_H.
Hence the marginal law on A uses its original activities multiplied by b
on precisely the edges incident to w. The free probability at w in G
is b times the corresponding probability in that marginal law. This
follows directly by summing configurations leaving w free on both sides.
Every other free probability in A is unchanged. By uniqueness of the
inverse, these effective activities in A are exactly its inverse at the
prescribed A-marginals. If w is an endpoint of e the factor b in the
free probability cancels the division by b in B_e. Otherwise none of
the three factors changes. The identity holds as formal series, including
when the marked variable is later set to zero. Disjoint components
cancel as well.

On a single edge, B_e = 1/(1−p_e), so C_e vanishes. Consider a monomial
of degree j in C_e. Keep only the edges in the monomial **and e itself**,
deleting all others. This leaves its coefficient unchanged. If any
component misses e, or a cut vertex separates off an edge-containing
part away from e, the attachment lemma removes variables present in the
monomial. Its coefficient must then vanish. Thus every nonzero term has
a connected support after adjoining e, with no cut vertex, at least one
cycle and at most j+1 distinct edges. In particular every edge lies on
a cycle. This argument applies to repeated variables too.

## 2. Geometry and translation

A support spanning an a by b rectangle crosses every one of the a−1
row cuts and b−1 column cuts at least twice. A single crossing would
be a bridge. Each edge crosses just one such cut. Consequently

    2(a+b−2) ≤ j+1.

The smallest honeycomb cycle has six edges, so j ≥ 5. With one row or
at most two columns the graph is a forest (each row cut has at most
one edge in the latter case). The code checks these zero conditions.
They apply to contributions with **exact** bounding box after subtraction.

Specialize all p_e to one variable p, the occupancy per **edge**. For
each phase of each rectangle sum C_e separately by the three undirected
axes. In zero-based coordinates, a vertical edge goes down from parity
equal to the phase. A horizontal edge has axis 0 if its left endpoint
has that parity and axis 1 otherwise. Vertical edges have axis 2. These
are the cubic-layer axes of the [walk proof](proof.md).

For each shape and phase, remove all placements of strictly smaller
bounding boxes in increasing lexicographic order. Out of
N=(m−a+1)(n−b+1) placements, ⌈N/2⌉ have even offset and preserve phase,
while ⌊N/2⌋ flip it. This follows by coloring the offset grid starting
even at the origin. The axis label is preserved when the phase is
adjusted. The remainder counts exactly the monomials whose marked
support spans the entire box. The two phase computations can also be
related by reflection. If n is even, reversing columns flips phase and
interchanges the horizontal axes. If m is odd, reversing rows does the
same, since the initial row of a downward edge becomes m−2−i.
Otherwise the code computes both phases directly.

Sum the remainders over all shapes and both phases, **without dividing
by two**. For a fixed axis, every marked support on the infinite lattice
up to parity-preserving translation has a unique bounding box and phase.
Conversely, each such box contribution translates uniquely to a given
fixed edge of that axis by aligning the parity-even endpoints. Thus
this sum is the infinite series C(p) at one fixed edge. Permuting the
three cubic axes makes the three answers equal, which is checked.
At j ≤ K−1 the cutoff in the claim includes every required support.

## 3. Return to the original variable

For common activity t let p(t) be the infinite bulk edge marginal.
Its coefficients stabilize in finite boxes with increasing boundary
distance. Indeed the event e=uv gives marginal t Z_{G−u−v}/Z_G.
Factor the ratio as two successive vertex-deletion ratios. For any
vertex w the ratio Z_{G−w}/Z_G is

    1 / (1 + t Σ_{v adjacent to w} Z_{G−w−v}/Z_{G−w}).

Each further neighbourhood step costs a factor t, proving locality and
uniform bounds on each fixed coefficient at bounded degree. The bulk
value is the same on all edges by symmetry. Applying the finite inverse
identity to these *actual* marginals and taking each coefficient into
the bulk is legitimate by the marked support bound and zero constant
terms. In particular, the finite-box marginals at common activity need
not be spatially uniform.

At either endpoint of a bulk edge q=1−3p. Substitution gives

    t (1−3p)² = p (1−p+C(p)).

This determines p(t) starting with t. The coefficient of order k uses
only earlier p-coefficients on the right of the rearranged equation
p=t(1−3p)²+p²−pC(p). Finally t Z′/Z sums the edge marginals, and there
are asymptotically 3/2 edges per vertex. By (1) of the base proof,

    M_k = 3 (−1)^(k−1) [t^k] p(t),     k ≥ 1.

The factor 3 applies to edge occupancy. No fixed-density interpretation
enters the final entropy.

## 4. Integer implementation and adversarial checks

[The producer](verification/inverse.cpp) builds a directed acyclic
network in row or column order. Bits mark future occupied vertices.
Every path either passes a vertex without a new edge (already occupied
or a monomer), or marks one free forward neighbour when both endpoints
are available. Shifting discards the processed vertex. A matching has
one such path, with weight the product of selected z_e. The only terminal
state is empty. At K ≤ 58 every forward offset fits a 64-bit mask.

For an arc selecting e, multiply the prefix sum at its source by the
suffix sum at its target. Summing over those arcs gives ∂_e Z because
a path uses e at most once and the arc weight is omitted. At each order
the two sweeps use only previously solved activity coefficients on
weighted arcs. Both partition values are compared. Matching the new
coefficient of B_e ∂_e Z = Z gives all activities for the next order.
After the last sweep the code forms the three corrections using
q_u=1−deg(u)p. All of this is unsigned arithmetic modulo 2^64.

The number of reachable states per cut is at most the number of
cut-edge masks. As in the base proof this is O(2^(min(m,n/2))) with
constant slack for the split line. Since m+n ≤ ⌊K/2⌋+2, the bound is
O(2^(K/6)). Each of O(K²) boxes has O(K²) vertices. Quadratic series
products therefore give O(K^6 2^(K/6)) ring operations, and storing both
series at all states of one box takes O(K^3 2^(K/6)) words. These are
asymptotic ring-operation bounds. Wider integers and masks would be
needed for arbitrary orders.

[The consumer](verification/revert.py) does the subtraction and power
series reversion, then recovers ordinary integer moments. To check the
earlier lifting implementation by a different recurrence, start with
x−4 of norm at most 4 on [0,8]. From a monic factor f of degree d and
bound A=2^(d+1) form f²−A²/2 of degree 2d and bound A²/2. Multiply
the factors for the set bits of k. The resulting monic polynomial has
bound 2^(k+popcount(k)), at most 2^62 through k=58. Its integral is
therefore its unique centered residue modulo 2^64. Subtract the known
lower terms to recover M_k exactly. This uses the original support
alone. The bound at 59 already exceeds the half-modulus, so this
particular lifting argument stops here.

As a check on actual finite-series output, [the tests](verification/test_inverse.py)
invert the single hexagon using Z=1+6z+9z²+2z³ and p=z(1+3z+z²)/Z.
Each axis contributes two equal corrections, beginning with −2p^5.
The other phase is a tree with zero correction. The test also reverts
the zero correction against the cubic tree excursion recurrence.
Agreement through 48 with the earlier calculation checks two distinct
expansions. For 49 through 58 the three orientation sums and both
reflection conventions provide internal checks of one derivation.
