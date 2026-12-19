# Five requirements can force nine cars

Candidate proof · 19 December 2026

For every q ≥ 5 we obtain **M(q) ≥ q+4**, improving the
[previous lower bound](compression.md) by one and refuting our
q+3 conjecture. Here we determine the minimum for a family of lists.
The [subsequent exchange argument](exchange.md) gives the matching
upper bound at five entries, hence **M(5) = 9**.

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

Choose integers s ≥ 11 and

    3 ≤ a,    a+2 ≤ c < f ≤ s−5.

The original family takes a = 3, c = 5 and f = s−5. We allow
all the choices above. Start with these five entries.

| Decision k | Deadline d | Early demand x |
|---:|---:|---:|
| a | s+a | 1 |
| c | s+c | 1 |
| f | s+f+2 | s+f+1 |
| s−3 | 2s−1 | 2s−2 |
| s+1 | 2s | 1 |

Optionally insert any subset of the missing decisions 1 ≤ k ≤ s−3.
For k ≤ c use deadline s+k and demand 1. For k > c use deadline
s+k+2 and demand d−1. Write q for the resulting length.
For instance with the original parameters, inserting just the
decisions 6 through s−6 gives q = s−6, hence every q ≥ 5.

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

### Direct proof

Write xᵢ for demand and uᵢ = dᵢ−xᵢ for idle time. An interior job
with counts (b,v) and deadline at least dᵢ+2 must satisfy

    b ≤ Bᵢ = xᵢ+2−kᵢ    or    v ≤ Vᵢ = uᵢ+2−kᵢ.

Otherwise its pair index is below kᵢ. A partner witnessing kᵢ
must attain equality in at least one of these bounds, since kᵢ > 1.
In particular, a bound below 2 is unusable. We will use

| Row i | Bᵢ | Vᵢ |
|---|---:|---:|
| 1 | x₁+2−a | s+2−x₁ |
| 2 | x₂+2−c | s+2−x₂ |
| 3, 4 | s+4−uᵢ | s+4−xᵢ |
| 5 | x₅+1−s | s+1−x₅ |

**The fifth demand is 1.** Since x₅ ≤ s, its partner R must have
idle count s+1−x₅ ≥ 2 and demand at least s+1+x₅. Hence x₅ ≤ s−1.
For rows 1 and 2 the demand bounds are at most s+1. Applying the
idle bounds to R gives x₁,x₂ ≤ x₅+1.

Suppose x₅ ≥ 2. Row 5 itself is then interior and eligible for row 2.
Its demand exceeds B₂ since x₂ ≤ x₅+1. Therefore

    s+1 ≤ 2s−x₅ ≤ s+2−x₂ ≤ s+1.

Thus x₅ = s−1 and x₂ = 1. Every interior job eligible for row 2
now has idle count at most s+1.

Apply row 3's bounds to R. Its demand is at least 2s > s+3 ≥ B₃,
so V₃ ≥ 2 and x₃ ≤ s+2. Consequently B₃ = x₃+2−f ≤ s−2 since f ≥ 6.
Row 5 is eligible for row 3 and has demand s−1 > s−2. Its idle
count s+1 forces V₃ ≥ s+1, or x₃ ≤ 3. This makes B₃ < 2.
A witness for row 3 must attain V₃ and is eligible for row 2,
so V₃ ≤ s+1. We get x₃ = 3. But row 3 would then be interior
and eligible for row 2 with idle count s+f−1 > s+1, a contradiction.

**Rows 3 and 4 each have one idle slot.** Now x₅ = 1, so R has
idle count s and demand at least s+2. Also x₁,x₂ ≤ 2. Every
interior job eligible for row 2 must again have idle count at most
s+1. For i = 3,4 the bounds on R give either uᵢ ≤ 2 or xᵢ ≤ 4.
In the latter case uᵢ ≥ s+f−2 > s+1, so the row cannot be interior
and xᵢ = 1. But then Bᵢ < 2 and a witness would need idle count
Vᵢ = s+3, impossible by row 2. Thus u₃,u₄ ≤ 2.

