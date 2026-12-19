# Four requirements need at most seven cars

Computer-assisted candidate proof · 19 December 2026

Use the [common-start model](proof.md#model-and-quantifiers) and
[retained-list characterization](inverse.md#notation-and-the-two-restrictions-on-later-jobs).
For four realizable requirements let L be the last listed deadline.
The candidate upper bounds on the minimum number of jobs are

| Exact horizon T | Upper bound | Example attaining it |
|---|---:|---|
| L+2 | 6 | (3,5),(4,6),(6,8),(8,9) at T = 11 |
| T ≥ L+3 | 7 | The same list at every T ≥ 12 |

Thus **M(4) = 7**. Sharpness follows from the
[final-drop theorem](inverse.md#arbitrary-lengths-when-the-first-decision-exceeds-its-lead).
In the example the leads are 2,2,2,1. The last two requirements need
partners at 10 and 11. A later exact horizon needs another row.

The result concerns the smallest fleet with the specified **information
requirements**. Energy totals and sets of feasible profiles may change.
The proof uses integer-set software for one universal inclusion below.
It depends on the prior mathematical reductions and awaits independent
review.

**Follow-up.** The [second replay](four-smt.md) uses Python difference
constraints and Z3. Both implementations now also support a 40-family
proof without the reduction for 2a ≥ d. The original 104-family
argument below remains reproducible.

## 1. Reduce to seven jobs at the shortest horizon

By [horizon transfer](inverse.md#changing-the-exact-horizon-for-a-general-list),
any realizable list can be realized at T = L+2. Once we have six
or fewer jobs there, adding a full job at any larger T suffices.
We therefore work at L+2 throughout the inclusion.

Write the four entries as (a,d),(b,e),(c,f),(m,L). Suppose no
realization with at most six jobs exists at this horizon.

- If a = 1, remove that entry. Three entries at their shortest
  horizon need at most five jobs by [compression](compression.md).
  Restore one job by [slot-1 removal](inverse.md#removing-an-initial-decision-at-slot-1).
- If 2a ≥ d then the [strict case](inverse.md#arbitrary-lengths-when-the-first-decision-exceeds-its-lead)
  or the [boundary case](boundary.md) gives at most six.
- If e = d+1, two independent adjustments in the compression proof
  give at most six, since a terminal partner is already present.

Each case contradicts the supposition. Consequently

    2 ≤ a < b < c < m,    2a < d,    d+2 ≤ e < f < L,
    b < e,    c < f,    m < L.

Keep one generating pair for each of the last three entries and adjust
the first demand by the [interval lemma](compression.md#adjusting-the-demand-at-the-first-deadline).
The pair for L supplies the exact horizon. The three pairs must use
six distinct rows or this construction already gives at most six
jobs in total. With the adjusted first job there are exactly seven.
Moreover in this fleet **no other partner can give the same index
for one of the three selected early rows**. Otherwise use that pair
instead. Its partner is already among the other five suffix rows,
since the first deadline is earlier. Keep the new witness union and
adjust the first demand again. The union has at most five rows and
still contains a partner at L+2.

## 2. Necessary integer conditions

Use lower-case l for L in the code. The 17 integer coordinates are
the eight target coordinates in the order a,b,c,m,d,e,f,l followed
by x,y,z,w,p,r,t,h,i. The seven jobs in (deadline,demand) notation are

    (d,x), (e,y), (f,z), (L,w), (h,p), (i,r), (L+2,t).

The last three rows are the respective partners of the second,
third and fourth rows. Their deadlines satisfy e+2 ≤ h ≤ L+2 and
f+2 ≤ i ≤ L+2. The first four demands are positive and strictly
below deadline. Each partner has at least two charges and two idle
slots. For an eligible ordered pair (D,X),(H,Y), write

    K = max(1, 2+X−Y, 2+(D−X)−(H−Y)).

Eligibility requires H ≥ D+2 and 2 ≤ Y ≤ H−2 since all rows are
nonfull. As the deadline gap is at least two, if one nonconstant
term equals an index ≥ 2 the other is smaller. This gives the
following conditions for the designated pairs.

    y−p = b−2   or   (e−y)−(h−p) = b−2,
    z−r = c−2   or   (f−z)−(i−r) = c−2,
    w−t = m−2.

For the final line we may complement all seven rows, exchanging
demand and idle counts while preserving every event.

For every other eligible ordered pair impose the following tests.

- At the first early row require K ≥ a. We may omit the requirement
  that some pair attains equality. Enlarging the necessary set is safe.
- At the next three early rows require respectively K > b, K > c,
  K > m by the alternative-partner argument.
- For an early row at h or i require (D ≤ f and K ≥ c) or
  (D ≤ L and K ≥ m). Both possible early deadlines exceed e, so
  this is exactly domination by a listed entry.

These conditions define the set U in
[necessary()](verification/four_cover.py). Every hypothetical
counterexample supplies a point in U. There is no upper limit on L.

## 3. Sufficient families from concrete examples

The [certificate](verification/four_fleets.json) contains 104 small
fleets. Each induces a family of realizations, potentially at much
larger deadlines. A seed determines **which comparisons to impose**.
The numbers in the seed do not bound any target coordinate.

1. Select an early witness for each listed deadline and place those
   four rows first. Set their symbolic deadlines equal to d,e,f,L.
   Each extra row keeps its signed offset from a nearest listed
   deadline in the seed. Break ties by the expression's lexical order.
   Introduce one free integer demand per row, strictly between zero
   and its symbolic deadline. Bound extra deadlines by L+2.
2. For each ordered pair that was ineligible in the seed, preserve
   a reason for ineligibility. Keep a gap of at most one, or keep the
   later job's demand or idle count equal to one.
3. For an eligible seed pair, take the first listed deadline reaching
   its early deadline. Keep that upper bound on its symbolic early
   deadline. Require one of the two nonconstant terms giving K to
   reach at least the associated target index. Use the demand term
   when the earlier demand is at least the later one, otherwise the
   idle term. In the latter case the demand term is at most one.
4. For a designated early row whose seed pair attained its target,
   impose equality on that term and preserve eligibility. This
   supplies a witness at each target, including a partner at L+2.
   All other eligible events are dominated by step 3.

The resulting inequalities suffice. The checker also audits every
unprojected family over the target domain using a different formula.
For an eligible pair and threshold k ≥ 2,

    K ≤ k  iff  2−k ≤ Y−X ≤ H−D+k−2.

Strict inequalities on both sides test K < k. The audit checks row
bounds, the exact horizon, coverage of each target by an eligible
pair with K ≤ k, and absence of any stronger event. For the latter,
an early deadline beyond the preceding listed deadline requires
at least the next decision index. An event beyond L is forbidden.
This comparison uses the same arithmetic library as the main replay.

Project away the free demands over the integers. Extend by nine
unconstrained coordinates so that each sufficient family V has the
same coordinate space as U. The seven-job coordinates need not agree
with the new fleet. Only the target has to agree.

## 4. The computation

The fixed replay checks

    U minus the union of all V is empty.

It starts with part of the necessary conditions. At any nonempty
region it samples an integer point solely to order the operations.

- If a sufficient family contains that point, subtract that entire
  family from the region.
- Otherwise intersect with a necessary clause violated by the point.
  If none is violated, report failure immediately.

Split unions into basic sets, checking every component. Components
may overlap. Neither operation loses an uncovered point of U.
Each branch removes a family from further consideration or enforces
one additional clause. Both lists are finite. Exhaustion proves the
inclusion, contradicting the supposed counterexample. The test does
not require that all 104 families be used.

## Replay and provenance

From the repository root run `CHECK_FOUR_COVER=1 bash verify-ev.sh`.
The ordinary tests check the concrete seeds by direct pair enumeration.
The optional step uses Python ctypes and the system [isl library](literature.md#integer-set-replay)
with exact integer arithmetic. Tested on Linux with libisl.so.23,
isl 0.27 and GMP. A missing library, interrupted run or unresolved
region supplies no proof. The proof relies on the encoding, compiler,
runtime and library. The second implementation is a local arithmetic
cross-check. No independent mathematical review or proof assistant
verification is claimed.

The [discovery script](experiments/discover_four.py) is separate.
From problems/ev run `python3 -B -m experiments.discover_four`
to print a candidate certificate. On encountering an uncovered
point it extracts the four entries and uses the [finite inverse search](experiments/four.py)
at L+2 to find a fleet of at most six rows, then continues with
its lifted family. The saved fleets came from this procedure during
the local investigation. A rerun reproduced the file byte for byte.
Different sampling orders may give different certificates. Fixed
replay never calls the search and never rewrites the file.
