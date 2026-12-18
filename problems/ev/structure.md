# Structure of irredundant disclosure requirements

Exploratory result · 18 December 2026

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

## Open structural questions

- Characterize exactly which increasing requirement lists are realizable;
  the enumeration identifies small missing lists but does not yet yield
  necessary-and-sufficient conditions.
- For a prescribed realizable list, determine the minimum fleet size and
  characterize the job types that attain it. The lower bound `q+1` for a
  list of length `q` is proved, but need not settle the prescribed-list
  problem.
- Determine whether the strict maximum count has a useful equality-case
  classification beyond the explicit construction above.

The finite search is reproducible and small, but neither an apparent
pattern nor the absence of a counterexample beyond `T=8,n=4` establishes
a general list characterization.
