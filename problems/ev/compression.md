# How many cars can a notice list require?

Candidate result · 19 December 2026

The subsequent [computer-assisted cover](four.md) extends the exact
worst case to M(4) = 7 without the adjacency restriction.
The later [five-entry construction](five.md) improves the lower bound
below to q+4 for every q ≥ 5. The [exchange lemma](exchange.md)
improves the five-entry upper bound to nine, matching this family.
For five entries the implementation also restores two initial rows
when the first decision is 1 and uses the exchange for four disjoint
suffix pairs when only one initial row is reserved.

For a realizable retained list R and exact horizon T, write N(R,T)
for the smallest fleet size. Let M(q) be the largest such minimum over
all horizons and all realizable lists of length q. We keep the
[common-start model and pair rule](inverse.md). Two fleets with the
same notice requirements can have different total energy and different
feasible command sets. Compression here preserves only the retained
list and the exact horizon.

**Result.** M(0) = 1, M(1) = 2, M(2) = 3 and **M(3) = 6**.
For q ≥ 3,

    q+3 ≤ M(q) ≤ 2q.

For lists whose first two deadlines differ by one the upper bound
improves to 2q−1. In that class the maximum at q = 4 is **seven**.
All upper bounds concern realizable lists. They do not imply that every
abstract list is realizable.

## Adjusting the demand at the first deadline

Fix an integer deadline d ≥ 2. Keep a fleet of later jobs (H,b)
fixed and add one early job with demand x in {1,…,d−1}. Only partners
with H ≥ d+2 and 2 ≤ b ≤ H−2 matter. Suppose at least one exists.
With v = H−b, define

    f(x) = min over these partners of max(1, 2+x−b, 2+d−x−v).

This is the smallest decision index generated at d. For consecutive
demands, each function inside the minimum changes by at most one.
Taking the minimum preserves both inequalities, so |f(x+1)−f(x)| ≤ 1.
Moreover f reaches 1. For any eligible partner choose
x = max(1,d+1−v). Then x ≤ b−1 by H ≥ d+2 and x ≤ d−1 by v ≥ 2.

Consequently the attainable indices are **every integer from 1 to
max f**. If removing some partners leaves at least one, the new
function can only increase pointwise, but still reaches 1. Every
previously attainable index remains attainable, possibly at a different
demand. The same reasoning works when the retained partner giving
the minimum changes along the way.

This yields a practical test for extending a fixed suffix by (k,d),
assuming its retained indices are all greater than k. For k ≥ 2,
the demands giving a value strictly below k for a partner are

    [d+3−k−v, b+k−3] ∩ [1,d−1].

These integer intervals are nonempty since they contain the demands
giving 1. If they cover all demands, extension fails. Otherwise take
any uncovered integer adjacent to a covered one. The one-step bound
forces value exactly k there. For k = 1 choose a point in any interval
computed at threshold 2. With no eligible partner extension always
fails. [prepend_demand](inverse.py) scans sorted intervals in
O(n log(n+1)) operations without expanding the horizon.

## Compression proof

Take any realizing fleet with q ≥ 2. Set p = 1, or take p = 2 when
q ≥ 3 and the first two listed deadlines are consecutive. Reserve the
first p entries for reconstruction. For each remaining entry select
one generating pair, keeping their union. At most 2(q−p) rows survive.
Their deadlines all exceed the reserved deadlines. Add a full job
(T,T) if needed to keep the exact horizon.

Every event among the survivors was dominated by a suffix entry
because it occurs at a deadline beyond the reserved ones. Every
suffix entry still has its witnesses. The full job is inert. The
surviving list is thus exactly the suffix.

For each reserved deadline d, consider the original early witness
demand. Its minimum index against the surviving partners is at least
the prescribed index since none of those partners is new. The late
partner for the final suffix entry remains eligible at d. By the
demand adjustment lemma we can hit the prescribed index exactly with
one new row. When two deadlines were reserved, their gap of one
excludes any pair event between the new rows. Thus we may make the
two adjustments independently. No new row acts as a late partner
of a surviving row.

The resulting fleet uses at most

    2(q−p) + 1 + p = 2q+1−p

rows. For last listed deadline L and T = L+2 the final partner
already ends at T, saving another row in this estimate. The
[implementation](inverse.py) uses the existing deadline sweep to
select the pairs, then at most two interval scans. It uses
O(n log(n+1)) operations and O(n) words of O(log(n+T+1)) bits.
For q ≤ 2 it uses the [closed constructions](inverse.md#complete-two-entry-classification).
It returns the input if reconstruction would give no reduction.

## Sharp cases and limits

The cases through q = 2 follow from the [inverse formulas](inverse.md).
For q ≥ 3 the family with a final drop in lead
[requires q+3 jobs](inverse.md#arbitrary-lengths-when-the-first-decision-exceeds-its-lead).
Thus the upper and lower bounds coincide for q = 3. Specifically
(3,5),(5,7),(7,8) requires six jobs at T = 11. At T = 10 it needs
five, also attaining the shorter-horizon estimate.

For q = 4 with consecutive first deadlines use
(3,5),(4,6),(6,8),(8,9) at T = 12. Its first decision exceeds its
lead and the group starting at deadline 7 has leads 2 and 1. The
same final-drop theorem forces seven jobs. For instance use demands
1 at deadlines 5,6,8,9, demand 7 at 10, demand 9 at 11 and a full
job at 12.

**Why adjustment matters.** The jobs (3,1),(4,1),(5,1),(6,3),(7,5)
give (1,3),(2,4),(4,5). No single deletion keeps this list. The first
three deadlines are necessary, and removing either partner changes
the result. Nevertheless (3,2),(4,2),(5,1),(7,5) works.

**Why recursion needs more information.** A minimum fleet for the
suffix alone may introduce new partners that prevent prepending.
For instance (7,2),(8,1),(11,9) realizes (5,7),(7,8) with three
jobs. At d = 5 its forbidden intervals for k = 3 cover all demands.
The full three-entry list above is feasible with six jobs. The
compression proof selects a subset of an actual realizing fleet,
which is why the original demand remains a valid lower bound on the
new index. It gives no guarantee for arbitrary replacement suffixes.
