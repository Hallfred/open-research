# 1 · How much advance notice does a charging fleet need?

**Follow-up, 18 December 2026.** The [EV project](../../problems/ev/README.md)
now contains a proposed proof of the fleet conjecture with any number
of deadlines, separate checks and a closer literature comparison.
The original discovery record follows.

**Independently formulated conjecture, 18 December 2026.** All cars are
connected before slot 1. Each charges at 0 or 1 kW for each one-hour slot,
with no losses or discharge. Car i requires exactly a positive integer number
of kWh by its last available slot, either d or H, with d < H. All data are
known except the aggregate command sequence. The operator may request **any**
sequence of integer kW values for which an offline allocation exists. At
slot t the allocator sees commands through min(t+L,H) and commits that
slot's allocation irrevocably. One policy must succeed for every such sequence.

Let L* be the minimum L. **Is L* the maximum of the individual early–late
pair requirements below?** With one deadline use zero. A counterexample
would identify a genuinely collective scheduling constraint. A positive
answer would put an explicit notice period on a flexibility offer, using
only demands and deadlines. Continuous charging, uncertain arrivals and
grid constraints are outside this question.

## What previous work supplies

- [Mo, Chen and Qiu](https://eeqiu.people.ust.hk/wp-content/uploads/2021/09/Differentiated-Energy-Services-Multiple.pdf)
  study supply adequacy with multiple arrival times and deadlines. This
  is the closest starting point for a binary allocation matrix with
  prescribed row and column sums.
- [Mukhi, Loho and Abate, §V, Theorem 7](https://arxiv.org/pdf/2503.23458)
  give a decomposition given a feasible aggregate profile. A different
  decomposition for each complete trajectory need not agree on prefixes.
- [Li et al.](https://arxiv.org/abs/2012.11261) explicitly address causal
  flexibility feedback. [Zachary et al.](https://arxiv.org/abs/2006.16979)
  study heterogeneous storage scheduling and unserved energy. Check any
  reduction to their dispatch objectives carefully. Here every admissible
  request must be met exactly, including each car's terminal energy.
- Search also under online preemptive scheduling with known jobs and
  [unexpected machine breakdowns](https://www.sciencedirect.com/science/article/pii/S0166218X00002663).
  The resource revealed here is the exact number of jobs to run each hour.
  Existing exact aggregation and online control results make priority
  uncertain. The sharp preview length for this particular information
  pattern is the proposed contribution.

## Pair calculation

Write a for the early demand, b for the late demand, r = H−d, δ = b−a.
The proposed pair formula is zero if r = 1, a = d, b ≤ 1 or b ≥ H−1.
Otherwise set

    m = max(0, 1−δ, δ−r+1)
    Lpair = max(0, d−1−m).

For example take (d,a,H,b) = (2,1,4,2). Commands (1,2,0,0) force
the late car to charge first. Commands (1,0,1,1) force the early car.
Both are feasible. This obstruction survives continuous rates in [0,1].
It rules out zero preview even with a known fleet. It says nothing about
policies allowed to shrink the offer.

**Candidate argument for sufficiency.** During overlap, requests of zero
or two are forced. At a singleton, write A,B for remaining demands including
this slot. If either is zero there is no choice. If B ≤ A, serving the early
car is safe for every feasible continuation. In any allocation serving the
late one now, the early one must receive A future units and the late one at
most A−1. Swap with a future early-only hour. Complementing both binary
schedules within their available slots exchanges charging with idling.
Thus serving the late car is safe if B−A ≥ r. These rules cover r = 1.
If b = 1, before that unit is used either A ≥ 1 or the choice is forced.
Complementation covers b = H−1, and a full job is forced throughout.

Otherwise it takes at least m elapsed singleton requests to enter
1 ≤ B−A ≤ r−1, since the difference changes by at most one per hour.
With the stated preview the allocator can then see through d. The late
car's required overlap consumption is determined by the visible overlap
total minus A. Choose a feasible overlap assignment. Every later command
is forced onto that car, and the total after d is fixed by feasibility.

**Candidate argument for necessity.** Complement if δ ≥ r, which replaces
δ by r−δ. We may now suppose δ ≤ r−1 and m = max(0,1−δ).
Put h = a−m ≥ 1 and j = δ+m−1 in [0,r−2]. Assume Lpair > 0.
Use m+1 singleton commands followed before d by h−1 doubles and enough
zeros to fill d−1 slots. This fits since m+h = a ≤ d−1. At slot d
request either two or zero, with respectively j or j+2 singleton requests
in the tail. In the first case exactly m of the initial singletons must
go to the early car, in the second all m+1 must. Both allocations meet
b since h+1+j = b. Any smaller preview hides slot d through the final
initial singleton. Complementation preserves the observation times.
This is a local proof sketch awaiting review.

## Fleet test and next decision

[The survey script](../tools/screen.py) enumerates every binary schedule,
groups schedules by their aggregate, then recursively groups still possible
aggregates by their visible prefixes. A decision must be shared by every
member of a group. It retains only schedules making that decision, requiring
success for all child groups. Feasibility is monotone in L. No pair formula
is used by this oracle. All **546** positive-demand pairs through H = 8
agreed. The maximum-pair prediction agreed on **910** three-car instances
through H = 6 and **1,183** four-car instances through H = 5, with two
distinct deadlines and sorted demands within each class. This finite evidence helped select the conjecture.

For a single deadline serve highest remaining demands first. Swapping
with a future hour as above resolves each inversion. For two deadlines try
to maintain the most balanced remaining vector within each class, and
compare the feasible intervals of how many early cars to serve over all
unseen suffixes. The main risk is that a third car can absorb or mask
a pair's conflict. Even the lower bound needs a proof that the pair
obstruction can be embedded with the other jobs present.

First extend the four-car horizon and compare with an independent backward recursion on
residual-demand histograms using bipartite max flow for suffix feasibility.
Check full jobs, complements, equal deadlines and infeasible commands.
Stop explicit path enumeration before the product of binomial counts
becomes large. A smallest counterexample or an exact three-car theorem
would be useful. Estimate 2–4 person-days, under one CPU-hour and 1 GiB
for the first small tests. No operational claim is made.
