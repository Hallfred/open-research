# Structure of irredundant disclosure requirements

Exploratory result · 18 December 2026

**Update · 19 December 2026.** The [inverse analysis](inverse.md) now
gives a candidate proof of the two-entry conjecture and a broader
classification that includes the five-job example below. The original
search and its hypotheses are preserved here.

This note keeps the original model: `n` nonempty jobs `(D,e)` with
`1<=e<=D`, all available from slot 1, unit binary charging, exact energy,
and horizon `T=max D`. The results below are consequences of the candidate
pair/calendar characterization in [notice.md](notice.md), not a new
physical model.

## Sharp maximum count

**Candidate theorem.** Conditional on the retained-requirement
characterization, the sharp maximum number of irredundant requirements is

    M(n,T) = min(n-1, max(0,T-3)).

For the upper bound, each retained requirement has `k<d` and must have a
later job deadline at least `d+2`. Thus `2<=d<=T-2`. Retained deadlines
increase strictly, giving at most `T-3` requirements. Each retained
deadline belongs to an early job, and at least one later-deadline job is
also needed, giving at most `n-1`.

For attainment, put `m=M(n,T)`. If `m>0`, use the jobs

    (2,1), (3,1), ..., (m+1,1), and (T,T-2),

then add `n-m-1` copies of `(T,T-2)` if necessary. Here `m+1<=T-2`.
Each early job `(q,1)` paired with `(T,T-2)` has `r=T-q` and the pair
formula gives `k=q-1`; these pairs yield exactly
`(1,2),(2,3),...,(m,m+1)`. Pairs among the one-unit early jobs are
excluded, and equal-deadline terminal pairs add nothing. Since the
upper bound is already attained, the list is exact. If `m=0`, take `n`
copies of `(T,1)`, which has no positive pair. In particular, any list of
`q` retained requirements needs at least `q+1` jobs; the extremal
consecutive list attains this minimum.

The earlier tentative construction with terminal job `(T,2)` was
incorrect for this purpose: all early one-unit jobs then produce
requirements at decision slot 1, so only the largest deadline is
retained. This failure rules out that construction, not the proposed
maximum. Replacing the terminal demand by `T-2` gives distinct increasing
decision slots as above.

## Finite exact enumeration

[experiments/structure.py](experiments/structure.py) enumerates multisets
of all job types through `T=8`, using a direct implementation of the
two-job formula and retention rule, not `preview.requirements`. It also
compares the observed lists against all abstract strictly increasing
`(k,d)` lists satisfying the coordinate and length bounds. This is
exploration, not a second proof of the pair theorem.

| `T` | `n=2` lists | `n=3` lists | `n=4` lists | maximum observed |
|---:|---:|---:|---:|---:|
| 4 | 2/2 | 2/2 | 2/2 | 1 |
| 5 | 4/4 | 5/5 | 5/5 | 2 |
| 6 | 7/7 | 13/13 | 14/14 | 3 |
| 7 | 11/11 | 30/31 | 39/41 | 3 |
| 8 | 16/16 | 62/66 | 104/116 | 3 |

Each list count is `attainable / abstract`; the empty list is included.
The maximum observed agrees with `M(n,T)` in every enumerated case.

The naive conjecture that every strictly increasing list within these
coordinate and length bounds is realizable is false. For `n=3,T=7`, the
abstract list `((2,3),(3,5))` is not retained by any enumerated fleet.
This is not because the two pair events cannot coexist: jobs
`(3,1),(5,3),(7,2)` generate raw events `(2,3)` and `(3,5)`, but also
generate `(1,3)`, which dominates `(2,3)` at the same deadline. The
retained list is `((1,3),(3,5))`. Thus pairwise feasibility of list entries
does not suffice; interactions with other pairs can eliminate an entry.

## Propagation from an extremal first requirement

