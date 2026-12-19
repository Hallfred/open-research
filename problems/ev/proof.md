# Minimum preview for binary charging with a common start

Proposed theorem and proof · 18 December 2026 · [review status](review/findings.md)

## Model and quantifiers

A nonempty finite fleet has jobs (Dᵢ,eᵢ) with integer 1 ≤ eᵢ ≤ Dᵢ.
All data are known before slot 1. Car i may charge at 0 or 1 kW in
each one-hour slot 1,…,Dᵢ inclusive, with no losses or discharge. It
requires exactly eᵢ kWh. A car can stop and restart freely. Set T = max Dᵢ.
There is no additional feeder constraint.

An offline-feasible command p is a length-T vector of integer kW values
for which a binary matrix exists with row sums eᵢ, column sums pₜ and
zeros after the row deadlines. A row entry is both the power in kW and
numerically the energy delivered in kWh in that slot.

At t the controller knows commands through min(T,t+L). It must commit
column t, so L counts **future** slots beyond the current one. All
revealed commands are exact and binding. A single deterministic policy
must succeed for every offline-feasible p. In particular it must make
the same decisions on two inputs until their observed prefixes differ.
Let L* be the smallest nonnegative integer L that suffices.

## Claim

For two jobs with unequal deadlines write (d,a) for the earlier one and
(H,b) for the later one. H can be less than T. Write r = H−d. Assign
the pair a value of zero if any of the following holds.

- r = 1
- a = d
- b ≤ 1 or b ≥ H−1

For every other such pair set

    m = max(0, a−b+1, b−a−r+1)
    Lpair = max(0, d−1−m).

Equal-deadline pairs have value zero. **L* equals the maximum of these
pair values**, with empty maximum zero. Consequently adding a job cannot
reduce the worst-case preview in this model.

This is the [survey conjecture](../../discovery/candidates/preview.md)
for two deadlines. Both arguments below allow any number of distinct
deadlines. They require that the available slots of all remaining jobs
start together at the current time. See [prior work](literature.md) for
the known obstruction at zero preview and the matrix construction used
in the upper bound.

The [notice theorem](notice.md) identifies exactly when the controller
needs each command if the number of hours of notice can vary.

## Sufficiency by eliminating visible rows and then one column

Take L equal to the proposed maximum. At the start of slot t let Q
contain **all** offline-feasible profiles with the observed prefix.
Membership ignores past actions. Our invariant is that for every p in Q
some schedule for p extends the common committed columns 1,…,t−1.
It holds initially. We must choose a single next column that preserves
this statement simultaneously for every p in Q. Only the witnessing
schedules and the exchange partners below may depend on the hidden tail.
Ignore completed jobs, whose remaining entries must be zero.

### 1. Plan rows whose deadlines are visible

While the earliest remaining deadline d lies within the window, take a
job with that deadline and remaining demand A. Assign its A ones to the
largest remaining column sums among t,…,d. Subtract them from the sums
and remove the row temporarily. Break ties by earlier slot, then use input
order for tied jobs. All other remaining jobs are eligible throughout
these columns.

To verify this rule fix an arbitrary completion. If this row misses a
chosen column u and uses an unchosen v, the remaining column sum at u
before removing this row is at least the one at v. Some other remaining
row must therefore have 1 at u and 0 at v. Exchange the two rows' bits
in the two columns. All margins are unchanged, all four positions are
allowed, and the chosen row is closer to the desired assignment. Repeat.
This proves the invariant for the entire provisional row, even though
the controller will only commit its current bit.

### 2. Decide the current column of the unseen rows

Every remaining deadline now exceeds t+L. First charge each job whose
remaining demand equals its number of slots left, since every completion
does. Among other unfinished jobs, fill the remaining current command
in order of decreasing remaining demand, breaking ties by earlier deadline
and then input order. We justify the priority comparisons below.

Consider two optional jobs with deadlines d < H, remaining demands A,B
and original demands a,b. Both have been eligible since slot 1. Therefore

    1 ≤ A ≤ d−t,    1 ≤ B ≤ H−t,    |(B−A)−(b−a)| ≤ t−1.

The last inequality holds because one slot changes the difference by
at most one. At this step the following intermediate range is impossible.

    1 ≤ B−A ≤ r−1.                                              (1)

