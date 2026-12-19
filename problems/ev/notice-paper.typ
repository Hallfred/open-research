#let ink = rgb("#192d42")
#let accent = rgb("#07675f")
#let faint = rgb("#edf5f4")
#let small(body) = text(size: 9pt, fill: ink, body)
#let title = "Minimum advance notice for binary EV charging with a common start"
#set document(title: title)
#set page(paper: "a4", margin: (x: 25mm, top: 26mm, bottom: 24mm),
  header: small([MINIMUM ADVANCE NOTICE #h(1fr) BINARY EV CHARGING]),
  footer: small([Revised draft · 19 December 2026 #h(1fr) #context counter(page).display("1 / 1", both: true)]))
#set text(font: "Libertinus Serif", size: 11.5pt, lang: "en")
#set par(justify: true, leading: 0.55em, spacing: 0.68em)
#set heading(numbering: "1.")
#show heading: set text(fill: ink)
#show heading.where(level: 2): set text(size: 12pt, fill: accent)
#show link: set text(fill: accent)
#set table(stroke: none, inset: (x: 6pt, y: 4pt),
  fill: (_, y) => if y == 0 { faint })
#let panel(body) = block(width: 100%, inset: 10pt, fill: faint, body)
#let ref(url, body) = link(url, body)

#text(size: 24pt, weight: "bold", fill: ink)[Minimum advance notice for binary EV charging with a common start]
#v(6pt)
#panel[
  *Abstract.* An operator announces aggregate charging power one or more
  slots at a time. A controller must assign that power to individual cars
  as each slot begins. We ask how far ahead the operator must commit if
  the controller must serve every profile that admits a schedule with
  full information. For known unit-rate cars available from a common
  start, we characterize all sufficient calendars of prefix announcements.
  Each pair of cars imposes at most one deadline for disclosure. The
  resulting least calendar can be computed in $O(n log(n+1))$ operations
  for $n$ cars. A policy combining two established greedy rules attains it. For each indispensable
  announcement we construct two feasible profiles that force incompatible
  decisions, even in the presence of all other cars. The criterion
  extends to integer charging rates, supply limits and the worst
  case for adaptive requests.
]

= The cost of a late announcement

Consider two cars, one needing 1 kWh by the end of hour 2 and the
other 2 kWh by the end of hour 4. Both connect before hour 1 and
can charge at either 0 or 1 kW in each hour. The operator announces
1 kW for hour 1. Who should charge?

#align(center)[
  #table(columns: (auto, auto, auto), align: left,
    [*Power profile in kW*], [*Hour 1*], [*Reason*],
    [1, 2, 0, 0], [Later car], [Both must charge in hour 2.],
    [1, 0, 1, 1], [Earlier car], [Hour 2 supplies no power.])
]

Revealing hour 2 resolves the conflict. Now add a third car needing
1 kWh by hour 4. Adding its charge to hour 1 in both profiles gives
$(2,2,0,0)$ and $(2,0,1,1)$. The controller can charge the original
two cars in hour 1 in both cases and leave the third car for later.
The original argument breaks down.

Instead use $(1,3,0,0)$ and $(1,0,2,1)$. In the first case every car
must charge in hour 2, so the early car must idle in hour 1. In the
second case the early car must charge immediately. The main difficulty
is to show that, for
every pair that needs advance notice, there are profiles on the
*whole fleet* that retain the conflict.

Duration and deadline are established descriptors of differentiated
energy service [1]. Prescribing all aggregate powers gives a binary
matrix problem with a staircase of unavailable positions [2].
Mo et al. [3, Proposition 11] already show that a causal allocation
can fail. Their two loads have a common start, and their two supply
profiles even agree for two slots. We ask for the exact information
needed for each fleet.

The distinction matters when defining the service offered. A method
may decompose a given full trajectory [4] or guarantee disaggregation
inside an advertised region with feedback [5, abstract]. Here the command set
is fixed at the entire set of profiles feasible with full information.
Every feasible profile consistent with the announcements so far must still
be possible after the next decision.

