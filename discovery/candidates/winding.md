# When does the spatial Poisson approximation break down?

**Candidate problem · 29 December 2026 · Statistical mechanics.** Developed
in the [honeycomb programme](../../problems/honeycomb/README.md). This
is a proposed question with a partially worked approach. Novelty is open.

**Candidate disproof · 29 December 2026.** The [wall and range argument](../../problems/honeycomb/spatial-threshold.md)
proposes a sharp replacement with $N\sqrt H\,\Delta_H^2$. Its
Section 4 gives a counterexample and a test using just the observed
columns. Review the argument before treating this question as resolved.
The original statement below is preserved for comparison.

## Why it matters

Imagine measuring the number of winding loops in an entire sample and
concluding that the loops occur independently. A second instrument records
each loop's position. When can those two measurements give fundamentally
different impressions of the same system? A sharp answer would give a
test of the independent-defect model and a criterion for when a spatial
measurement adds information.

## A testable statement

On an even $H$ by $N$ periodic honeycomb lattice, overlay two independent
uniform matchings. Count simple cycle components winding an odd number
of times vertically. Mark each cycle at the first occupied column after
the gap in its horizontal projection. Mark at zero if it visits every
column. Let $\Xi_j$ count marks in column $j$. Use the
[pressure correction](../../problems/honeycomb/boundary.md)
$\Delta_H=p_H-Hh$ at unit activities.

**Prove or disprove the following sufficiency statement.** For every
sequence $H\to\infty$, $N\ge100H$, does $N\Delta_H^2\to0$ imply

$$
d_{\rm TV}\!\left(\mathcal L((\Xi_j)_{j=0}^{N-1}),
\bigotimes_{j=0}^{N-1}\operatorname{Pois}(2\Delta_H)\right)\to0\,?
$$

A disproof should exhibit a sequence and a family of observable events
with a probability gap bounded away from zero. Distinguish a failure
caused by the choice of mean from a genuine failure of independence.
For the latter, seek a lower bound uniform over product Poisson laws.

## What narrows the problem

- [Spatial estimate](../../problems/honeycomb/spatial.md). A proposed
  argument gives sufficiency under $NH4^{-H}\Delta_H\to0$ and controls
  the scalar count at its true mean at every width.
- [Exclusion](../../problems/honeycomb/exclusion.md). Geometry forbids
  repeated and adjacent starts except for a negligible tail. Subject
  to the proposed arguments, the condition in the question is necessary
  even after optimizing the individual means.
- [Prior work](../../problems/honeycomb/literature.md). Hard-core
  obstructions to Poisson approximation already occur in Barbour and
  Brown. Here an effective exclusion rule follows from topology and
  local degree. The distribution on allowed configurations may be far
  from uniform. Search also for rare polymer contours, low-density
  cluster expansions and topological defects on long cylinders before
  advancing any originality claim.

## Progress on 29 December 2026

The [first calculation](../../problems/honeycomb/contact.md) sums over all
shapes with explicit tail errors. The separation-two ratio is about
2.12, 1.85 and 1.59 at heights 4, 6 and 8 respectively. This neither
establishes nor excludes cumulative effects at growing separations.

The [two-point criterion](../../problems/honeycomb/pair-criterion.md)
proposes a sharper target. At reference width $256H$ retain loops of
length at most $12H$ and let $g_d$ be the probability of a joint mark
at separation $d$ divided by the squared marginal. Subject to that
argument, the sufficiency question is equivalent to whether

$$
\sum_{d=1}^{40H}\frac{(g_d-1)^2}{g_d+1}
$$

is uniformly bounded in height. A [second argument](../../problems/honeycomb/pair-distance.md)
asks for the full limiting error at the transition. The [range estimate](../../problems/honeycomb/pair-chaining.md) and
[near-minimum estimate](../../problems/honeycomb/spatial-threshold.md)
now give order $\sqrt H$ for this sum. The critical profile and
its limiting Poisson distance remain to be identified. The
[directional inequality](../../problems/honeycomb/tilt.md) also strengthens
the earlier sufficient condition.

## First pilot (historical plan)

1. Fix $N=100H$ to study local pair weights, with an error bound before
   extrapolating to longer samples. Compute the joint probability of
   starts at 0 and 2. For a prescribed disjoint pair $C,D$ its weight
   is $4[Z(G-C-D)/Z(G)]^2$. Sum first over a restricted range of
   spans. Count each geometric loop once. For all proper arcs, exclusion
   gives uniqueness at each mark. Bound or exclude full-projection loops.
2. Compare that sum to the **square of the unrestricted one-point
   probability**. A growing ratio for two prescribed shapes relative
   to their far-separated counterparts says little about this quantity.
   Track the omitted weight explicitly. A restricted sum is a lower
   bound and cannot establish absence of an effect.
3. If an enhancement survives, count occurrences in separated windows.
   Give a second moment or coupling bound before turning an expected
   excess into a probability gap. Otherwise study the integrated
   deviation over separations comparable with the typical loop span.
   A pointwise pair estimate alone cannot prove a point-process limit.

Start at heights 4 and 6 with bounded spans. The existing 16 short
checks run on a laptop in seconds. Treat one CPU-hour and a few GB as a
pilot estimate, measure the actual growth first and reassess before
scaling. Store experimental enumeration separately from exact replays.
Validate on small graphs by a second deletion or transfer method.
A useful intermediate result would already be an interval for the
two-column separation probability including the omitted tail.