Indeed r = 1 leaves no such integer. An originally full early job cannot
be optional. If b ≤ 1 then B ≤ A. If b ≥ H−1 then B ≥ H−t and so
B−A ≥ r. Otherwise m is the distance of b−a from the integer interval
[1,r−1]. To reach (1) requires t−1 ≥ m. But then t+L ≥ t+d−1−m ≥ d,
and we would already have removed the early row.

For any completion using a lower-priority optional job now and omitting
a higher-priority one, exchange their current bits and one future pair.

- If the earlier job has priority then A ≥ B. The earlier job has A
  future charges, the later one only B−1. At some future early charge
  the later job is idle and available.
- If the later job has priority then B > A, hence B ≥ A+r by exclusion
  of (1). At most r of its B future charges can be after d. At least A
  occur within the overlap, where the earlier job has only A−1 future
  charges. Again an exchange is possible.
- At equal deadlines, the chosen job needs at least as much as the
  unchosen one, so the first counting argument applies.

Every exchange reduces the number of mismatches with the prescribed
current column. It leaves the provisional rows alone. The invariant
ensures enough eligible jobs and enough current command for forced ones.

### 3. Commit

Commit the resulting current bits, decrement the actual demands and
discard every provisional future bit. At least one completion remains
for each p in Q. The next observed prefix restricts Q to a subset,
possibly Q itself. Induction through T proves feasibility.
In particular a provisional plan never depends on a guessed tail.

### A second check on step 2 by flow cuts

After setting aside the visible rows, fix a possible suffix of residual
column sums q after t. Denote demands before the current decision by Aᵢ
and a proposed binary current column by x. Assume that it has the right
sum and includes all forced rows. For a subset S of future slots put
cᵢ = |S ∩ {t+1,…,Dᵢ}|. The suffix is feasible exactly when

    Σ_{s in S} qₛ ≤ Σᵢ min(Aᵢ−xᵢ, cᵢ)       for every S.

Indeed total remaining supply equals total remaining demand. Connect
the source to each future slot with capacity qₛ, eligible slots to jobs
with capacity one, and jobs to the sink with capacities Aᵢ−xᵢ. For a cut
with precisely S on the source side among slots, pay the supply outside
S and independently the smaller of the two costs for each job. The
max-flow min-cut theorem gives the inequalities and integer augmentations
give binary assignments.

Compared with the summand min(Aᵢ,cᵢ), charging i now costs one unit of
capacity on S precisely when Aᵢ ≤ cᵢ. For two optional rows ordered by
deadline, write c and C for their counts, so c ≤ C ≤ c+r. If the early
row has priority, A ≤ c implies B ≤ A ≤ c ≤ C. If the late row has
priority, B ≤ C implies A ≤ B−r ≤ C−r ≤ c by exclusion of (1). Equal
deadlines have equal counts and use the first implication, renaming
the rows as needed. Thus on **each** S a higher-priority row costs at
most as much as a lower-priority one. With the forced choices fixed,
the priority column minimizes total loss for every S at once. It
preserves the inequalities satisfied by any feasible current column,
even if that column differs across continuations.

## Necessity by two saturated sets of slots

Fix any pair with Lpair > 0. We will construct two feasible profiles
equal through slot d−1 that have **no common allocation of the first
k = d−Lpair columns**. If L < Lpair then for every t ≤ k we have
t+L ≤ k+L ≤ d−1, including the observation just before committing k.
The policy therefore has identical observations and, by induction,
identical actions through k. The profiles are chosen in advance.

For a set S of slots define the capacity of job i on S by

    cᵢ(S) = min(eᵢ, |S ∩ {1,…,Dᵢ}|).

If the sum of commands on S equals Σᵢ cᵢ(S), call S tight. Every feasible
allocation of those commands uses every job's full capacity on S, since
no single job can exceed it. Suppose profile 0 has tight set S₀, profile
1 has tight set S₁, and neither intersects the initial k slots P. A common
allocation on P can use at most

    Cᵢ = min(k, Dᵢ, eᵢ−max(cᵢ(S₀),cᵢ(S₁)))                    (2)

units from job i. The goal is to make the total command on P equal
Σᵢ Cᵢ + 1 in both profiles. Merely adding the same schedule for each
extra job to a pair example can fail, as the [log](research-log.md) shows.

### Slot sets and the distinguished pair

Put

    h = min(a,b−1),         j = min(r−2, max(0,b−a−1)),
    A = a−h,                B = b−h−j−1.