In scheduling terms, the command gives the number of processors to use
in a slot. Sanlaville and Schmidt [7, §5.3] describe a preemptive
scheduling method that needs event information through the next due
date. Angeli et al. [8, §III.B] exhibit incompatible causal choices
for storage units with different availability windows. Our question
is which binding prefixes suffice and which are necessary, for each
given fleet with binary decisions.

#pagebreak()
= A criterion for all announcement calendars

There are $n >= 1$ known jobs. Job $i$ needs an integer $e_i$ kWh in
the first $D_i$ one-hour slots, with $1 <= e_i <= D_i$. Deadlines are
positive integers and $T = max_i D_i$. All jobs are available from slot 1 and
may pause and restart freely. There are no losses, discharge or
additional feeder limits. A feasible command profile $p$ is the vector
of column sums of some matrix
$ X in {0,1}^(n times T), quad sum_(t=1)^T X_(i t) = e_i, quad
 X_(i t) = 0 " for " t > D_i. $
Entries are power in kW, numerically equal to energy in kWh over
one slot. Each command must be met exactly.

An integer calendar $F$ is fixed before $p$ is chosen. It is
nondecreasing, with $t <= F(t) <= T$. Immediately before committing
column $t$, the controller knows the binding prefix through $F(t)$.
The controller has no other information about future commands.
A calendar is *sufficient* if one deterministic policy succeeds for
every feasible $p$. Thus any two profiles agreeing through $F(t)$
must receive identical allocations through $t$ under that policy.

Write a job as (deadline, demand). Order each pair with unequal
deadlines as $(d,a),(H,b)$, $d < H$. Put $u=d-a$, $v=H-b$.
Call the pair eligible when
$ H-d >= 2, quad u >= 1, quad b >= 2, quad v >= 2. $
Equal-deadline pairs and other ineligible pairs impose no condition.

#panel[
  *Theorem 1.* For each eligible pair define
  $ k = max(1, 2+a-b, 2+u-v). $
  A calendar is sufficient if and only if $F(k) >= d$ for every
  such pair. The same dispatch rule works for all sufficient calendars.
]

For an eligible pair $1 <= k < d$ since $k <= max(1,a,u)$ and $a,u >= 1$.
Let $R$ collect the pairs $(k,d)$ so obtained. The pointwise least
sufficient calendar and the minimum constant number of future slots
are respectively
$ F^*(t) = max( {t} union {d : (k,d) in R, k <= t} ), $
$ L^* = max( {0} union {d-k : (k,d) in R} ). $
The first formula closes the requirements under monotonicity. The
second follows by substituting $F(t)=min(T,t+L)$. In particular, adding
a job cannot decrease $L^*$ because the old pairs persist.

For the example of Mo et al. [3], the jobs are $(3,2),(6,4)$.
The profiles $(1,2,0,1,1,1)$ and $(1,2,2,1,0,0)$ require opposite first
decisions. Their shared prefix already implies $L^* >= 2$. The formula gives $k=1$ and $L^*=2$. The proof below also
supplies a policy at that threshold.

*Interpretation of the index.* For an eligible pair put $r=H-d$. The number $k-1$ is
the distance of $b-a$ from the integer interval $[1,r-1]$. At the start of any slot before $k$, the residual demand of the
later car minus that of the earlier car lies outside this interval. This observation drives the priority rule. The
necessity proof shows the precise cost of failing to disclose the
earlier deadline's command once the interval becomes reachable.

#pagebreak()
= A dispatch rule that preserves every continuation

Assume the inequalities of Theorem 1. At the start of slot $t$,
*every feasible full profile agreeing with the observed prefix has
a schedule extending all commitments so far*. This holds initially.
The policy below uses only visible commands and the current state.
For each full profile separately, we will modify its schedule to
conform to the policy's next column.

== Plan the rows with visible deadlines

This step specializes the generalized Ryser algorithm of Brualdi and
Dahl [9]. Transpose the remaining matrix and order job columns by
decreasing deadline. Their allowed slot sets are nested. Filling from
the right starts with the earliest deadline, whose relevant margins
are all visible.

Ignore completed jobs. While the earliest remaining deadline $d$
satisfies $d <= F(t)$, take a job with that deadline and residual
demand $A$. Place its $A$ charges in the slots with the largest
residual column sums among $t,...,d$. Subtract these charges and set
the row aside. Throughout, break ties between slots by earlier time
and between otherwise tied jobs by input order.

