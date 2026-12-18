# Adversarial proof audit

Local AI desk audit · 18 December 2026

This note reconstructs the most delicate parts of the candidate argument in
[proof.md](proof.md) and [notice.md](notice.md). It is not an independent
mathematical review: no external mathematician has checked these derivations.
The result remains a candidate theorem, not an independently verified or
externally accepted result.

## Verdict

No counterexample or fatal gap was found in the stated common-start, binary,
exact-energy model. The two most vulnerable claims survive a separate
derivation:

1. The filler-row ordering simultaneously attains each row's tight-set
   capacities in the two different continuations while giving it exactly
   the common-prefix contribution allowed by the capacity bound.
2. The priority current column preserves every suffix-flow cut, not only
   cuts for a selected continuation.

These are proof checks, not substitutes for independent review. The claims
depend on the common start, unit per-slot job capacity, exact row demands,
and prefix observations fixed independently of the realized profile.

## Lower bound: saturated sets and fillers

Let the selected jobs be `(d,a)` and `(H,b)`, with `r=H-d`. A positive pair
requires `r>=2`, `a<=d-1`, and `2<=b<=H-2`. Put

    h = min(a,b-1)
    j = min(r-2,max(0,b-a-1))
    A = a-h
    B = b-h-j-1
    k = 1+max(A,B).

Writing `delta=b-a`, direct substitution gives:

| Range | h | j | A | B | k+h |
|---|---:|---:|---:|---:|---:|
| `delta<=0` | `b-1` | `0` | `1-delta` | `0` | `a+1` |
| `1<=delta<=r-1` | `a` | `delta-1` | `0` | `0` | `a+1` |
| `delta>=r` | `a` | `r-2` | `0` | `delta-r+1` | `b-r+2` |

Consequently `0<=A,B<=k-1`, `k+h<=d`, and `j<=r-2`. These are the boundary
facts needed by the construction; in particular, `U={k+1,...,k+h-1}` is
before `d`, and both hidden sets
`V0={d,...,d+j}` and `V1={d+1,...,d+j+2}` lie in `[d,H]`.

The two selected rows' combined command contribution is identical before
`d`. Before `k`, their labeled choices also agree. At `k` they exchange
one unit between the early and late rows. On the prefix `P=[1,k]`, their
total use is `A+B+1`.

For any row `i`, write `c_i(S)=min(e_i,|S intersect [1,D_i]|)`. If a
feasible profile has command sum `sum_i c_i(S)` on `S`, every feasible
allocation must use exactly `c_i(S)` units of row `i` on `S`: each row is
bounded above by that number and the bounds sum to the command total.
Thus, if a common allocation of `P` extended to both profiles, row `i`
could contribute at most

    C_i = min(k,D_i,e_i-max(c_i(S0),c_i(S1)))

on `P`. The selected pair alone exceeds its two row bounds by one. It
remains to check that each other row reaches both tight-set capacities and
contributes exactly `C_i`.

For the selected rows, the early row's capacities on `(S0,S1)` are
`(h,h-1)` and the late row's are `(h+j,h+j+1)`. Their bounds in the
displayed formula are therefore `a-h=A` and `b-h-j-1=B`. The minima with
`k` and the row deadlines do not reduce these values because
`A,B<=k-1` and `k<d<H`. Their actual combined use on `P` is one larger.

### Filler-row ordering

For an extra job `(D,e)`, set

    u = |U intersect [1,D]|,  q_s = |V_s intersect [1,D]|,
    v = max(q_0,q_1).

For side `s`, order its eligible slots by:

1. eligible slots in `U`, increasing;
2. a block of `v` slots in `[d,H]` that includes all eligible `V_s` first;
3. all remaining eligible slots, increasing.

This order exists even when `D` cuts through a hidden interval. The available
part of `[d,H]` has at least `v` slots, since each `q_s` counts a subset of
that same interval and `v` is their maximum. Use the first `e` slots.
The first `u+q_s` positions are precisely the eligible slots of `S_s`, so
the row uses `min(e,u+q_s)=c_i(S_s)` there. The maximum of its two
capacities is `min(e,u+v)`.

The two orders differ only inside the block at or after `d`; their first
block and the number of selected positions in the second block agree.
Therefore their selected slots before `d` agree. After those first
`u+v` positions, the third block begins with the eligible prefix slots
`P intersect [1,D]`: all other remaining slots are later. Its prefix use is

    min(k,D,max(0,e-u-v))
      = min(k,D,e-max(c_i(S0),c_i(S1)))
      = C_i.

If `D<d`, both `q_s` and `v` are zero, so the same argument applies without
a hidden block. This proves the claimed rowwise extension for every extra
job independently; the proof does not assume the extra rows have the same
schedule in the two continuations after `d`.

Summing the rowwise bounds gives a one-unit contradiction on `P`. This
checks simultaneous tight-set preservation across both profiles; it does not
rely on superposing one fixed filler schedule.

### Exact conflict time

