# Exactly when must the operator announce each command?

Candidate theorem · 18 December 2026 · local derivation

Keep the [binary hourly model](proof.md#model-and-quantifiers), including
common availability from slot 1, known jobs and the entire offline-feasible
command set. Allow the amount of notice to vary. A **calendar** F is
fixed before the profile is chosen. At the decision for slot t the
controller knows exactly the command prefix through slot F(t), where

    t ≤ F(t) ≤ T,     F(t+1) ≥ F(t).

Commands remain binding. This excludes holes in the prefix, selective
revelation based on the realized profile and side information encoded
in the announcement times.

## Candidate theorem

For each [positive pair](proof.md#claim) form a requirement (k,d) with
k = d−Lpair. It says **see through d when deciding k**. A deterministic
controller can realize every feasible profile if and only if

    F(k) ≥ d   for every requirement (k,d).

In particular there is a unique pointwise least sufficient calendar

    F*(t) = max({t} ∪ {d for (k,d) with k ≤ t}).

Equivalently, the latest guaranteed announcement time for command s is
min({s} ∪ {k for (k,d) with d ≥ s}). These latest times work jointly.
The minimum constant lead is max over t of F*(t)−t, recovering the
original maximum of d−k with default zero.

### Proof

**Necessity.** If F(k) < d, then F(t) ≤ d−1 for every t ≤ k. The two
[constructed profiles](proof.md#necessity-by-two-saturated-sets-of-slots)
for that pair agree through d−1. Thus every observation through the
decision at k agrees. Their tight sets exclude any common allocation
through k, even in the presence of all other jobs.

**Sufficiency.** Use the [same dispatcher](proof.md#sufficiency-by-eliminating-visible-rows-and-then-one-column)
with visibility ending at F(t). The row elimination uses only that
prefix. The only timing issue is whether unseen optional rows with
d < H can satisfy 1 ≤ B−A ≤ H−d−1. As in the fixed-lead proof, the
exceptional pair types cannot. For any remaining type, reaching the
interval requires t ≥ 1+m. If 1+m ≥ d, the early row is already visible
since F(t) ≥ t. Otherwise this pair contributes (1+m,d), so
F(t) ≥ F(1+m) ≥ d. Either case contradicts being unseen. This proves
the priority comparison. Commands revealed next can only restrict the
set of possible continuations, which completes the induction.

The displayed F* obeys the constraints and is nondecreasing. Every
admissible winning calendar dominates it by monotonicity. In particular
the same controller works from the current prefix without needing to
know future announcement times.

### Maximal calendar violating one requirement

For a retained requirement `(k,d)`, define

    F_bar(t) = d−1    if t ≤ k
              T      if t > k.

Since `k<d`, this is an admissible nondecreasing calendar and `t≤F_bar(t)`
at every slot. The two profiles witnessing `(k,d)` agree through `d−1`,
so their observations agree through decision `k` under `F_bar`. The
common-prefix obstruction therefore makes `F_bar` losing.

Moreover, it is the pointwise most informative admissible calendar that
violates this requirement. If `G(k)<d`, integrality gives
`G(k)≤d−1`; monotonicity implies `G(t)≤d−1` for `t≤k`, while the horizon
bound gives `G(t)≤T` for `t>k`. Thus `G≤F_bar` pointwise. Any policy that
wins with the less informative `G` could be emulated under `F_bar` by
ignoring extra announcements. Consequently `F_bar` losing implies every
admissible calendar violating `(k,d)` is losing. This reduces the
necessity check for that requirement to its single maximal violator.

### Removing redundant requirements

Sort by increasing k and, for each k, decreasing d. Keep the first
requirement and then only strict increases in d. Each discarded pair
is implied by an earlier retained one because earlier commands remain
known. Each retained pair is essential. Delete it and form the least
calendar from the other retained pairs. At its decision k this new
calendar sees strictly less than d, since k < d, previous deadlines
are smaller and later requirements have yet to apply. The construction
therefore gives a losing calendar. Both coordinates increase strictly
in the retained list. There are at most as many requirements as distinct
deadlines other than the last.

### A practical case with announcements in blocks

If slots are partitioned into consecutive blocks and each block is
announced at its start, F(t) is the end of the block containing t.
A boundary after s is forbidden exactly when some retained pair
satisfies k ≤ s < d. Indeed F(k) ≥ d means k and d must belong to
the same block. Placing every permitted boundary gives the unique
finest sufficient partition. This is a restriction on disclosure,
with charging decisions still made one slot at a time.

For example, jobs (2,1), (3,1), (5,3) require (1,2) and (2,3).
Under F* slot 3 can wait until decision 2. In blocks, both boundaries
after slots 1 and 2 are forbidden, so slot 3 must be known at decision 1.

For jobs (2,1), (6,1), (8,4) the retained requirements are (1,2)
and (3,6). The finest blocks are hours 1–2, 3–6, 7 and 8.

| Decision hour t | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Last known hour with fixed lead 3 | 4 | 5 | 6 | 7 | 8 | 8 | 8 | 8 |
| Last known hour under F* | 2 | 2 | 6 | 6 | 6 | 6 | 7 | 8 |

Across the eight decisions, the sum of future hours visible drops
from 18 to 7. This counts an hour again each time it remains in view.
Both calendars peak at three hours ahead. Changing only F*(1) to 1
preserves that peak but loses the guarantee. Delaying either of the
two required announcements alone is enough to cause failure.

## Computing the requirements

[preview.py](preview.py) obtains the retained list and a witness pair
for each entry without enumerating all pairs. Put u = d−a and v = H−b,
the numbers of idle slots. Require u ≥ 1, b,v ≥ 2 and H ≥ d+2.
Substituting b−a−(H−d) = u−v gives the decision index

    k = 1 + max(0, a+1−b, u+1−v).

In fact k < d is automatic here. Since b,v ≥ 2, the two nonconstant
terms are at most a−1 and u−1, each at most d−2. The implementation
also checks k < d explicitly.

A check on the signs comes from exchanging charging and idling. For a
fleet without full jobs, complement each job's bits through its deadline
inclusive. Each job becomes (D,D−e) and each command
becomes the number of eligible cars minus the original command.
This bijection preserves observation prefixes and converts any policy
into one for the transformed fleet. The formula agrees since the two
nonconstant terms swap and the eligibility conditions are symmetric.

For a fixed early job it suffices to minimize k over
eligible late jobs, since all these requirements have the same d.
The larger of the last two terms is determined by a single comparison.

| Late job | Term controlling k besides zero | Best candidate |
|---|---|---|
| b−v ≤ a−u | a+1−b | Largest b |
| b−v > a−u | u+1−v | Largest v |

Process early jobs by decreasing deadline. A second pointer inserts
each eligible late job once as soon as its deadline reaches the cutoff
H ≥ d+2. It stays eligible for all subsequent queries. Rank the distinct
values of demand minus idle slots starting at one. A prefix maximum
of demand through rank(a−u) answers the first query. Reverse ranks and
query the complementary prefix for maximum idle slots to answer the
second. Store a job index alongside each maximum. At most two candidates
per early job enter the final redundancy scan.

The implementation uses two insert-only [Fenwick trees](literature.md#algorithms-and-variable-notice).
Cell i summarizes the interval ending at i of length equal to its
lowest set bit. Subtracting this bit repeatedly partitions a prefix
into disjoint cells. Adding it repeatedly visits the enclosing cells
for an insertion. Each operation takes O(log(n+1)) steps. Maximum
works because values only increase and no prefix subtraction is needed.

Sorting, inserting, querying and pruning cost O(n log(n+1)) operations
and O(n) words of O(log(n+T+1)) bits, including job indices. No slot
grid is required to compute the answer. Explicit schedules for
[obstructions](preview.py) still expand the horizon. Keys are deduplicated
in sorted order. The dispatcher consumes retained requirements from
a queue only after a successful decision. Neither step needs hashing
of potentially large deadlines or indices. With variable
notice the dispatch cost in the [fixed analysis](proof.md#cost-and-verification-boundary)
uses w = F(t)−t+1 and memory O(n+w) at that decision.
