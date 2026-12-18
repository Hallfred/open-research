# Minimum preview for binary charging with a common start

Proposed theorem and proof · 18 December 2026 · awaiting independent review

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

## Sufficiency by eliminating visible rows and then one column

Take L equal to the proposed maximum. At the start of a step, for **each**
admissible continuation of the revealed commands there must be some
completion of the decisions already made. Different continuations may
use different completions. This invariant holds initially. We show
that the following operations, determined solely by the observed data,
preserve it. Ignore completed jobs, whose remaining entries must be zero.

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
for each continuation. Revealing the next command can only restrict
the family of continuations. Induction through T proves feasibility.
In particular a provisional plan never depends on a guessed tail.

## Necessity by two saturated sets of slots

Fix any pair with Lpair > 0. We will construct two feasible profiles
equal through slot d−1 that have **no common allocation of the first
k = d−Lpair columns**. If L < Lpair then k+L ≤ d−1. An online policy
would have to commit precisely such a common allocation. This argument
uses profiles chosen in advance.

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
demands in the upper bound. Directly, A = max(0,a−b+1) and
B = max(0,b−a−r+1). Hence k = 1+max(A,B), and 0 ≤ A,B ≤ k−1.
We have h ≥ 1, 0 ≤ j ≤ r−2 and k+h ≤ d. For the last inequality,
if B = 0 use k+h = a+1 ≤ d. If B > 0 use k+h = b−r+2 ≤ d.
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

Treat each other job independently. Intersect all sets with its eligible
slots. Let v be the larger of the two resulting hidden counts |V₀|, |V₁|.
In profile s, order the eligible slots as follows.

1. All eligible U, in increasing order.
2. A block of v eligible slots at or after d, placing the eligible Vₛ
   first, then filling from the other hidden slots in increasing order.
3. All remaining eligible slots in increasing order.

Use the first eᵢ slots of this order. Both hidden sets are contained in
the same available hidden region, so either block can be filled even
for a deadline between d and H. The first two blocks have the same
lengths in both orders and start with every eligible slot of Sₛ before
any other slot. Hence the capacity on Sₛ is attained. The visible slots
used before d agree between profiles, since differences in the second
block and the hidden part of the third are invisible there. The first
positions of the third block are precisely the eligible P. Its use on P
is thus exactly (2), including for jobs ending before d.

The two constructed schedules certify offline feasibility and make the
specified sets tight. Their initial total exceeds the common capacity
by one. This proves the lower bound for every positive pair, completing
the proof. The tight-set contradiction also excludes fractional decisions
on these two integer profiles under the same unit cap. No upper bound
for arbitrary real commands is inferred.

## Cost and verification boundary

For n jobs, [preview.py](preview.py) evaluates O(n²) pairs using integers
of O(log(T+1)) bits. This requires no time grid expansion. The streaming
policy stores O(n+L+1) integers. With window size w ≤ L+1, a step uses
O(n w log(w+1) + n log(n+1)) comparisons and arithmetic operations.
Values and indices fit O(log(n+T+1)) bits. The optional explicit lower
witness takes O(nT) slots of storage and O(nT log(T+1)) time using
ordinary set operations and sorting. These bounds refer to an explicit
slot horizon. No floating point, asymptotic extrapolation or solver
is used in the claim. Finite tests check the construction separately
from the general proof.
