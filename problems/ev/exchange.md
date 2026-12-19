# Five requirements need at most nine cars

Computer-assisted candidate proof · 19 December 2026

Under the [common-start binary model](proof.md#model-and-quantifiers),
let L be the final listed deadline in a realizable list of five
requirements. The worst minimum fleet sizes are

| Exact horizon | Sharp upper bound |
|---|---:|
| L+2 | 8 |
| T ≥ L+3 | 9 |

Thus **M(5) = 9**. The [lower-bound example](five.md) attains
both bounds with L = 22. The result preserves the exact horizon and
the list of information requirements. Individual energy demands,
total energy and feasible command sets may change.

The [previous bound](compression.md) was nine at L+2 and ten later.
We save one job by changing the demand at a single listed deadline,
letting that car use an existing partner. The key existence claim
below is checked with integer arithmetic over unbounded inputs.

## 1. Which jobs matter?

Index the requirements (kᵢ,dᵢ) from 0 to 4, increasing strictly in
both coordinates. A job ending at d has demand x kWh and idle count
u = d−x over the d one-hour slots. We use the [pair rule](inverse.md).
For nonfull jobs (d,x,u) and (h,b,v), a pair is eligible in that order
when h ≥ d+2 and b,v ≥ 2. Its index is

    K = max(1, 2+x−b, 2+u−v).

Call a pair safe if ineligible or if some listed entry satisfies
d ≤ dᵢ and K ≥ kᵢ. At d = dᵢ this is exactly the lower bound
K ≥ kᵢ for eligible pairs. A realizing fleet has all pairs safe
and a witness pair at equality for each listed entry.

Select four witness pairs (Eᵢ,Pᵢ) for i = 1,…,4. All their jobs
end after d₀. We can restore the first entry by adding just one job
at d₀. Indeed its original early demand gives minimum index at least
k₀ against these jobs. P₄ remains eligible. The [interval lemma](compression.md#adjusting-the-demand-at-the-first-deadline)
therefore gives a demand attaining k₀. We may also append a full job
(T,T) if needed. When T = L+2, P₄ already attains the horizon.

If the four pairs use at most seven distinct jobs, we have the desired
bounds. Two more cases follow by using just the last three pairs,
then restoring entries 1 and 0 in that order.

- If d₁ = d₀+1, the two restored jobs cannot interact.
- If k₀ = 1, any eligible partner for the first job permits an
  index of 1 by the interval lemma, whatever the new demand at d₁.

In both cases the last three witnesses survive, and all events
among their jobs are dominated by suffix entries because their
deadlines exceed d₁. The two restorations and possible full job
bring the count to at most nine, or eight at L+2.

## 2. Exchange lemma

Assume k₀ ≥ 2 and d₁ ≥ d₀+2. Keep the four disjoint pairs and
one early witness E₀ of the first entry, nine jobs in all.
All have strictly positive demand and idle counts. Jobs are labelled,
so equal data on distinct cars are allowed. All ordered pairs are
safe. We require the four designated hits, but no hit for E₀.
Its original partner may have disappeared.

**Lemma.** For some i in {1,2,3}, discard Pᵢ and change only the
demand of Eᵢ, allowing its old value. It is possible to keep all
pairs safe and give Eᵢ a witness among the remaining jobs.

For each i and each remaining potential partner (h,b,v), try

    x' = b+kᵢ−2    or    x' = dᵢ−(v+kᵢ−2).

These exhaust equality in K since kᵢ > 1. Discard candidates unless
0 < x' < dᵢ, the chosen partner is eligible and K ≤ kᵢ. Check
safety with every surviving job in both orders. Earlier listed
rows cannot serve as partners. Counting all other early rows after
i and the three surviving partners gives 2(6+5+4) = 30 trials.

**Arithmetic verification.** [The checker](verification/exchange.py)
introduces integer triples (d,x,u) for the nine jobs with
d = x+u and x,u > 0. The first five are E₀,…,E₄ and the last
four P₁,…,P₄. It constrains the five indices and deadlines as above,
requires safety of all 72 ordered pairs and imposes eligibility and
K ≤ kᵢ for each designated hit. There is no deadline cutoff or
assumption of unique partners. The common upper horizon is unnecessary
because no deadline increases.

For an eligible pair, safety expands to the disjunction over j of

    d ≤ dⱼ  and  (2+x−b ≥ kⱼ  or  2+u−v ≥ kⱼ).

The constant 1 can be dropped because all kⱼ ≥ 2. Each trial is
a conjunction using the same tests on substituted counts. The
checker asserts the negation of every trial. An assignment would
give a counterexample to the lemma. Z3 4.13.3 and cvc5 1.3.2
both returned unsatisfiable for this quantifier-free linear integer
formula. This is the computer-assisted step.

## 3. Finish the proof

All unmodified witness pairs survive by disjointness. The replacement
gives the missing suffix hit and safety prevents stronger events.
E₀ still has minimum index at least k₀ and P₄ is still present.
Remove E₀ and restore it by the interval lemma. The modified suffix
cannot be affected by an earlier job. We now have eight jobs. As
before, only a longer horizon can require a ninth. This proves the
upper bounds.

[The implementation](inverse.py) tries the same equalities, rebuilding
the first demand directly and checking the resulting list by the forward
sweep. This can accept more candidates than the lemma requires because
the old first demand need not remain safe. All trial fleets have bounded
size, so the O(n log(n+1)) running time of the original compression
algorithm is unchanged. No solver is used to construct a fleet.

## Replay, controls and limitations

Run `CHECK_FIVE_SMT=1 bash verify-ev.sh` from the repository root
with Z3 on PATH or set `Z3` to its executable. The exchange replay
also checks that forbidding moves at any one of the three positions
leaves a satisfiable counterexample query. This guards against a
vacuous premise. From problems/ev the main formula alone can be
checked with another solver.

```sh
python3 -B -m verification.exchange --emit | cvc5 --lang=smt2
```

The [fixed tests](verification/test_inverse.py) enumerate every
possible replacement demand on three examples, using a separate
pair calculation. Each example needs a different position under the
lemma's fixed E₀ safety test. These controls came from the omission
queries with a first hit, unique designated partners, terminal P₄
at L+2 and L bounded first by 18, then 28. The controls do not
exclude other compression strategies.

The two solvers share this encoding. Neither a checked proof trace
nor an independent review of the reduction is supplied. The argument
does not establish that the same exchange works for longer lists.