Write a job as `(D,u)` in idle-slot coordinates, where `u=D-e`. A
positive pair with early job `(d,u)` and late job `(H,v)` has

    K = 1 + max(0, u+1-v, v-u-(H-d)+1),

provided `H-d>=2`, `1<=u<=d-1`, and `2<=v<=H-2`. The last bounds are
important: a late job with demand one or with demand at least `H-1`
creates no positive pair event.

**Candidate propagation theorem.** If the retained list contains
`(d-1,d)` with `d>=3`, then every later retained `(k,D)` satisfies
`k=D-1`. This includes the adjacent case `D=d+1`.

For `D=d+1`, the retained coordinates increase strictly, so
`k>d-1` and `k<D=d+1`; hence `k=d=D-1`.

Now let `D>=d+2`. A witness for `(d-1,d)` has one of two forms. Since
each nonconstant term in `K` is at most `d-2`, equality in the first
term requires `(u,v)=(d-1,2)` and equality in the second requires
`(u,v)=(1,H-2)`. In demand coordinates these are the complementary
witnesses `(d,1),(H,H-2)` and `(d,d-1),(H,2)`. Complementing every
job's charge/idling pattern preserves all pair values, so assume the
first orientation.

Pair the witness `(d,1)` with any job `(E,c)` where `E>=d+2`.
If `c=1`, `c=E-1`, or `c=E`, there is no positive pair event. For the
eligible late demands `2<=c<=E-2`, the pair value is

    1 + max(0, 2-c, c-E+d).

Because `(d-1,d)` is retained, no smaller positive value at deadline d
is allowed. The displayed value is therefore `d-1`, forcing
`c=E-2`. Thus every job at a deadline `E>=d+2` has demand in
`{1,E-2,E-1,E}`.

A witness for a later requirement at deadline D consists of an early
job `(D,c)` and a late job `(H,b)` with `H>=D+2` and `2<=b<=H-2`.
Applying the restriction just proved to the late job forces `b=H-2`.
The early job has `c` in `{1,D-2,D-1}`. Its pair value is

    1 + max(0, c-H+3, D-c-1).

For `c=1`, this is `D-1`; for `c=D-2`, it is 2; and for `c=D-1`, it
is 1. The last two events at deadline D would dominate `(d-1,d)`:
their decision coordinate is at most 2, while `d-1>=2`, and D>d.
They contradict retention of the extremal requirement. Only `c=1`
remains, giving `k=D-1`.

The eligibility checks above are essential. An initial stronger
argument incorrectly treated the algebraic value for a late demand-one
job as a pair event. For example, `(4,1),(6,1),(8,6)` has retained list
`((3,4),(5,6))`; its late demand-one job at deadline 6 is ineligible
when paired with the deadline-4 witness. This example does not refute
the propagation theorem.

The independent small-fleet replay checked 455,039 fleets with two to
four jobs through horizon 10, including 1,862 later requirements after
an extremal first requirement. All satisfied the claim. This finite
check is supporting evidence, not the proof.

## Witness compression and lists of length two

For each retained requirement choose one pair of jobs that generates
it. The union of these witness pairs contains at most `2q` jobs for a
list of length q. Every pair event in the reduced fleet was already an
event in the original fleet. Each such event is dominated by some
original retained requirement. That retained event has its own selected
witness pair, which remains in the reduced fleet; consequently deleting
jobs cannot uncover a previously dominated event as a new retained
requirement. The selected witnesses also keep every target requirement
present. If the reduced fleet has no job at horizon T, add `(T,T)`,
which is a full, inert job and creates no positive pair event.

**Compression theorem.** Every realizable list of q retained
requirements at horizon T has a realization with at most `2q+1` jobs.
For q=0 one full job at T suffices. The `+1` accounts only for the
inert terminal job.

