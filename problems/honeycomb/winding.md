# The cost of winding around a honeycomb cylinder

The local candidate for the [unit-activity entropy](proof.md#quantity-and-limit)
in natural-log units per vertex is

    0.581700366379569565962363058945 ≤ h ≤ 0.581700366379569565962363076735.

Use `bash verify-necklaces.sh` for the full replay. We use only the
height-28 column pressure interval from the [rotation calculation](necklaces.md)
in the final inequality. No matching moments are enumerated. This proof
bounds the correction to **both** endpoints of a single cylinder by
comparing two independent matchings with a matching on its double cover.

## From a finite probability to the bulk

Fix H=28, N=1024. Write G for the H by N brick-wall torus, G' for
the 2H by N torus, Z for the number of matchings, f for log count per
vertex, and p_H for limiting log count per column. Let P be the probability
that the overlay of two independent uniform matchings of G contains a
simple cycle with odd vertical winding number. Doubled edges are separate
components. By the projection argument of [Csikvári, Lemma 4.2](literature.md#winding-cycles--2026-12-18),

    Z(G') / Z(G)² = 1−P,       f(G)−f(G') = −log(1−P)/(2HN).       (1)

Indeed G' is the two-sheeted cover exchanging sheets at the vertical
seam. Projecting a matching gives paths, doubled edges and even cycles.
A doubled edge has one lift. For a path, either starting sheet works
and each successive edge must use the other copy at the common vertex.
For a cycle the switches at vertices cancel in parity. Both starts work
if the number of seam crossings is even, neither works otherwise.
The trivial cover counts pairs of matchings and allows both starts on
every cycle. In particular a specified simple cycle C occurs with
probability 2[Z(G−C)/Z(G)]² where deletion removes all cycle vertices.

The [path lifting and polynomial tail argument](necklaces.md#what-can-multiple-heights-prove)
gives |f(G)−p_H/H| ≤ s = 4/(N 2^N). Compare G with longer tori of
the same height. Any new collision must travel N columns, so their
simple path trees agree through depth N−1. Each log integral has
tail at most 2/(N 2^N). Likewise |f(G')−h| ≤ t = 2/(2H 4^(2H))
since the first possible vertical collision requires 4H steps.
For the lower estimate use f(G') ≥ h directly. Double each circumference
successively.
Every doubling is a bipartite two-lift, so the per-vertex pressure
cannot increase by the same projection argument, and the limit is h.

Hence for 0 < P₋ ≤ P ≤ P₊ < 1,

    P₋/(2HN) − s ≤ p_H/H − h ≤ P₊/((1−P₊)2HN) + s + t.           (2)

Here x ≤ −log(1−x) ≤ x/(1−x) for 0 ≤ x < 1. It remains to certify
the probability bounds.

## An extension inequality for a deleted set of cycles

Let S be one or more vertex-disjoint even cycles, each of length at
least 56. Write L for their total length. Each site has one spare edge.
Let c count spare edges internal to S, including edges connecting distinct
cycles. Call these chords. The other spare edges run to outside vertices
v with m_v neighbors in S, called contacts when m_v > 0.

Put A=1.432. Give each cycle, independently, its matching distribution
with monomer weight A and edge weight 1. A site left free in this
auxiliary matching is available. A cycle of length l has total weight
λ^l + λ^(−l), with λ the positive root of λ²=Aλ+1. This follows from
the trace of the l-th power of the matrix with rows (A,1) and (1,0).
Differentiating in A gives availability probability

    p_l = A/√(A²+4) · (1−λ^(−2l))/(1+λ^(−2l)).

Thus p₋=0.58216 ≤ p_l ≤ 0.58217=p₊. Two sites on opposite bipartite
classes are jointly available with probability at least the product
of their marginals, and sites on the same class with probability at
most the product. To see the signs, compare two independent samples.
Impose availability at both sites in the first sample or at one site
in each sample. Exchange colors on the alternating component of the
second site to pair the two events, unless both sites are endpoints of
one alternating path. Isolated sites can be left unchanged. The exchange
preserves weight. The exceptional paths have odd length for the joint
event and even length for the split event, proving the signs.

Fix the sampled cycle edges. Each chord with two available ends gives
two choices, independently, since spare edges form a matching on their
cycle ends. In F=G−S, give each outside v monomer weight 1+k_v, where
k_v counts available neighbors in S. An uncovered v may stay uncovered
or use one of those k_v edges. Consequently Z(G)/Z(F) equals the product
of the auxiliary cycle totals times the expectation of

    2^(number of usable chords) · Z(F;1+k)/Z(F;1) · A^(−number available).

We lower bound the log of this expectation by the expected log.
Each chord costs at most 2p₊ log A − p₋² log 2 after accounting for
both of its endpoints. The next step pays for the remaining sites.

### Outside vertices

For a graph with monomer weights a ≥ 1 write R_v = Z(F−v)/Z(F).
Deletion at v gives

    R_v = 1 / (a_v + Σ_{u adjacent to v} R_u(F−v)).

Raising a_v from 1 to 1+k_v multiplies Z by 1+k_v R_v evaluated
just before the change. First change all vertices with m_v ≥ 2.
Then change the single contacts in a uniformly random order independent
of the sampled edges. We bound the expected log gain.

* For m_v=3, v is isolated and 1+k ≥ A^k for 0 ≤ k ≤ 3.
* For m_v=2, R_v ≥ 1/2. The gain in log is at least
  k_v log(3/2) − 1_{k_v=2} log(9/8). The two sites lie on the same
  bipartite class, so Pr(k_v=2) ≤ p₊ E[k_v]/2. Thus the expected gain
  covers E[k_v] log A.
* For m_v=1 condition on the attached site being available. The log
  gain is g(X)=log(1+1/(1+X)), with X the sum of the two neighbor
  ratios in F−v. This function is decreasing and convex for X ≥ 0.
  We next bound each conditional mean ratio by q=3/4−9p₋/56.

For a neighbor u of v in F there are 2−m_u further neighbors in F−v.
Each contributes at least 1/3 to the denominator of R_u(F−v), since
after deleting u its weight plus remaining degree is at most three.
If m_u=0 this gives R_u ≤ 3/5. If m_u=1 the bound is 3/4, improving
to 3/7 when u already has its weight increased. That happens with
conditional probability at least p₋/2 by opposite-class correlation
and the random order. This gives q. If m_u=2 it has already been
processed, so R_u = 1/(1+k_u) ≤ 1−k_u/3. Both attached sites are
opposite to v's attached site, giving conditional mean at most
1−2p₋/3 ≤ q.

Jensen's inequality now gives a gain of at least g(2q) ≥ log A
conditional on availability at a single contact. If one neighbor
has m_u=0 the gain is at least g(q+3/5) ≥ log 1.443. Let D count
single contacts with at least one such neighbor. Combining all terms,

    [Z(F)/Z(G)]² ≤ W^L (B/W)^(2c) J^D,                            (3)
    W=0.2641,   B=0.3172,   J=0.9912.

In detail λ^(−2) ≤ W, exp(2p₊ log A−p₋² log 2) ≤ B/W, and
(A/1.443)^(2p₋) ≤ J. [The checker](winding.py) verifies the numerical
inequalities by rational operations and the [log series](cylinders.md#exact-certificate-and-arithmetic).
Since 2c ≤ L, B^L always suffices.

## Upper bound by rooted walks

Orient a winding cycle for positive vertical displacement. It has at
least H upward steps. Root at such a step. There are HN/2 choices for
the upward edge, all equivalent by translation. Thus the factor two
in each cycle probability and division by at least H possible roots
give a factor N multiplying the rooted sum at one fixed edge.

For L ≤ 192 the lifted horizontal displacement must vanish. Let n_L
count nonbacktracking walks starting with that edge and ending at
column zero and a positive odd multiple of H in height. This overcounts
simple cycles. Start with the prescribed first step and the two legal
second steps. For later lengths take all one-edge extensions and
subtract twice the counts two lengths earlier, since each such prefix
has two allowed next edges that can then be immediately retraced.

### Geometry for short simple cycles

Write V and K for the numbers of vertical and horizontal edges.
Each row is visited and contains disjoint horizontal runs separated by
gaps. There are V runs in total, all of positive length. Indeed two
successive vertical edges would backtrack. In every row some gap has
at least four unoccupied sites. Otherwise that row would contain at
most L cycle vertices and at most 3L/2 unoccupied sites, whereas
N > 3L. Horizontal chords can only cross gaps with no unoccupied
sites, giving at most V−H such chords. Both ends of a vertical chord
are internal to runs, so there are at most (K−V)/2 vertical chords.
Thus c ≤ L/2−H = b.

At each end of one large gap per row, examine the first two outside
vertices. The first is a single contact with the second as a neighbor
having no cycle neighbors, unless one of the two vertices has a
vertical edge into the cycle. Every such exception uses a different
internal run vertex. Hence D ≥ max(0,2H−(K−V)) ≥ max(0,2H−2b).
Equation (3) gives the uniform bound

    J^max(0,2H−2b) M,     M = W^(2H) B^(2b).

### Averaging the chord cost on monotone cycles

When V=H, all vertical steps are upward. The successive runs have
odd lengths 1+2b_i, with Σ b_i=b. Conversely any such signed runs
summing to zero displacement give a rooted simple cycle. Each row
occurs once and the runs are shorter than N. If j of the b units
are on positive runs, their number is s=H/2+b−2j. Thus the number
m_L of monotone cycles rooted at the chosen edge is the sum over
0 ≤ j ≤ b with 0 < s < H of

    binom(H,s) binom(j+s−1,j) binom(b−j+H−s−1,b−j).

There are no horizontal chords. Across a vertical cut the two runs
can have at most min(b_i,b_{i+1}) extra vertical edges between them,
since each run has b_i interior sites of each parity. This is at
most b_i b_{i+1}. Under uniform counting of these signed runs,
permuting the rows preserves the displacement condition. Therefore
the mean chord count is at most b(b−1)/(H−1), by averaging the sum
of consecutive products over distinct ordered pairs. It is also
at most b. The convex cost W^L(B/W)^(2c) lies below its secant on
[0,b]. For b>0 the mean cost is bounded by

    W^L + min(1,(b−1)/(H−1)) (M−W^L).

At b=0 use W^L. Substitute this mean for the m_L monotone walks and
use M for the other n_L−m_L walks, retaining the common J factor.
Beyond length 192 use at most 2^(L−1) rooted walks and B^L, with
total tail (2B)^193/(2(1−2B)). Multiplying the sum by N and using
the union bound gives P₊.

## Lower bound from shortest cycles

There are R = (N/2) binom(H,H/2) shortest cycles, by the same rooting
count with exactly H choices of upward root. Every row contains two
adjacent cycle sites. Each has a vertical cycle edge and its spare
horizontal edge goes to a distinct outside vertex of degree two in F.
There are no chords. In the outside calculation each weight increase
has R_v ≤ 3/5, since each of its two neighbors contributes at least
1/3. Thus Z(G)/Z(F) is at most the cycle partition function z_{2H}
with monomer weight 8/5, by summing over cycle matchings. Compute
z_0=2, z_1=8/5, z_j=(8/5)z_{j−1}+z_{j−2}.

Distinct cycles sharing a vertex cannot both occur in an overlay.
For two disjoint shortest cycles the probability is at most 4 B^(4H)
by (3) on their union, allowing all chords between them. The first
two inclusion-exclusion terms therefore give

    P₋ = 2R/z_{2H}² − binom(R,2) 4 B^(4H).

The correction p_H/H−h in (2) lies between 1.6498 × 10^−30 and
1.7746 × 10^−26. The replay uses the exact rational expressions in
(2), then rounds outward once at 30 decimal places.

[Tests](verification/test_winding.py) check (1) by enumerating seam-odd
cycles on a 4 by 4 torus including disjoint pairs, check (3) by direct
deletion on a 6 by 8 torus with chords and shared contacts, recompute every walk
count by tracking last directions, and check the composition formula
by independently appending signed runs. The tests share the geometry
and do not constitute independent mathematical review.
