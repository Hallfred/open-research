# Two-sided finite-height estimates for honeycomb cylinders

Use the [brick-wall model](proof.md#quantity-and-limit) with both activities
one. Let p_H denote the infinite-cylinder log count per column and h the
bulk natural log count per vertex. For every even H ≥ 28 put
b_H = binom(H,H/2)/2^H. The proposed bound is

    0.38 b_H (0.1108)^H ≤ p_H − Hh ≤ 0.51 b_H (0.15353)^H.         (1)

In particular the excess is strictly positive. For the per-vertex error
divide both sides by H. The two bases differ. A separate
[argument by joining paths](bridges.md) addresses existence of the
exponential rate. The upper bound
improves the [polynomial tail estimate](necklaces.md#what-can-multiple-heights-prove)
2/4^H by a factor above 22 million at H=28. The [path replay](paths.md)
uses a finer calculation specific to H=28.

The proof below uses no measured cylinder pressures. Run
`python3 problems/honeycomb/rate.py` to check the rational inequalities.
It imports the fixed local estimates in [winding.py](winding.py).

## Reduction to cycles

Take the auxiliary torus to have N=64H columns and let P be the chance
of an odd vertical winding cycle in two independent matchings.
[The double-cover identity and finite-length comparison](winding.md#from-a-finite-probability-to-the-bulk)
give, with Δ=p_H−Hh,

    P/(2N) − 2^(−64H)/16 ≤ Δ
        ≤ P/(2N(1−P)) + 2^(−64H)/16 + 16^(−H).                   (2)

The constants of [the deletion inequality](winding.md#an-extension-inequality-for-a-deleted-set-of-cycles)
apply unchanged. Its only length assumption is a minimum cycle length
of 56, satisfied since a winding cycle takes at least 2H steps. Use

    W=0.2641,   B=0.3172,   J=0.9912.

For a winding cycle C with L=V+K ≤ 8H edges (vertical and horizontal
respectively), the [large-gap argument](winding.md#geometry-for-short-simple-cycles)
uses just N>3L. It gives at most L/2−H chords and at least 2H−K+V
improved contacts. Hence

    [Z(G−C)/Z(G)]² ≤ (W J/B)^(2H) (B J)^V (B/J)^K.              (3)

The inequality holds even when the contact lower bound is negative.
Beyond length 8H use B^L. Orient for positive winding and root at an
upward step. As in the fixed-height proof, summing squared ratios at
one fixed root bounds P/N from above, since each cycle has at least H
such roots. For a family with exactly H upward steps this conversion
is exact for the sum of single-event probabilities divided by N.

## Upper estimate by summing runs

The vertical steps are separated cyclically by horizontal runs, each of
positive length and constant direction. For length at most 8H there
is no horizontal wrap. For fixed run lengths the signs must sum with
those lengths to zero. The positive subsets all have the same weight
and form an antichain under inclusion. Each subset of size j occurs
as a prefix in j!(V−j)! permutations, with at most one such prefix per
permutation. The fraction of admissible sign assignments is therefore
at most binom(V,V/2)/2^V ≤ b_H since V is even and V ≥ H.

Set z=B/J. With both horizontal signs counted, a vertical step and
the following run have total weight a=2 B²/(1−z²) for odd lengths
and e=az for even lengths. An odd run preserves vertical direction
and an even run reverses it. Track net height by x. For paths starting
upward whose next vertical direction at closure is upward, the matrix
and generating function are

    M(x) = [ a x    e x ]
           [ e/x    a/x ],

    Σ_{j≥0} (M(x)^j)_{++} = (1−a/x) / (d−a(x+1/x)),
    d = 1+a²−e².

This sums over arbitrary runs, relaxing simplicity and the length cutoff.
The bound b_H applies to the original sign-restricted paths before
relaxation. The series converges absolutely on the unit circle since
a+e<1. Write u for the smaller root of a u²−d u+a=0. The coefficient
of x^m in the reciprocal denominator is u^|m|/√(d²−4a²), by multiplying
out the two geometric series in ux and u/x. Thus the sum over m=H,3H,...
in the displayed generating function is

    (1−au) u^H / (√(d²−4a²) (1−u^(2H))).

The length tail has at most 2^(L−1) choices at length L. Combining with
(3) gives

    P/N ≤ b_H [(W J/B)² u]^H (1−au)/(√(d²−4a²) (1−u^(2H)))
          + B (2B)^(8H)/(1−2B).

Bracketing u between 0.225413 and 0.225414 gives (W J/B)²u ≤ 0.15353
and (1−au)/√(d²−4a²) ≤ 1.006.

## Lower estimate from monotone cycles

Consider H upward steps with signed horizontal runs of lengths 1, 3
or 5 and total displacement zero. Each visits each row once, hence
forms a simple cycle. Write L=2H+2t, where t sums the extra pairs in
the runs. We claim

    Z(G)/Z(G−C) ≤ z_L(8/5) (35/32)^(2t),                       (4)

where z_L(A)=λ^L+λ^(−L), λ²=Aλ+1 and λ>0. To see this, fix a matching
of the cycle edges. Allocate a factor 8/5 to each available site.
Every chord with two available ends has two choices covered by the
two allocated factors. An outside site can contact at most two cycle
sites, at most one horizontal and one vertical. A double contact uses
a vertical edge to an internal vertex of a run, so there are at most
2t of them. As in the [outside-vertex argument](winding.md#outside-vertices),
a single contact contributes at most 1+3/5 when activated. For a double
contact its one remaining neighbor contributes at least 1/3 in the
deletion formula, so the ratio before activation is at most 3/4.
With two available sites the multiplier is at most 5/2 ≤ (8/5)², and
with one it is at most 7/4=(8/5)(35/32). Summing proves (4).

For A=8/5 one has w=λ^(−2) > w₀=0.231 and w<1/2. Define
r=w₀²(32/35)^4, D=1+r+r² and α=2w₀²D. The sum of squared ratios
over the prescribed rooted family is at least

    α^H Pr(X_1+...+X_H=0) / (1+2^(−2H))²,

where the independent variables take each sign of 1,3,5 with respective
probabilities 1/(2D), r/(2D), r²/(2D) per sign. Indeed (4) bounds
each squared ratio below by w₀^(2H) r^t/(1+2^(−2H))².

Write σ²=(1+9r+25r²)/D. By integrating the H-th power of the
characteristic function φ over a period, only zero displacement survives.
Since H is even and all steps odd, the probability is
(2/π)∫₀^{π/2} φ(θ)^H dθ. We have φ(θ) ≥ 1−σ²(1−cos θ) from
|sin(kθ/2)| ≤ k |sin(θ/2)|. Restrict the integral to the arc defined
by sin(θ/2)=sin(v/2)/σ for 0 ≤ v ≤ π/2. There φ(θ) ≥ cos v ≥ 0,
and dθ/dv ≥ 1/√(2σ²−1). The corresponding integral of cos^H v
is b_H after normalization, giving probability at least 0.78 b_H.

For intersections of two disjoint cycle events use 4 B^(L₁+L₂)
from the union deletion inequality. Events sharing a vertex are
incompatible. Dropping the displacement constraint bounds the sum of
2 B^L over the family by N β^H, with β=2 B²(1+B²+B⁴). Subtracting
at most half its square for all pairs gives

    P/N ≥ 0.78 b_H α^H/(1+2^(−2H))² − 32H β^(2H).

## Uniform constants

[The arithmetic check](rate.py) uses α ≥ 0.1108 and
1/(H+1) ≤ b_H ≤ 1. After division by the indicated exponential
bounds, all polynomially weighted remainders are bounded by constants
times H s^H or (H+1) s^H with 0<s<1/2. These decrease for H≥28,
so the checks at 28 give, uniformly,

    0.77 b_H (0.1108)^H ≤ P/N ≤ 1.01 b_H (0.15353)^H,    P < 0.001.

In (2) the horizontal remainder costs at most 0.001 b_H (0.1108)^H
and the lifted remainder at most 0.001 b_H (0.15353)^H. Substitution
proves (1). All constants are rational. The fixed-height tests exercise
the underlying identities. The uniform argument remains a candidate
for independent review.
