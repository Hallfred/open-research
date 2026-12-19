# Which notice calendars can a fleet require?

Candidate results · 19 December 2026 · local derivation

Fix the [common-start binary model](proof.md#model-and-quantifiers).
The input is an integer horizon T ≥ 1 and a list of q pairs (k,d) with
both coordinates strictly increasing and 1 ≤ k < d ≤ T−2. We seek the
smallest nonempty fleet with **exactly** this retained list and with
maximum deadline **equal to T**. A pair means that command d must be
known when deciding slot k. Equivalently we prescribe the pointwise
least sufficient [calendar](notice.md). A sufficient calendar alone
does not determine the fleet's requirements.

All results here are combinatorial consequences of the pair rule.
Their interpretation as information requirements relies on the
candidate scheduling theorem. [inverse.py](inverse.py) implements the
closed cases. [Symbolic search](symbolic.md) treats general lists.
The [boundary classification](boundary.md) covers arbitrary lengths
when the first decision equals its lead, after possible slot-1 removal.
The [compression argument](compression.md) determines the largest
possible minimum through q = 3 and improves the general upper bound.
The [four-entry cover](four.md) and [five-entry exchange](exchange.md)
extend the proposed exact values through q = 5.

## Notation and the two restrictions on later jobs

Write a job as (d,a) with deadline d, demand a kWh, and u = d−a idle
slots. A job (H,b) has v = H−b idle slots. Call the latter **interior**
if b,v ≥ 2. The pair produces an event at d exactly when u ≥ 1, H ≥ d+2
and the later job is interior. Its decision index is

    K = max(1, 2+a−b, 2+u−v).                                  (1)

A listed (k,d) must be witnessed by some pair with K = k. Every raw
event (t,h) must be dominated by some listed (k,d), meaning k ≤ t and
d ≥ h. Together these two tests are sufficient since no listed pair
dominates another.

For any retained (k,d), fix an early witness (d,a). Define the lead
s = d−k in hours. When k ≥ 2, every interior job at H ≥ d+2 must give
K ≥ k with this witness. Equivalently it satisfies at least one of

    v ≤ P = s+2−a,        b ≤ Q = a+2−k.                        (2)

Here P,Q ≤ s+1 and P+Q = s+4−k. This restriction applies even to
partners of other entries. Swapping demand and idle counts for all
nonfull jobs merely swaps the two coordinates in (1). Full jobs can
be left alone because they create no events.

## Removing an initial decision at slot 1

An empty list needs one full job at T. One entry (k,d) needs exactly
two jobs, for example (d,1) and (T,T−s−1). More generally q entries
require q distinct early rows and a later partner, hence at least q+1
jobs for q positive.

If the first entry is (1,d) and the suffix is nonempty, feasibility
is equivalent to suffix feasibility, and the minimum increases by
exactly one. Delete all rows with deadlines at most d. All later
witnesses survive and every surviving event was dominated by a later
entry. Conversely choose any interior partner (H,b) of the last entry
of the suffix. Add the early job

    (d, max(1, b−(H−d)+1)).

Its demand is at most d−1 and at most b−1. Its idle count is at most
H−b−1. Thus (1) gives 1. Every new event has deadline at most d and
is dominated by (1,d).

## Complete two-entry classification

Write the target as (k,d),(l,D) with leads s = d−k and t = D−l.

**Theorem.** A fleet exists if and only if at least one of

    k = 1,       t ≤ s,       l ≤ s+1                           (3)

holds. Whenever it exists, the minimum is three. Moreover **any two**
entries of a longer realizable list must satisfy (3).

**Necessity.** Suppose k ≥ 2, t > s and l > s+1. Then D ≥ d+2.
Choose a witness (D,c),(H,b) for the later entry. By complementation
we may arrange that l = 2+D−c−v where v = H−b, so

    c+v = t+2,       D−c ≥ l,       b ≥ l+c.

Apply (2) to (H,b). Since b > s+1, we must have v ≤ P. This implies
c ≥ 2 as t > s. The job at D is therefore interior. Its idle count
is greater than s+1, so (2) forces c ≤ Q. Adding gives

    t+2 = c+v ≤ P+Q = s+4−k ≤ s+2,

a contradiction. This proof uses only retention of the two entries,
even when other entries intervene.

**Sufficiency.** The k = 1 case follows by removal. Otherwise use the
following three rows in deadline order.

| Condition | Demand at d | Demand at D | Demand at T |
|---|---:|---:|---:|
| t ≤ s | s−t+1 | 1 | T−t−1 |
| t > s and l ≤ s+1 | s+2−l | t | T−2 |

In the first line the middle row cannot act as a late partner. The
terminal idle count t+1 gives indices k and l. In the second line
D−d ≥ 2, the middle row has t ≥ 2 charges and l idle slots, and the
first row has k+l−2 idle slots. Pairing successive rows gives k and l
by (1). Pairing the first and last gives k+l−2 ≥ k. All displayed
demands lie in the allowed ranges, including equality at l = s+1.

### Pairwise compatibility is insufficient

Consider (2,4),(3,6),(5,7). The three sublists of length two pass (3).
Suppose all three entries occur in a retained list, even with other
entries. For the deadline-4 witness, up to complementation, a = 1 or 2.

- If a = 2 then P = Q = 2. Orient the deadline-6 witness as in the
  necessity proof, possible since a = 2 is symmetric. We have
  c+v = 5 and b ≥ 3+c. Hence v = 2 and c = 3. The job at 6 violates
  (2) since both its counts are 3.
- If a = 1 then P = 3 and Q = 1. Every interior job from deadline 6
  onward has at most three idle slots. At 6 the nonfull demand c is
  therefore 1 or at least 3. Any interior partner at H ≥ 8 has b ≥ 5.
  The term 2+c−b is at most 2. To attain index 3 we need 6−c = v+1,
  forcing c = 3 and v = 2. The deadline-6 row then excludes **all**
  interior partners with v = 3 at H ≥ 8 since they would give index 2.
  At 7 an interior partner at H ≥ 9 thus has v = 2 and b ≥ 7.
  Index 5 requires five idle slots at 7. That row would have demand
  2 and violate (2) at deadline 4.

Consequently this triple is forbidden for every fleet size and horizon.

## Arbitrary lengths when the first decision exceeds its lead

Apply the slot-1 removal first when applicable. Let (k,d) be the first
remaining entry, with k > s = d−k. The following restriction on its
suffix in fact applies after **any** retained entry with k > s.

**Theorem.** The leads from this entry onward must be nonincreasing.
The entry at d+1, if present, may have its own lead. Among entries at
deadlines at least d+2, all leads except possibly the last must equal
the first lead in that group, denoted by M. The last may drop below M.
These conditions suffice for a list starting at (k,d).

For q entries the minimum is q+1 unless the group starting at d+2 has
a strict final drop. In that case, writing L for the last deadline in
the list, the minimum is

    q+2   if T = L+2,
    q+3   if T > L+2.

Prepending a removed slot-1 entry adds one job as before. The comparison
k > s is strict. The preceding forbidden triple starts at k = s.

### Why the later partners cluster

In (2) orient the chosen witness so that its partner has v ≤ P. Then
a ≤ s and Q ≤ 1. Thus **all** interior jobs with H ≥ d+2 have
2 ≤ v ≤ P ≤ s+1 ≤ k. Call these jobs the set B.

Two members of B cannot have deadlines separated by at least two.
Indeed for the earlier idle count u and later count v, (1) gives
2+u−v ≤ u ≤ k and 2+a'−b ≤ v−u ≤ k, where a' is the earlier demand.
This would produce an event with index at most k strictly after d,
dominating (k,d). Hence B occupies at most two consecutive deadlines.

For a retained entry at D ≥ d+2, its early row cannot itself be in B
because it needs a partner at least two slots later. Its demand must
be 1 or D−1. With demand D−1, the idle count 1 and v ≤ k make both
nonconstant terms in (1) at most k, impossible. Thus the demand is 1.
For every eligible partner, (1) gives index D+1−v. The retained lead
at D is consequently

    max { v−1 for jobs in B at H ≥ D+2 }.                        (4)

Here D ≥ d+2 and v ≤ s+1 ensure D+1−v ≥ 1. If the group is nonempty,
a partner for L exists at H ≥ L+2. All B deadlines are then at least
L+1. Every entry of the group before L sees the whole set B as eligible
partners. Only L can lose access to a job at L+1. This proves the
restriction beginning at d+2 and bounds those leads by s.

For a possible entry at d+1, strict increase of indices already bounds
its lead by s. If the group is nonempty, all B deadlines are at least
d+3. Writing c for the demand at d+1, we have c ≤ d and b ≥ d+3−(s+1)
= k+2 for each partner. Thus 2+c−b ≤ s < k. To give an index above k
the idle term in (1) must prevail for every partner. The lead at d+1
is therefore c+max(v)−2 over B, at least the first group lead M.
This proves the claimed monotonicity.

### Minimum and construction

If (4) drops at L, the fleet needs an interior job at L+1 and a partner
at L+2. Their separation can be at most one. No interior job at a
later deadline is possible. Both jobs are additional to the q early
rows, and an exact horizon T > L+2 requires one more row.

To attain the bounds use the following construction. When the group
is empty take M to be the final lead, and write m for the final lead
in all cases. Assign each listed deadline E one early job.

- At E = d or d+1 with lead x, use demand x−M+1.
- At E ≥ d+2 use demand 1.
- If m = M, add one terminal partner at T with M+1 idle slots.
- If m < M, add partners at L+1 and L+2 with M+1 and m+1 idle slots
  respectively. When T > L+2 add a full job at T.

The early demands are positive by monotonicity. Early jobs cannot
produce events among themselves since the first two deadlines are
adjacent if both present and all others have demand one. The added
partners are interior and cannot pair with each other. At d and d+1
the largest available idle count M+1 gives the desired index by (1),
since the early idle count is the prescribed index plus M−1. Smaller
partner idle counts only increase that index. At all other deadlines
(4) gives the target. This also works for a singleton. The tests and
constructions take O(q+1) integer operations with O(log(T+1))-bit values.

**Example.** The [handoff example](structure.md#witness-compression-and-lists-of-length-two)
(3,5),(5,7),(7,8) has leads 2,2,1. Its minimum is five jobs at T = 10
and six at every T ≥ 11. The forced deadlines 9 and 10 explain why
extending the horizon can increase minimum fleet size.

This gives a lower bound of q+3 on the worst minimum for **every**
q ≥ 3. Start with (3,5), use lead 2 at every deadline from 7 through
q+4 inclusive, and lead 1 at q+5. The indices increase strictly.
There are q entries, with a final drop among the deadlines from 7
onward. Taking T = q+8 gives the stated minimum.

## Changing the exact horizon for a general list

For any nonempty list let L be its last deadline. Write N(T) for
the minimum fleet size, with infinity allowed for an impossible list.

**Feasibility is independent of T for T ≥ L+2.** Given a realizing
fleet, retain one witness pair per entry as in the
[compression argument](structure.md#witness-compression-and-lists-of-length-two).
When a chosen partner ends beyond L+2, replace it separately for each
of its witness roles by an interior job at L+2. For its role with
early row (d,a), idle count u and decision k, choose new counts b',v'
with sum L+2 and

    max(2,a+2−k) ≤ b' ≤ b,       max(2,u+2−k) ≤ v' ≤ v.

The lower bounds fit individually by (1) and sum to at most d+2
because a,u ≥ 1 and k ≥ 1. The original upper bounds sum to at least
L+2. We can therefore fill to the required integer sum. The designated
index remains k. For any other earlier row, eligibility with this
replacement implies eligibility with the original partner. Neither
count grew, so the index can only increase. Replacements at the new
horizon cannot act as early rows. Hence all raw events are still
dominated and every target survives. A partner of the last entry
attains L+2. This gives a realization at L+2 with at most 2q rows.
Conversely append one full job to reach any longer horizon. In
particular N(T) ≤ N(L+2)+1 for T > L+2. The replacement can split a
shared partner, so this argument alone gives no monotonicity of N.
Indeed the [four-entry example](five.md#a-longer-horizon-can-reduce-the-minimum)
gives N(24) = 6, N(25) = 5 and N(26) = 6. The same effect occurs
for every list length of at least four.

**N(T) is constant for T ≥ 2L+1.** To compare two such horizons,
use a minimum realization. Every row outside the chosen witnesses
can be discarded except possibly one terminal row needed to attain T.
If that row is outside the witnesses, take it full. All interior
deadlines above L must lie at H or H−1, where H is the latest interior
deadline. Otherwise their own pair produces a forbidden event after L.

When extending the horizon, move a full terminal row if present.
Otherwise H = T. Translate the group at H and H−1 together to the new
terminal pair of deadlines. When shortening to T', translate that
group only if H > T', making its latest deadline T'. Move any separate
full terminal row to T' or discard it if already unnecessary.

Whenever the group moves, its old and new deadlines are at least 2L.
In each moving row keep its smaller count if below L, adjusting the
other. If both are at least L, choose any split keeping both at least
L. Interior eligibility is preserved, since L ≥ 2. The adjusted
coordinates stay at least L, so their corresponding terms in (1)
against early rows of deadline at most L are at most 1 both before
and after. All such gaps are at least two, and the group has no
internal events. This preserves the list without adding rows. The
two directions give equality. The threshold 2L+1 is sufficient,
with sharpness unresolved.
