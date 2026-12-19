# Five requirements can force nine cars

Computer-assisted candidate proof · 19 December 2026

For every q ≥ 5 we obtain **M(q) ≥ q+4**, improving the
[previous lower bound](compression.md) by one and refuting our
q+3 conjecture. In particular **9 ≤ M(5) ≤ 10**. We determine the
minimum for a family of lists, leaving the worst case open.

Use the [binary common-start model](proof.md#model-and-quantifiers).
Requirements are (decision slot, command deadline). Jobs are
(deadline in hours, demand in kWh). Only the retained requirements
and maximum deadline T are prescribed.

## The first example

    Requirements     (3,14) (5,16) (6,19) (8,21) (12,22)
    Early jobs       (14,1) (16,1) (19,18) (21,20) (22,1)
    Other jobs       (23,11) (24,14) (24,13)

The minimum is eight at T = 24 and nine at every T ≥ 25, where
one can append (T,T). The main obstruction is that the requirements
at 16, 21 and 22 force three different partners. All three must end
by hour 24. None can supply a longer horizon.

## Family and upper construction

Fix an integer s ≥ 11. Start with the following five entries.

| Decision k | Deadline d | Early demand x |
|---:|---:|---:|
| 3 | s+3 | 1 |
| 5 | s+5 | 1 |
| s−5 | 2s−3 | 2s−4 |
| s−3 | 2s−1 | 2s−2 |
| s+1 | 2s | 1 |

Optionally insert any subset of (k,k+s+2) for 6 ≤ k ≤ s−6
with early demand d−1. Write q for the resulting length. Taking
all insertions gives q = s−6, hence every q ≥ 5. At s = 11 one
may additionally insert any subset of (1,12), (2,13), (7,20)
with demands 1, 1, 19 respectively.

Add the jobs

    A = (2s+1,s),    B = (2s+2,s+3),    C = (2s+2,s+2).

For an early job (d,x) and interior partner (H,b) with H ≥ d+2,
write v = H−b. The [pair index](inverse.md) is

    K = max(1, 2+x−b, 2+d−x−v).

Only A, B, C are interior (both counts at least two), and their
deadlines differ by at most one. For demand 1 the minimum index
uses the largest eligible v. This is s+1 from A except at 2s,
where it is s from C. For demand d−1 the largest eligible b is
s+3 from B. Substitution gives exactly the indicated decisions.
All are retained since the coordinates strictly increase. A full
job at any T > 2s+2 is inert. This proves upper bounds q+3 at the
shortest horizon and q+4 later.

## Forced demands

Select one early witness per original entry and one actual partner
for each. By interchanging demand and idle time in every nonfull
job we may assume the fifth selected demand is at most s. This
preserves eligibility and swaps the two nonconstant terms of K.

**Lemma.** The five selected demands must equal the table above.

Here is the full integer feasibility test used for the lemma.
Index the five rows by i and give them unknown demands xᵢ.

1. Require 1 ≤ xᵢ < dᵢ and x₅ ≤ s. Introduce integer partner
   deadlines Hᵢ ≥ dᵢ+2 and demands 2 ≤ bᵢ ≤ Hᵢ−2.
2. For every selected early row i and every one of the ten jobs,
   require K ≥ kᵢ whenever the job is eligible as its partner.
   Otherwise an earlier decision at dᵢ would invalidate that entry.
3. For partner i of early row i also require K ≤ kᵢ.

These are necessary even with insertions. There is no distinctness
condition and no upper deadline bound. We ignore events originating
at the five partner jobs. Every kᵢ is at least three, so K ≥ kᵢ
is a disjunction of two linear inequalities and K ≤ kᵢ uses both
reverse inequalities. The [Z3 replay](verification/five.py) finds
these conditions satisfiable. Adding that at least one demand
differs from the table gives unsatisfiable over all integers s ≥ 11.
This is the only solver-dependent step in the general proof.

### Separate finite check at s = 11

In this relaxation we may shorten each designated partner to dᵢ+2.
Reduce its two counts b,v without crossing the respective floors

    max(2,xᵢ+2−kᵢ),    max(2,dᵢ−xᵢ+2−kᵢ).

The original counts meet the floors. The floors sum to at most
dᵢ+2 since each is at most the corresponding early count plus one.
Hence the reduction is possible, keeping K ≤ kᵢ. No new early row
becomes eligible to use this partner and indices can only increase.
This is a relaxation of [horizon transfer](inverse.md#changing-the-exact-horizon-for-a-general-list).
The shortened jobs need not form a valid fleet.

Enumerate the early demands backwards. Reject a suffix if a selected
early job violates step 2 with another, or any row lacks a shortened
partner passing steps 2 and 3 against the suffix. Rejection persists
on extending the suffix. The numbers surviving from length one to
five are **10, 88, 61, 2, 1**. The last survivor is the stated row
of demands. The default tests check this calculation without Z3.

## Why the partners cannot be merged or delayed

Take designated partners of the second, fourth and fifth rows,
respectively P, Q and R. At this point use actual deadlines again.

- By the lemma, P has idle count s+1, Q has demand s+3 and R has
  idle count s. Their deadlines are at least s+7, 2s+1 and 2s+2.
- P must end by 2s+1. Otherwise its index with the fifth early row
  would be s, below s+1. Thus its demand is at most s.
- If R ends at least two hours after P, the pair P,R gives index
  3 at P's deadline. This follows from the idle difference of one
  and R's demand of at least s+2. No entry with decision at most
  3 has deadline beyond s+3. Therefore P ends at 2s+1 and R at
  2s+2.
- If Q ends at or after 2s+3 its idle count is at least s.
  Then P,Q gives index at most 3, again impossible. Thus Q ends
  at 2s+1 or 2s+2.

All three partners end beyond the listed deadlines. Their demands
s, s+3 and s+2 distinguish them. Together with q early rows this
forces q+3 jobs, and a deadline beyond 2s+2 requires one more.

## Replay and scope

Run `CHECK_FIVE_SMT=1 bash verify-ev.sh` with Z3 on PATH or set
`Z3` to the executable. The ordinary suite checks the finite lemma,
all eight insertion choices for the small example and sample larger
constructions. An additional [experiment](experiments/five_demands.py)
checks the full product of 1,474,200 demand tuples in both orientations
using the demand-difference pair formula and a common partner horizon
of 24. It leaves exactly the table and its complement.

The general lemma relies on solver answers without a proof trace.
The finite check shares the scheduling reduction. Independent review,
external acceptance and priority remain open.