To justify a step, take any extending schedule with the rows already
set aside fixed. Suppose the current row misses a chosen slot $s$
and uses an unchosen slot $w$. The residual sum at $s$ is at least
that at $w$, so another remaining row charges at $s$ and idles at
$w$. Both rows are available in both slots by the common start and
earliest deadline. Swapping the two charges preserves all margins.
Iteration fixes the current row for this schedule. The selected
slots are the same for every continuation.

== Dispatch the remaining rows

For a common deadline, longest remaining duration already gives
causal allocation [10, Theorem 2]. We show when the calendar permits
this priority across different deadlines.

Charge every job whose residual demand equals its number of remaining
slots. Fill the residual current command from the other unfinished
jobs in decreasing order of residual demand, preferring earlier
deadlines on ties. The invariant guarantees enough power for forced
jobs and enough optional jobs to fill the remainder.

Consider two optional jobs with original data $(d,a),(H,b)$ and
residual demands $A,B$, where $r=H-d>0$. We claim
$ B <= A quad "or" quad B >= A+r. $
For $r=1$ this follows from integrality. An originally full early job could
never be optional. If $b=1$ then $B<=A$, and if $b>=H-1$ then
$B>=H-t>=A+r$. Otherwise the pair is eligible. The distance of
$b-a$ to $[1,r-1]$ is $k-1$. Each past slot changed the demand difference
by at most one. Reaching that interval requires $t>=k$, whence
$F(t)>=F(k)>=d$, contrary to this row still being present.

For a fixed continuation, consider a schedule that charges a lower-priority optional job
while omitting one chosen by the rule. If the early job has priority, it has
$A$ future charges against only $B-1$ for the other job. Exchange
their current bits and their bits at a future early charge when the
later job is idle.
This also works for equal deadlines. If the later job has priority,
at least $B-r>=A$ of its $B$ future charges occur by $d$, against just
$A-1$ early charges. The same exchange works. Each exchange eliminates
a mismatch without disturbing the rows set aside.

Commit the current column and discard the provisional future plan.
Every continuation still has a schedule, and the next announcement
only restricts the set of continuations. This proves sufficiency.

#pagebreak()
#set par(leading: 0.54em, spacing: 0.65em)
= Why a missed announcement can force failure

Fix an eligible pair with index $k$. We construct two profiles
agreeing through $d-1$ that admit no common allocation on $P=[1,k]$.
If $F(k)<d$, monotonicity then forces the same observations and
actions through $k$, a contradiction. Intervals below are inclusive
sets of slots, empty when reversed.

== A capacity bound on common actions

On any set $S$, job $i$ can supply at most
$c_i(S)=min(e_i, |S inter [1,D_i]|)$ units. If the command sum
equals the sum of these capacities, call $S$ tight. Every job must
then attain its capacity in every schedule of the profile. For tight
sets $S_0,S_1$ in the respective profiles, both disjoint from $P$,
a common allocation on $P$ can use at most
$ C_i = min(k,D_i,e_i-max(c_i(S_0),c_i(S_1))) $
units from job $i$. We will exceed the sum of these bounds by one.

== Two distinguished jobs

Put $r=H-d$, $h=min(a,b-1)$, $j=min(r-2,max(0,b-a-1))$,
$A=a-h$ and $B=b-h-j-1$. Direct substitution gives

#align(center)[
#table(columns: 6, align: center,
  [$delta=b-a$], [$h$], [$j$], [$A$], [$B$], [$k+h$],
  [$delta<=0$], [$b-1$], [0], [$1-delta$], [0], [$a+1$],
  [$1<=delta<=r-1$], [$a$], [$delta-1$], [0], [0], [$a+1$],
  [$delta>=r$], [$a$], [$r-2$], [0], [$delta-r+1$], [$b-r+2$])
]
Thus $k=1+max(A,B)$, $h>=1$ and $k+h<=d$. Put
$ U=[k+1,k+h-1], quad V_0=[d,d+j], quad V_1=[d+1,d+j+2]. $
Take $S_l=U union V_l$ for $l=0,1$. Both hidden blocks end by $H$.
The complete charging sets for the two jobs are

