# A common exponential rate for the cylinder error and monomer correlations

## Claim and scope

Use [the honeycomb model](proof.md#quantity-and-limit) at unit activities
with column x, row y, and the upward edge from (x,y) present for x+y
even. Write Δ_H = p_H − Hh, where p_H is log count per column of the
infinite height-H cylinder and h is bulk entropy per vertex. In the
plane let M_v indicate that v is unmatched. Define

    c_n = |Cov(M_(0,0), M_(0,n))|,
    L_n = Σ_{x in Z} |Cov(M_(0,0), M_(x,n))|.

The proposed theorem is

    lim_{H even → ∞} Δ_H^(1/H)
       = lim_{n → ∞} c_n^(1/n)
       = lim_{n → ∞} L_n^(1/n) = τ.                              (1)

The [uniform estimates](rate.md) put τ in [0.1108, 0.15353].
The reflection calculation below and a separate
[first-arrival argument](ascents.md) narrow this to
**0.133893 < τ < 0.13394938**.
The proof gives no asymptotic prefactor or exact value of τ.
Its dependencies include the earlier [double-cover comparison](winding.md)
and the uniform estimates. The height-28 numerical entropy interval
is independent of (1). See the [prior work discussion](literature.md).

## Locality and cut costs

For a finite set S write w_G(S) = [Z(G−S)/Z(G)]². For any ordering of
S this is the product of squared vacancy ratios in successive vertex
deletions. In graphs of maximum degree three,

    R_v = Z(G−v)/Z(G) = 1/(1+Σ_{u~v} R_u(G−v)) ∈ [1/4,1].

In log inputs the sum of absolute derivatives of the log output is
Σ R_u/(1+Σ R_u) ≤ 3/4. Thus if two rooted graphs agree on the ball
of radius j, the log vacancy ratios differ by at most (log 4) q^j,
q=3/4. For j=0 this is the range bound. The induction follows by
deleting the root, after which corresponding children agree to radius
j−1. The same comparison works with a fixed earlier deletion set when
its membership agrees on the balls. It gives exhaustion-independent
plane limits for w on finite sets, denoted w_∞. In particular the
one- and two-site vacancy probabilities defining the covariances exist.

For a slab of rows 1 through l let its boundary load on sites S be

    D_l(S) = Σ_{(x,y) in S} (q^(y−1) + q^(l−y)).

If two environments, including earlier deletions, agree inside the
slab, compare each factor down to the nearer boundary. The absolute
log change in the squared weight is at most 2(log 4)D_l(S).
For several slabs we may order the sites slab by slab and add the
bounds, comparing with a separate graph for each slab. In the torus
uses below it suffices to agree on the indicated local balls. Horizontal
periods are at least 64 times the corresponding height, and each path
being compared has horizontal span at most five times that height.
Thus, using lifted column coordinates around the path, no periodic
image can enter those balls. Earlier deletions in other slabs lie
beyond the relevant ball.

## Cutting short winding cycles

Take even H ≥ 28 and the torus with N=64H columns. Call a cycle short
if it has odd vertical winding and length less than 5H. Its net height
in the positive orientation is H, since consecutive vertical steps
are impossible and three windings would need 6H steps. Its horizontal
displacement is zero. At each row boundary the number of upward
crossings minus downward crossings is one, by conservation around the
cycle. If u(C) counts boundaries crossed exactly once, the vertical
edge count satisfies

    3H−2u(C) ≤ V ≤ length/2 < 5H/2,    so u(C)>H/4.

Let F_H be the sum of w_G(C) over short cycles using (0,0)→(0,1)
as the sole crossing of that row boundary. Cutting there represents
a cycle by a path from (0,1) to (0,H) inside the slab 1,…,H. The last
site is the upper copy of (0,0). The cut edge is implicit. Its inclusion
makes the length equal to the number of slab sites. In particular F_H
is positive, as alternating unit horizontal runs give such a cycle.

All HN/2 possible upward edges are equivalent by translation. With
A_H = (2/N) Σ_C w_G(C) over all short cycles, counting single crossings
gives

    F_H = (2/N) Σ_C (u(C)/H) w_G(C),     A_H/4 ≤ F_H ≤ A_H.        (2)

The first-moment contribution of short cycles in a two-matching overlay
is N A_H. At most N/2 winding cycles can occur together since each uses
at least 2H sites. The [deletion estimate](winding.md) bounds a length-L
cycle's squared weight by B^L with B=0.3172. Rooting long cycles at
upward steps as in [the rate proof](rate.md), the probability P of
any odd winding satisfies

    2 A_H/N ≤ P/N ≤ A_H + (2B)^(5H)/(2(1−2B)).

The lower bound here only needs the maximum possible simultaneous
count. Now (2B)^5 < 0.103 < 0.1108. From the uniform estimates P/N
is at least 0.77 binom(H,H/2) 2^(−H) (0.1108)^H, and P tends to zero.
Thus the long-cycle term is o(P/N). The same applies to the two
finite-volume errors in [equation (2) of the rate proof](rate.md#reduction-to-cycles).
The exact logarithmic comparison then gives Δ_H ∼ P/(2N).
Consequently F_H and Δ_H differ by at most polynomial factors in either
direction for large H.

## Joining with a uniform loss

Take one cycle in each of the sums F_H and F_K. Stack their cut paths
in rows 1,…,H and H+1,…,H+K using column zero at both joins. Restoring
the two vertical edges produces a cycle counted in F_(H+K). Translations
by even heights preserve the graph. The interiors are in disjoint rows,
lengths add, and the original ordered pair is recovered by cutting at
the specified heights. The slab comparison bounds the weight from below
by the product of the two original weights times

    exp(−2(log 4)(D_H + D_K)).

The boundary load need not be uniformly small for each path. Its
**weighted mean** in F_H is at most 160. To see this, average the
root over all HN/2 edges. For a given short cycle, sum its loads over
the u(C) eligible cuts. Enlarging to all H cuts, each vertex contributes
at most 2/(1−q)=8 in total. The average per eligible cut is therefore
at most 8·5H/(H/4)=160, and translation preserves weights. The argument
also works for K. Jensen's inequality on two independent draws with
probabilities proportional to their weights gives

    F_(H+K) ≥ 4^(−640) F_H F_K.                                  (3)

Hence log(4^(−640) F_(2j)) is superadditive for j ≥ 14. For any fixed
block size k ≥ 14 write a large j as a multiple of k plus a remainder
in [14,14+k−1]. Applying (3) repeatedly and taking the supremum over
k proves the limit despite the missing initial terms. The polynomial
comparison proves the first limit in (1) and the formula

    τ = sup_{even H≥28} (4^(−640) F_H)^(1/H).

The constant is chosen for the proof of existence. It is very inefficient
for numerical lower bounds.

## A uniform estimate for open paths

For any simple path P with l vertices we will use

    w_G(P) ≤ C B^l,                                                (4)

where C is an absolute constant, on the regular bipartite tori and hence
in the plane. To justify applying the cycle bound, first take l even
and at least 56. If the endpoints are adjacent, close the path directly.
Otherwise remove one unused incident edge at each endpoint, and join the
endpoints. They have opposite colors. The two freed neighbors are distinct
and may themselves be path vertices. In two copies of this modified graph,
swap colors in one copy and link each deficient vertex to its counterpart.
The resulting graph is simple, bipartite and cubic and the path vertices
in the first copy support a cycle of length l.

The deletion proof of [inequality (3)](winding.md#an-extension-inequality-for-a-deleted-set-of-cycles)
through the bound B^l uses only cubic degree, bipartiteness and minimum
cycle length for the selected cycles. No embedding assumption is used
there. The new graph has count at most 2^4 Z(G)^2 since four edges
were added. After deleting the first cycle its count is at least
Z(G−P) Z(G)/4, retaining the original first complement and the second
copy with two edges removed. Thus C=64² suffices for these even lengths.
For odd l remove an endpoint from the set being deleted, increasing the
vacancy probability, and allow an extra factor 1/B. Finitely many smaller
lengths are covered by increasing C.

## Identification with the correlation rate

On a finite bipartite graph, for distinct a,b,

    |Cov(M_a,M_b)| = Σ_{simple paths P:a→b} w_G(P).              (5)

The sign is positive for opposite colors and negative for equal colors.
In two independent matchings compare vacancies at both sites in one
sample with vacancies split between samples. Switching the alternating
component of b cancels all terms except paths connecting a to b.
For each such path the endpoint conditions determine the coloring,
leaving Z(G−P)² choices. Odd and even paths give the two signs.
The uniform estimate (4) and at most three initial choices and two
subsequent ones permit passage to the plane by taking larger even tori.
The same bound shows absolute summability over any target row.

For the lower bound on c_H use the cut paths in F_H with the initial
site (0,0) restored. In the plane these are distinct simple paths
ending at (0,H). Restoring that site costs at most a factor 16 in the
squared deletion probability. The slab estimate and the mean load
bound give c_H ≥ 4^(−320) F_H/16 by Jensen. An extra upward edge to
(0,H+1) is available at the end for even H and costs at most another
factor 16. This proves liminf c_n^(1/n) ≥ τ for both parities.

For the upper bound on L_n, paths longer than 5n edges have total weight
O((2B)^(5n)) by (4). Consider a remaining path from row 0 to row n.
For each cut between rows i and i+1, 0 ≤ i < n, put

    D(i) = Σ_{path sites (x,y)} q^min(|y−i|, |y−i−1|).

The sum over cuts is at most 8(5n+1). At least n/4−1 cuts are crossed
exactly once, since 3n−2u ≤ V ≤ ⌈5n/2⌉ for u single crossings. Among these
discard cuts with D(i)>√n, at most O(√n) of them. For large n let a
and b be the first and last retained cuts. Put s=b−a and d=n−1−b.
Then s≥n/4−O(√n). These cuts separate the path into three disjoint
vertex lists in rows ≤a, a+1 through b, and ≥b+1.

By locality the full squared weight is at most exp(O(√n)) times the
product of the three plane weights. For each vertex use the distance
to its nearer separating boundary, with total discount bounded by
D(a)+D(b). Among the a cuts before the first one, all except O(√n)
are crossed at least three times, all by the first piece. Its number
of sites is therefore at least 6a−O(√n). The last piece has at least
6d−O(√n) sites by the same argument. Summing (4) over all lengths
above these thresholds and all simple paths from a fixed start costs
at most exp(O(√n)) (2B)^(6(a+d)) for the two ends together. The
joining edges are determined by the end sites. This bound is uniform
in their positions, so no endpoint constraint is needed.

The middle piece has s rows. Pieces of at least 5s sites cost
O((2B)^(5s)) in total. For the others fix their horizontal displacement
x and translate the incoming edge to (0,0)→(0,1). They end at (x,s),
where x+s is even because the next edge goes up. Call their total plane
weight T. Each has slab load at most 2√n. Stack any two, reflecting
the second horizontally and then translating it by (x,s). The translation
preserves parity and brings the final endpoint to (0,2s). This is an
injection into F_(2s) with weight loss at most exp(O(√n)), again by
the slab comparison. Consequently

    T² ≤ exp(O(√n)) F_(2s) ≤ exp(O(√n)) 4^640 τ^(2s).

There are O(n) displacements and O(n²) choices of cuts. The preceding
sums can all drop compatibility constraints because the weights are
positive. As (2B)^6 < (2B)^5 < τ and a+s+d=n−1, this gives
L_n ≤ exp(O(√n)) τ^n. Together with c_n ≤ L_n this proves (1).

## A numerical lower bound by reflection

For odd n>0 define g_n by summing Cov(M_(0,0), M_(x,n)) over even x.
Each term is nonnegative by (5). Since c_n ≤ g_n ≤ L_n, the nth roots
of g_n tend to τ along odd n.

For n odd reflect across y=n/2. This is a lattice symmetry because a
vertical edge changes direction and its lower site's parity is preserved.
For observables on the lower half the matrix of covariances with their
reflections is positive semidefinite. To prove this, first use free
boxes symmetric about the cut. Conditional on the chosen subset of
dimers crossing the cut, the halves are independent and exchanged by
reflection, including the forced covered vertices. The covariance
matrix is therefore the covariance matrix of conditional expectations.
For fixed finite observables formed from monomer indicators, pass to
the plane by the vacancy limits.

Take the two observables to be sums over the same m consecutive even
columns on rows 0 and −2. Divide by m and let m grow. For each fixed
column separation the fraction of available pairs tends to one, and
(4) permits dominated convergence. Translation by two rows or columns
preserves the lattice. The limiting matrix has rows (g_n,g_(n+2)) and
(g_(n+2),g_(n+4)). Thus the positive ratios g_(n+2)/g_n increase
weakly to τ², the last statement following by taking geometric means.
In particular τ ≥ √(g_7/g_5) ≥ √(g_5/g_3).

### Integer recursion

For a finite graph with root v and marked set D, sum squared vacancy
weights over all simple paths starting at v and ending in D, including
the zero-edge path if v belongs to D. Allow paths to pass through other
marked sites. Call this sum T_v. Factoring the first deletion gives

    T_v = R_v² (1_{v in D} + Σ_{u~v} T_u(G−v)).

For D all vertices the sum is R_v by induction. Consequently the total
mass for any D is at most R_v, and if v is unmarked it is at most
R_v−R_v² ≤ 1/4. The same bounds hold for the plane with finitely
many vertices deleted, either by taking finite partial sums or by
induction on path length for the upper bounds.

[The checker](verification/correlation.cpp) uses the even columns at
rows 3, 5 and 7 as its three marked sets. In a sufficiently large box the
root sums are precisely the contributions to g_3, g_5 and g_7 by (5).
One can also expand (5) directly in the plane. At recursion depth 30
the site is unmarked by parity, with at most two neighbors after
deleting the parent. Bound R by [1/3,1] and T by [0,1/4]. This
includes contributions from paths longer than 30.

Use Q=2^40. Add scaled intervals and round reciprocals and products
outwards. The upper T bound is clipped to the upper vacancy bound.
All inputs therefore stay in [0,Q]. Sums are at most 4Q and products
before division at most 4Q³. Adding less than Q² for a ceiling fits
unsigned 128-bit arithmetic. The array has a one-site margin in both
directions. Each comparison at the root uses integer cross products.

The depth-30 output in units of 1/Q is

    997205091 ≤ Q g_3 ≤ 997205782,
     17872725 ≤ Q g_5 ≤  17873215,
       320422 ≤ Q g_7 ≤    320775.

Since 320422 / 17873215 > (133893/1000000)², the resulting
lower bound is **τ > 0.133893**. This concerns the
exponential base of the error, a different quantity from h.

Run `bash verify-bridges.sh` for the [regression values](expected-correlation.txt)
and [small tests](verification/test_bridges.py) including exhaustive
path identities and reflection minors in free boxes. With
`CHECK_CORRELATION=1` a [Python replay](verification/correlation.py)
also recomputes every endpoint using arbitrary precision and a mask
of earlier deletions relative to the current root. At remaining depth
d, only vertices reachable in d steps matter. The displacement mask
for this ball is the origin together with the three translates of the
ball of depth d−1 for the opposite parity. The stride is 61, so all
displacements within depth 30 have distinct positions. The two
calculations share the same truncation argument and rounding scheme.