In particular V₃,V₄ < 2. If u₄ = 2, row 4 is interior and
eligible for row 3 with demand 2s−3 > s+3 ≥ B₃, impossible.
Thus u₄ = 1. Its witness has demand B₄ = s+3, forcing B₃ ≥ s+3
and hence u₃ = 1.

**The first two demands are 1.** Since B₁ ≤ 1, every interior job
eligible for row 1 has idle count at most s+1. If x₂ = 2, row 2
itself violates this with s+c−2 ≥ s+3 idle slots. Hence x₂ = 1. Its witness
has idle count s+1, forcing V₁ ≥ s+1 and x₁ = 1. This proves the
lemma for every s ≥ 11, including all allowed insertions.

### Optional arithmetic checks

The replay checks the original parameters, the wider range and the
four-row consequence below. Here is the full integer feasibility test used for the lemma.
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
This corroborates the direct argument above.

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

## A longer horizon can reduce the minimum

Delete the first entry of the five-row table. Keep the other four,
optionally inserting any missing decisions c < k ≤ s−3 as before.
One may also add (c−1,s+c−1). Write q for the new length.
The [exact-horizon minimum](inverse.md#changing-the-exact-horizon-for-a-general-list)
is

| Horizon | Minimum |
|---|---:|
| 2s+2 | q+2 |
| 2s+3 | q+1 |
| ≥ 2s+4 | q+2 |

For example (5,16),(6,19),(8,21),(12,22) needs six, five and six
cars at horizons 24, 25 and 26 respectively. With c = 5, f = s−5
and insertions 6 through s−6 the length is s−7, giving every q ≥ 4.

**Lower bound.** Keep the original row numbering. The proof through
u₃ = u₄ = 1 works without row 1. Simply omit the bound on x₁.
In particular x₅ = 1, so row 5's partner needs idle count s.
Row 4's partner needs demand s+3. Both end beyond every listed
deadline. Hence q+1 jobs are necessary. With only q+1 jobs these
partners must coincide and supply the maximum deadline. Their
counts sum to exactly 2s+3.

**Construction.** Give row 2 and the optional preceding row demand
2. They differ by one hour when both present, so neither creates
a pair event with the other. All other early demands are as above.
At 2s+2 use B and C alone as partners. At 2s+3 use the single job
(2s+3,s+3). In either case the largest eligible idle count for
each low-demand row is s and the largest eligible demand for each
high-demand row is s+3. Substitution gives the required indices.
The only interior early jobs occur first, and the partners create
no events among themselves. At larger horizons append a full job.

Thus even though feasibility transfers to the shortest horizon,
a shared partner may have to split there. The extra hour permits
one car to meet both requirements. A still longer horizon needs
another car to attain it.

## Replay and scope

For the four-entry example the default tests also enumerate five-car
fleets. Fix one job at each listed deadline and one interior job at T.
Choose demands backwards, requiring the minimum pair index at each
new deadline to equal its target. Earlier deadlines cannot affect that
minimum. The counts at T = 24, 25, 26 are 0, 2, 0, including both
orientations. This check uses no forced-demand inequalities.

Run `CHECK_FIVE_SMT=1 bash verify-ev.sh` with Z3 on PATH or set
`Z3` to the executable. The ordinary suite checks the finite lemma,
all eight insertion choices for the small example and sample larger
constructions. An additional [experiment](experiments/five_demands.py)
checks the full product of 1,474,200 demand tuples in both orientations
using the demand-difference pair formula and a common partner horizon
of 24. It leaves exactly the table and its complement.

The direct proof needs no solver. The optional SMT check supplies no proof trace.
The finite check shares the scheduling reduction. Independent review,
external acceptance and priority remain open.