#align(center)[
#table(columns: 3, align: left,
  [*Job*], [*Profile 0*], [*Profile 1*],
  [Earlier], [$[1,A] union U union {d}$], [$[1,A] union U union {k}$],
  [Later], [$[1,B] union U union V_0 union {k}$], [$[1,B] union U union V_1$])
]
The rows have the required sizes. The aggregate agrees through $d-1$
since the two jobs trade slot $k$. In profiles 0 and 1 the earlier
job attains capacities $h,h-1$ and the later job attains $h+j,h+j+1$.
Thus the bounds $C_i$ are $A,B$, yet the pair supplies $A+B+1$ units
on $P$ in either profile.

== Add every other job

For an extra job $(D,e)$ let $u=|U inter [1,D]|$,
$q_l=|V_l inter [1,D]|$ and $v=max(q_0,q_1)$. In profile $l$ order
its slots by taking eligible $U$ first, then $v$ slots of $[d,D]$
starting with all eligible $V_l$, then everything left. Sort eligible
$V_l$ and the padding separately in increasing order, keeping the
padding last within the block. Sort $U$ and the final group increasingly. The block fits because both eligible hidden
sets lie in $[d,D]$. Charge in the first $e$ positions.

The job saturates $S_l$ since its eligible part occupies the first
$u+q_l$ positions. The larger of the two capacities is $min(e,u+v)$. The final group receives $max(0,e-u-v)$ charges
and starts with the eligible part of $P$. Thus the use on $P$ is $min(k,D,max(0,e-u-v))=C_i$. The orders have equal initial block lengths and the same remaining slots before $d$, so the two schedules agree there. Summing the
constructed rows makes both sets tight and leaves the one-unit
contradiction intact. This proves necessity and Theorem 1.

#set par(leading: 0.55em, spacing: 0.68em)

#pagebreak()
= From pairs to an announcement schedule

== A minimal list of requirements

Sort the requirements by increasing $k$, breaking ties by decreasing
$d$. Retain a pair only when its deadline exceeds every previously
retained deadline. Both coordinates then increase strictly. A discarded
entry follows from an earlier one by monotonicity. Removing any
retained entry $(k,d)$ from this reduced list makes its own inequality
fail for the least calendar generated by the rest. Indeed, earlier
retained deadlines and $k$ itself are smaller than $d$, and later
entries have yet to apply. There are at most $n-1$ retained entries
since the largest deadline cannot be the earlier one in a pair.

== Computing the list without enumerating all pairs

For a fixed earlier job, only the smallest $k$ matters. The comparison
$a-b >= u-v$ is equivalent to $b-v <= a-u$. This splits the search
over eligible later jobs into two ordered queries.

#align(center)[
  #table(columns: 3, align: left,
    [*Later jobs*], [*Decision index*], [*Query*],
    [$b-v<=a-u$], [$max(1,2+a-b)$], [Largest demand $b$],
    [$b-v>a-u$], [$max(1,2+u-v)$], [Largest idle count $v$])
]

Process jobs in decreasing order of deadline. Skip full early jobs.
A second pointer inserts each later job with both counts at least two
as soon as $H>=d+2$. An inserted job remains eligible. Rank the
distinct demand-minus-idle values once. Store prefix maxima of demand
in rank order and prefix maxima of idle count in reverse rank order.
Each query uses the appropriate prefix, excluding equality in the
second query. A missing maximum contributes no candidate. Keep the smaller available index for each earlier job before pruning.

An insert-only binary indexed tree [6] suffices for each order.
The cell at position $i$ covers the interval ending there of length
equal to the least significant set bit of $i$. Subtracting this bit
successively decomposes a prefix into disjoint cells. Adding it
successively visits the cells to update on insertion. Each step
takes a maximum, retaining an attaining index. Sorting, querying
and pruning take $O(n log(n+1))$ operations and $O(n)$ words of
$O(log(n+T+1))$ bits. No array indexed by time is needed.

== Block announcements

Partition the slots into consecutive blocks. If each block is announced at its start, a boundary
after $s$ is forbidden exactly when some retained entry has
$k<=s<d$. All remaining boundaries can be used simultaneously.
For jobs $(2,1),(6,1),(8,4)$ the reduced list is $(1,2),(3,6)$. The table shows the last slot known at each decision.