Here A,B are counts for the construction, unrelated to the residual
demands in the upper bound. Substitution with δ = b−a gives

| Range | h | j | A | B | k+h |
|---|---|---|---|---|---|
| δ ≤ 0 | b−1 | 0 | 1−δ | 0 | a+1 |
| 1 ≤ δ ≤ r−1 | a | δ−1 | 0 | 0 | a+1 |
| δ ≥ r | a | r−2 | 0 | δ−r+1 | b−r+2 |

Thus k = 1+max(A,B), and 0 ≤ A,B ≤ k−1. Positivity of the pair
requires r ≥ 2, a ≤ d−1 and 2 ≤ b ≤ H−2. These give h ≥ 1,
0 ≤ j ≤ r−2 and k+h ≤ d in all three cases.
Define the following inclusive sets, allowing U to be empty.

    P  = {1,…,k}                 U  = {k+1,…,k+h−1}
    V₀ = {d,…,d+j}               V₁ = {d+1,…,d+j+2}
    S₀ = U ∪ V₀                  S₁ = U ∪ V₁

U ends by d−1 and the last hidden slot is at most H. The two selected
jobs use the following slots. Each cell gives their entire schedule.
Write [q] for the first q slots, with [0] empty.

| Job | Profile 0 | Profile 1 |
|---|---|---|
| Early | [A] ∪ U ∪ {d} | [A] ∪ U ∪ {k} |
| Late | [B] ∪ U ∪ V₀ ∪ {k} | [B] ∪ U ∪ V₁ |

These rows have sizes a and b. In each profile each row uses every
eligible slot in the corresponding S. The two rows' combined commands
agree through d−1, including the single unit moved between jobs at k.
Their respective capacities on S₀,S₁ are (h,h−1) and (h+j,h+j+1).
Thus the two terms in (2) are A and B, whereas together they use A+B+1
on P.

### Extending to every other job

**Filler lemma.** For any extra job (D,e), we can attain its capacity
on Sₛ in each profile s, use the same slots before d, and contribute
exactly its term Cᵢ on P. Write u = |U ∩ [D]|, qₛ = |Vₛ ∩ [D]| and
v = max(q₀,q₁). In profile s, order the eligible slots as follows.

1. All eligible U, in increasing order.
2. A block of v eligible slots at or after d, placing the eligible Vₛ
   first in increasing order, then filling from the other hidden slots
   in increasing order.
3. All remaining eligible slots in increasing order.

Use the first eᵢ slots of this order. Both hidden sets are contained in
the same available hidden region, so either block can be filled even
for a deadline between d and H. The first two blocks have the same
lengths in both orders. The first u+qₛ positions are exactly the eligible
slots of Sₛ, so the job attains min(e,u+qₛ) on that set. These two
capacities can differ. Their maximum is min(e,u+v). The third block
receives max(0,e−u−v) charges in each order. It starts with all min(k,D)
eligible slots of P and its entire pre-d part agrees across profiles.
Thus use on P is min(k,D,max(0,e−u−v)), exactly (2). This also covers
D < d where v = 0. The lemma applies independently to every extra row.

In fact d is the first differing command. An extra row using d in
profile 1 must reach the hidden region and hence uses d in profile 0,
where d is first in that block. Both selected jobs use d only in
profile 0. Before k even the labeled allocations agree, so the first
conflict occurs exactly at k.

The two constructed schedules certify offline feasibility and make the
specified sets tight. Their initial total exceeds the common capacity
by one. This proves the lower bound for every positive pair, completing
the proof. The tight-set contradiction also excludes fractional decisions
on these two integer profiles under the same unit cap. No upper bound
for arbitrary real commands is inferred.

## Cost and verification boundary

Direct evaluation considers O(n²) pairs for n jobs. [preview.py](preview.py)
uses the [deadline sweep](notice.md#computing-the-requirements) to get
the same maximum in O(n log(n+1)) operations without expanding time.
The streaming policy stores O(n+L+1) integers. With window size w ≤ L+1, a step uses
O(n w log(w+1) + n log(n+1)) comparisons and arithmetic operations.
Values and indices fit O(log(n+T+1)) bits. The optional explicit lower
witness after pair selection takes O(nT) slots of storage and
O(nT log(T+1)) time assuming constant amortized set operations.
Only the explicit witness and dispatch expand slots. No floating point,
asymptotic extrapolation or solver is used in the claim.
Finite tests check the construction separately
from the general proof.