There is an exact witness-option criterion for a prescribed pair
`R1=(k1,d1), R2=(k2,d2)` with `1<=k_i<d_i<=T-2`,
`k1<k2`, and `d1<d2`. Enumerate, for each R, all pairs
`((d,u),(h,v))` satisfying `d+2<=h<=T`, `1<=u<=d-1`,
`2<=v<=h-2`, and

    k = 1 + max(0, u+1-v, v-u-(h-d)+1).

Choose one option for each requirement and take their union. Add a
full job `(T,T)` if the union lacks a deadline-T job. The target pair is
realizable if and only if some such union has every generated pair
event dominated by R1 or R2. This is necessary because witnesses can
be selected from any realizing fleet, and every raw event in that
fleet is dominated by a retained requirement. It is sufficient because
the selected pairs preserve both target events, while the domination
test rules out any additional retained event. The union has at most
five jobs, including the possible inert terminal job. This criterion is
finite and explicit but does not reduce to a closed list of inequalities
in `(k1,d1,k2,d2)`.

The targeted implementation in
[experiments/inverse_lists.py](experiments/inverse_lists.py) enumerates
these witness options, rejects partial unions as soon as they generate
an event not dominated by the target, and checks the final retained
list. It uses idle-coordinate pair values; the comparison explorer
uses the demand-coordinate formula above. The exact length-two scan
found no realizable list requiring four jobs for horizons through 16.
This supports, but does not prove, the conjecture that every realizable
two-entry list has a three-job realization. The elementary lower bound
q+1 gives at least three jobs for any two-entry list.

A proposed `q+1` fleet-size bound fails for three-entry lists. At T=10 the jobs

    (5,4), (7,6), (8,7), (9,3), (10,2)

have raw events `((3,5),(4,5),(5,7),(6,7),(7,8))` and retained list
`((3,5),(5,7),(7,8))`, so the minimum is at most five. Any realization
needs at least four jobs: distinct early rows at deadlines 5, 7 and 8,
and a later partner at deadline 10 for the deadline-8 event. No fleet
of four jobs can realize this list, so it has exactly five jobs as its
minimum. If there are four rows, their deadlines must be 5, 7, 8 and
10. Let their idle counts be x,y,z,w respectively, so `1<=x<=4`,
`1<=y<=6`, `1<=z<=7`, and `2<=w<=8`.

The pair `(8,z),(10,w)` must give k=7. The formula forces either
`(z,w)=(7,2)` or `(1,8)`. Likewise `(7,y),(10,w)` must give k=5,
forcing `(y,w)=(5,2)` or `(2,8)`. In both cases the `(5,8)` pair is
ineligible as a positive event because z is 7 or 1. The minimum
decision index among the remaining deadline-5 pairs is:

| terminal idle w | y | z | minimum k at deadline 5 for x=1,2,3,4 |
|---:|---:|---:|---|
| 2 | 5 | 7 | 1, 2, 2, 1 |
| 8 | 2 | 1 | 1, 2, 2, 1 |

Neither case can produce the required minimum k=3 at deadline 5.
Thus five jobs are necessary, and the displayed fleet is minimal. The
exact search found no three-entry counterexample at smaller horizons
through T=9, and no two-entry counterexample through T=16. These are
bounded searches, not global minimality claims about other list lengths
or horizons.

## Structural questions after the first search · 18 December 2026

- Characterize exactly which increasing requirement lists are realizable;
  the enumeration identifies small missing lists but does not yet yield
  necessary-and-sufficient conditions.
- Prove or disprove three-job realizability for every realizable
  two-entry list, and simplify the exact witness-option criterion.
- For longer prescribed lists, determine the minimum fleet size and
  characterize the job types that attain it. The lower bound `q+1` and
  upper bound `2q+1` leave a genuine gap; the five-job three-entry
  example shows the lower bound is not always attainable.
- Determine whether the strict maximum count has a useful equality-case
  classification beyond the explicit construction above.

The finite fleet enumeration is reproducible through `T=8`; the targeted
inverse search extends selected list questions to larger horizons. Neither
search establishes a general list characterization or the three-job
conjecture.