#align(center)[
  #table(columns: (auto,) + (21pt,)*8, align: (left,) + (center,)*8,
    [*Decision slot*], ..range(1,9).map(t => strong(str(t))),
    [Least calendar], [2],[2],[6],[6],[6],[6],[7],[8],
    [Fixed lead of three], [4],[5],[6],[7],[8],[8],[8],[8])
]
Here the finest blocks are 1–2, 3–6, 7 and 8. The least calendar
attains the same peak lead as the fixed rule. Yet only seven future
slots are visible in total across the eight decisions, counting repeats,
compared with eighteen for the fixed rule.

#pagebreak()
= Checks and scope
#show raw: set text(size: 9pt)

The theorem follows from the two constructions. To test the information
timing separately, we enumerated labeled schedules for each small
fleet and grouped them by aggregate profile. Initialize each full profile with all its labeled schedules and work backwards. For every observed prefix at decision
$t$, truncate the surviving histories of each possible next observation
to $t$ columns and intersect the resulting sets. Retain empty sets. Require a nonempty result separately for every first observation. A surviving history can be extended separately
after each next observation, which gives the converse by induction.

#align(center)[
  #table(columns: 3, align: (left, right, right),
    [*Test*], [*Instances*], [*Disagreements*],
    [Sufficiency against the labeled game], [33,987], [0],
    [Dispatch at the least calendar], [29,871], [0],
    [Ordered queries against direct pairs], [19,062], [0])
]

The game covers every multiset of two or three cars with deadlines
through 5 and four cars through 4, with all integer demands and
all admissible calendars at each fleet's actual horizon. Of these
games, 1,944 had no winning policy. The dispatch test checks every
feasible fleet/profile combination in the same range. The ordered
queries test covers three cars through 8 and four through 6.

We also fixed each of the 462 eligible pairs through horizon 10
and simultaneously added one job of each of the 66 types through
horizon 11. The constructed schedules passed checks of feasibility,
prefix agreement, tightness and the common capacity deficit in
every case. These finite checks use integer arithmetic.

The controller needs accurate deadlines and exact announcements.
A later arrival could prevent the exchange in Section 3.1. Letting
the supplier choose when to announce could convey information
through timing alone. We exclude both variants and forecast
revisions. Sections 7 and 8 treat integer rates, supply bounds and
requests initiated by the controller. If only
a subset of feasible profiles is offered, the same policy still works,
but the two profiles needed to prove necessity may be absent.

== Reproduction

From the accompanying EV directory use Python 3.10 or later.

```
python3 -B -m unittest verification.test_preview verification.test_notice
```

The labeled game enumerates all feasible row schedules before
examining announcement histories. The direct pair comparison uses
a quadratic loop over jobs. Neither check calls the dispatcher to
decide whether a calendar is sufficient.

#pagebreak()
= Power limits and integer charging rates

#panel[
  *Theorem 2.* Allow car $i$ any integer power from 0 to $c_i$ kW
  and require exactly $E_i$ kWh by $D_i$, with positive integers
  $c_i,E_i$ and $E_i <= c_i D_i$. Announcements either specify the
  exact aggregate throughout or give upper bounds throughout.
  For both services Theorem 1 applies to the following unit rows.
  Write $E_i=q_i c_i + r_i$ with $0 <= r_i < c_i$. Use $r_i$ rows
  of demand $q_i+1$ and $c_i-r_i$ of demand $q_i$, all due at
  $D_i$. Drop zero demands.
]

== When unused power can be discarded

First take unit rows. A bound $p_t$ is a nonnegative integer in kW.
Every sequence of bounds admitting a schedule is allowed. Unused
capacity expires each hour, with no cost or opportunity to buy
extra power. In particular every feasible exact profile is an allowed
sequence of bounds. Its total energy equals the fleet requirement,
so every bound must bind. Section 4 therefore still proves necessity.