The selected rows' aggregate counts at `k` agree because the unit is
exchanged between them. Each filler uses the same slots before `d` on both
sides. Hence the aggregate profiles agree through `d-1`. The exhibited
labeled schedules agree through `k-1`, while the tight-set contradiction
rules out any common labeled allocation through `k`. Thus the first
unavoidable conflicting decision is exactly `k`, not merely some time no
later than `k`.

For fixed lead `L<L_pair`, every observation at `t<=k` ends by
`t+L<=k+L<=d-1`. Determinism forces the same actions through `k`, contrary
to the common-prefix obstruction. The decision at `k` is included in this
argument.

## Upper bound: all continuations and suffix cuts

At a decision time, fix any observed prefix and any feasible full profile
extending it. The invariant is deliberately per-profile: each such profile
has some offline schedule extending the already committed common columns.
The witness schedule, future row assignments and future allocations may
depend on that profile. Only the current action must be the same across
profiles with the same visible prefix.

For a visible row, all its eligible slots are visible. Assign it to the
largest residual column sums. If a completion assigns it to a smaller
column `v` and omits a selected larger column `u`, then some other
unprocessed row has a `1` at `u` and `0` at `v`; swapping those two row
entries preserves both margins. All unprocessed rows are eligible in both
columns because they have deadlines at least that of the visible row.
Repeated swaps yield the prescribed assignment separately in every
continuation. It is determined by the observed prefix, not its hidden tail.

For the remaining rows, let `A_i` be a row's residual demand before the
current decision and `x_i` its proposed current bit. For a subset `S` of
future slots, write `c_i=|S intersect {t+1,...,D_i}|` and let `q_s` be
the residual command. The residual suffix is feasible exactly when

    sum_{s in S} q_s <= sum_i min(A_i-x_i,c_i)

for every `S`. This is the max-flow/min-cut condition on the network from
future slots to eligible rows, with unit slot-row edges and row-sink
capacity `A_i-x_i`. Equal total demand and supply supplies the complementary
cut inequalities; integer capacities give an integral allocation.

Relative to `min(A_i,c_i)`, selecting row `i` decreases the cut capacity
by one exactly when `A_i<=c_i`. For jobs with deadlines `d<H`, let `c<=C`
be their eligible-slot counts in `S`; then `C-c<=H-d=r`. If the earlier
job is selected, its remaining demand `A` is at least the later job's `B`.
Thus `A<=c` implies `B<=C`: selecting the earlier job costs no more on
this cut than selecting the later one. If the later job is selected, then
`B>A`; exclusion of `1<=B-A<=r-1` gives `B>=A+r`. If `B<=C`, then
`A<=B-r<=C-r<=c`, so both choices cost one; if `B>C`, the selected later
job costs zero. Equal deadlines have equal `c` and `C` and the tie-break
selects the row with at least as much residual demand. Therefore the
priority choice minimizes loss on every cut at once.

The excluded interval follows from the original demands: with
`r=H-d`, both optional rows have been eligible for the first `t-1` slots,
so `|(B-A)-(b-a)|<=t-1`. Reaching the interval requires at least
`m=max(0,a-b+1,b-a-r+1)` changes. If `m>0`, the pair's lead is
`d-1-m`; if `m=0`, the pair's lead is `d-1`. In either case,
`1<=B-A<=r-1` would imply `t+L>=d`, so the early row would be visible
already. The exceptional pair types leave no such interval or make one
of the rows forced. This audits the signs and the timing inequality used
by the priority proof.

The chosen current column is computed only from current residual demands,
the visible rows and the current command, so the same action applies to
all profiles in the information set. Since it preserves every suffix cut
that any feasible current column satisfied, it preserves a completion for
each profile separately. This establishes the induction without requiring
one future allocation to work for multiple tails.

## Variable calendars

For a retained requirement `(k,d)`, its maximal violating calendar is

    F_bar(t) = d-1  for t<=k;   F_bar(t)=T  for t>k.

It is admissible: `k<d`, and both pieces are nondecreasing and at least
the current slot. The two witness profiles agree through `d-1`, so all
observations through decision `k` agree under this calendar; the
common-prefix contradiction then rules it out.

If any admissible calendar `G` violates the requirement, then
`G(k)<=d-1`. Monotonicity gives `G(t)<=d-1` for `t<=k`, and the horizon
bound gives `G(t)<=T` afterwards. Hence `G<=F_bar` pointwise. A policy
with less information could be emulated with `F_bar` by ignoring the
extra commands, so every such `G` also loses. This proves the maximal
violator is sufficient for checking necessity of that requirement.

## Evidence boundary and remaining review

The independent labeled-prefix checker in
[verification/common_prefix.py](verification/common_prefix.py) enumerates
common labeled allocations through the requested prefix, then checks each
profile's suffix independently with integral max flow. Its tests include
the published Mo et al. example, a three-job witness with a common
one-slot prefix but no common two-slot prefix, and the maximal violating
calendars over the fixed small fleet domain. These replays can expose
implementation errors; they do not prove the all-fleet lemmas.

Remaining independent-review priorities are a formal second check of the
filler ordering when a deadline cuts through either hidden set, the
continuation-by-continuation invariant, and the max-flow cut comparison.
No independent review, external acceptance or novelty determination is
claimed here.