For sufficiency, use residual capacities in Section 3.1. Consider a
completion of the observed prefix after setting aside earlier rows.
If the current row needs to move a charge from $w$ to a chosen slot
$s$, do so directly if there is spare capacity at $s$. Otherwise,
among rows still under consideration,
$ "use"(s) = "capacity"(s) >= "capacity"(w) >= "use"(w). $
As the current row uses only $w$ of these two slots, some other row
uses only $s$. The original exchange works. This fixes the same
visible rows for every possible continuation.

After forced charges, take as many optional rows as the remaining
current capacity permits, up to their number. Any completion using
fewer can move a future charge of an idle optional row to the present.
Repeat to obtain the required count. The priority exchanges of
Section 3.2 now preserve the resulting column totals. Thus the
invariant holds even though different completions may leave different
amounts of power unused.

== Translating policies without seeing future commands

The decomposition is due to Nayyar et al. [11, Definition 2 and
Lemma 1]. We need both translations to preserve every decision prefix
with distinct car deadlines. Sum the unit decisions for each car in
one direction. In the other, cycle through labels $1,...,c_i$ in order,
starting at 1. On seeing the car take $x$ kW, assign one unit each to
the next $x$ labels and resume at the next unused position in the
cycle next hour. No label repeats within an hour. After $E_i$ units
the first $r_i$ labels have one extra unit each. Zero-demand labels
never receive a unit. Each translation preserves every aggregate
and uses only decisions already made. Hence either policy simulates
the other with identical observations. This proves Theorem 2.

Only two positive row types per car can occur. Repetition adds no
pair inequality, so Section 5 takes $O(n log(n+1))$ operations on
input-sized integers, counting quotient and remainder as one operation.
For cars $(D,E,c)=(2,1,1),(4,3,2)$, the second car contributes demands
2 and 1. Rounding both down to 1 would miss the requirement $(1,2)$.
The calculation concerns the calendar. Our dispatcher explicitly
keeps $sum_i min(E_i,c_i)$ unit rows, which can be large for inputs
given in binary.

Intermediate powers matter. A car needing 2 kWh by hour 2 at a cap
of 2 kW can follow $(1,1)$. A charger limited to off or full power
cannot. The reduction would change the feasible set for that device.

#pagebreak()
= Asking for more information during dispatch

Suppose the controller always sees the current value and retains
earlier announcements. Before each decision it may repeatedly ask
for the next value of the fixed profile. Only the controller chooses
when to ask. The reply contains only that value, with no timing signal.
Let $H_pi(p,t)$ be the last slot read by deterministic policy $pi$
by the time it commits slot $t$ on feasible input $p$.

#panel[
  *Corollary 3.* In either service of Theorem 2 every successful
  policy has $max_p H_pi(p,t) >= F^*(t)$ at every $t$. One policy
  attains equality simultaneously for all $t$ and can sometimes
  read strictly less on individual inputs.
]

For each pair requirement $(k,d)$, Section 4 gives two profiles
agreeing through $d-1$ with no common decisions through $k$.
The translations in Section 7.2 preserve this obstruction even
for physical car decisions. Until requesting $d$, the controller
receives identical answers on the two inputs. Thus it must request
$d$ on both by decision $k$. Retaining information and seeing the
current value gives the bound. Different slots may have different
witnesses. The least fixed calendar attains the bound.

== A policy that can save requests

Recompute the first requirement on the unfinished unit rows, taking
now as slot 1, subtracting elapsed time from each deadline and using
the remaining demands. Ask through the largest deadline required at
this first decision, in original time. Keep any longer prefix already
known. Use the dispatch rule once, then repeat. This is a valid first
step of the residual least calendar enlarged to retain the known
prefix. Values beyond the last unfinished deadline can be ignored.
Every feasible continuation extends the new decision by Section 3
or 7.1, which permits replanning.

No request goes beyond $F^*(t)$. A residual pair triggering now has
optional rows with demands $A,B$ and $1 <= B-A <= H-d-1$ for its
original deadlines $d,H$. The early row still has an idle slot,
the later at least two charges and at least two idle slots. Thus the
original pair was eligible. Its demand difference moved at most $t-1$
since the start, so $k<=t$ and $F^*(t)>=d$.

Skip new requests if current power is zero or at least the number of
unfinished rows. Zero forces idling. At saturation, after fixing visible
rows, every remaining row can charge now. Exact power forces this,
and for bounds any missing charge can be moved forward.

#align(center)[
#table(columns: 3, align: (left, center, center),
  [*Exact profile for $(3,1),(5,3)$*], [*Last slot read by hour 2*], [*Early car by hour 2*],
  [0, 1, 1, 1, 1], [2], [Policy leaves idle],
  [1, 1, 0, 1, 1], [3], [Must charge],
  [1, 1, 2, 0, 0], [3], [Must idle])
]

Here $F^*(2)=3$. After an idle first hour the difference remains 2,
outside $[1,1]$. On the last two inputs the policy charges the later
car first and the difference falls to 1. This illustrates savings
without asserting optimality on individual inputs.

== Check on physical schedules

Run `python3 -B -m unittest verification.test_extensions`. We used
all two-car fleets with caps 1 and 2, deadlines through 4 and all
positive admissible energies, plus three further fleets. Bounds
ranged up to the sum of the caps in each slot. Enumerating physical
schedules directly for these 203 fleets gave
agreement in 4,332 calendar games. Both policies succeeded on 2,182
exact and 16,746 upper-bound inputs. The adaptive maximum matched
$F^*$ at every decision for each fleet and service.

#pagebreak()
#heading(numbering: none)[References]
#set text(size: 11.6pt)
#set par(justify: false, spacing: 0.62em)
#enum(numbering: "[1]", indent: 0pt, body-indent: 0.55em,
  [W. Chen, L. Qiu and P. Varaiya. #ref("https://doi.org/10.1109/CDC.2015.7403358")[Duration-deadline jointly differentiated energy services.] IEEE Conference on Decision and Control, 7220–7225 (2015).],
  [W. Chen, Y. Mo, L. Qiu and P. Varaiya. #ref("https://doi.org/10.1016/j.laa.2016.08.020")[Constrained (0,1)-matrix completion with a staircase of fixed zeros.] _Linear Algebra and its Applications_ 510, 171–185 (2016).],
  [Y. Mo, W. Chen, L. Qiu and P. Varaiya. #ref("https://arxiv.org/abs/1906.02904v1")[Market implementation of multiple-arrival multiple-deadline differentiated energy services.] arXiv:1906.02904v1, §5, Proposition 11 (2019).],
  [K. Mukhi, G. Loho and A. Abate. #ref("https://arxiv.org/abs/2503.23458v2")[Exact characterization of aggregate flexibility via generalized polymatroids.] arXiv:2503.23458v2, §V (2025).],
  [X. Wang, S. Wang, L. Du and Y. Chen. #ref("https://doi.org/10.1109/TTE.2025.3593904")[Online hierarchical aggregate power flexibility characterization of EV charging stations with disaggregation feasibility guarantee.] _IEEE Transactions on Transportation Electrification_ 11, 13274–13286 (2025).],
  [P. M. Fenwick. #ref("https://doi.org/10.1002/spe.4380240306")[A new data structure for cumulative frequency tables.] _Software: Practice and Experience_ 24, 327–336 (1994).],
  [E. Sanlaville and G. Schmidt. #ref("https://doi.org/10.1007/s002360050143")[Machine scheduling with availability constraints.] _Acta Informatica_ 35, 795–811 (1998).],
  [D. Angeli, Z. Dong and G. Strbac. #ref("https://arxiv.org/abs/2203.08659")[On optimal coordinated dispatch for heterogeneous storage fleets with partial availability.] arXiv:2203.08659 (2022).],
  [R. A. Brualdi and G. Dahl. #ref("https://doi.org/10.1007/978-0-8176-4543-4_6")[Constructing (0,1)-matrices with given line sums and certain fixed zeros.] In _Advances in Discrete Tomography and Its Applications_, 113–123 (2007).],
  [A. Nayyar et al. #ref("https://arxiv.org/abs/1404.1112")[Duration-differentiated services in electricity.] arXiv:1404.1112 (2014).],
  [A. Nayyar, M. Negrete-Pincetic, K. Poolla and P. Varaiya. #ref("https://arxiv.org/abs/1409.7034")[Rate-constrained energy services: Allocation policies and market decisions.] arXiv:1409.7034 (2014).])
