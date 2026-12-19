# EV notice results and verification

**19 December 2026.** The [nine-page draft](notice-paper.typ) passed
the [targeted recheck](review/findings.md) without a requested correction.
The remaining [Wang comparison](literature.md#ev2-source-check) limits
priority claims. No human review or external acceptance is recorded.

| Scope | Current replay | Evidence |
|---|---|---|
| Forward paper, §§1–6 | 15 tests | [Binary fleets and calendars](#verification) |
| Forward paper, §§7–8 | 4 tests | [Integer powers and adaptive queries](#bounded-extensions--19-december-2026) |
| Separate inverse project | 16 default tests and optional solver checks | [Inverse results](#inverse-results--19-december-2026) |

Run `bash verify-ev.sh` for all 35 default tests. The reviewer and the
local archive replay reproduced the 19 forward tests. The finite
checks support the proofs within the tested ranges. Earlier test
counts below refer to the suite at each stage.

## Candidate result

The [derivation](proof.md) gives the exact minimum preview L* for a known
fleet whose unit-rate jobs are all available from slot one. A job is
(deadline, required hours) with positive integer demand at most its
deadline. For (d,a), (H,b) with d < H, put r = H−d. Take zero for
equal deadlines, r = 1, a = d, b = 1, or b ≥ H−1. Otherwise take

    max(0, d−1−max(0, a−b+1, b−a−r+1)).

Take the maximum over pairs, or zero for a single job. The quantity is
the number of **additional** one-hour commands required. The controller
uses only this much notice. The opposing profiles are chosen from the
entire set feasible with full information.

The base model excludes flexible arrival times, noisy previews, varying
power ratings, opt-outs and discharge. See the [integer-rate extension](extensions.md) below.
The fleet is fixed before the operator chooses a profile. A service product restricted to a subset of profiles
could need less notice.

## Variable notice

The [stronger candidate](notice.md) characterizes all sufficient fixed
calendars of exact prefix announcements. Each positive pair requires
seeing through d when deciding k = d−Lpair. An increasing list of at
most n−1 such requirements suffices, computable in O(n log(n+1))
integer operations and O(n) words. The least calendar and the finest
feasible partition into announcement blocks follow from this list.
The operator cannot convey extra information by changing the calendar
in response to the chosen profile.

## Verification

Run `bash verify-ev.sh`. [Six tests](verification/test_preview.py)
exercise three checks using only exact integers. Each fleet is an
unordered multiset, allowing repeated jobs and full jobs, with the
indicated maximum allowed deadline. The named tests also change order.

| Cars | Game horizon cap | Fleets | Policy horizon cap | Fleets |
|---:|---:|---:|---:|---:|
| 1 | — | — | 6 | 21 |
| 2 | 8 | 666 | 6 | 231 |
| 3 | 6 | 1,771 | 5 | 680 |
| 4 | 5 | 3,060 | 4 | 715 |
| Total | | 5,497 | | 1,647 |

1. [Backward induction](verification/game.py) agreed on all 5,497
   fleets, including every fleet from the [survey](../../discovery/candidates/preview.md).
   It checks feasibility at L and, for L positive, failure at L−1.
   Extra information can be ignored, so these two decisions suffice.
2. [The witness checker](verification/check.py) obtained all 1,251
   positive bounds from the examples produced by [preview.py](preview.py).
   It reconstructs both aggregate profiles and the first differing slot,
   verifies each row, checks tightness from column totals and tries
   disjoint initial prefixes for a capacity contradiction. It receives
   neither pair parameters nor the formula's value. The dispatcher also
   ran on both examples. Tests reject bad energy, duplicate slots,
   missed deadlines, slack sets and matching profiles.
3. Independently enumerating row subsets, summing columns and removing
   duplicate profiles gave 33,678 feasible fleet/profile pairs over the
   1,647 policy fleets. The dispatcher received only the prescribed window.
   Reconstructing rows from its bits verified every deadline, energy and
   command. Additional cases cover prior literature, ties, forced jobs,
   both orientations of a large demand difference and revised previews.

With N = H(H+1)/2 job types at cap H the number of multisets of n jobs
is binomial(N+n−1,n). Counts in the table are for these finite sets.
There are no stored numerical answers or external certificates. The
general theorem rests on the proof. The finite checks and the exploratory
runs are local evidence, with no external review or novelty
determination.

### Additional checks after desk review

The [notice tests](verification/test_notice.py) run under the same
command. Counts below overlap the original fleets.

- A [labeled schedule solver](verification/calendars.py) tested every
  nondecreasing calendar for every multiset with two or three cars
  through horizon 5 and four cars through horizon 4. The horizon of
  each fleet is its last deadline. Of 33,987 fleet/calendar games,
  32,043 admitted a policy and 1,944 did not. All agreed with the
  proposed criterion. For block calendars the test also checked the
  forbidden boundaries directly. With the least calendar, the
  dispatcher produced a valid labeled schedule on all 29,871
  fleet/profile combinations.
- Fix each of the 462 positive pairs through horizon 10. Add one
  job of **every** type through horizon 11 simultaneously, including
  duplicates of the original pair. Force that pair in the witness
  generator even when a more demanding pair exists. The checker recovered
  the specified (k,d) from the two tight sets and schedules in all
  cases. The selected rows agreed before k and each of the 66 added
  rows agreed before d.
- For 19,062 fleets (three cars through 8, four through 6), reverse the
  input order and compare the full least calendar from a direct pair
  loop with the sweep. All agreed, both retained coordinates increased
  strictly and a checked conflict supported every retained requirement.
- Named cases test merging adjacent requirements, missing an announcement,
  extra notice, withdrawal of promised entries, and computing requirements
  with deadlines as large as 10⁴⁰+2 without expanding the horizon.

### New independent checks and structural exploration

- [common_prefix.py](verification/common_prefix.py) searches for one
  **labeled** allocation of the first `k` columns that works for both
  profiles. It enumerates prefix row choices, then checks each complete
  suffix separately by integral bipartite max flow. It uses neither the
  preview formula nor the production dispatcher. Tests include the exact
  Mo et al. Proposition 11 profiles, a three-job witness that admits a
  common one-slot prefix but not a common two-slot prefix, and additional
  pair witnesses.
- For each retained `(k,d)`, the calendar tests form
  `F(t)=d-1` through `k` and `F(t)=T` afterwards. They check admissibility,
  failure, and pointwise domination of every enumerated calendar violating
  that requirement. The general reduction from all violators to this
  maximal one is proved in [notice.md](notice.md); finite replay only
  checks the implementation on the tested fleets.
- The overlapping irregular calendar `(3,3,4,5,5)` is sufficient for
  `(2,1),(3,1),(5,3)` and is replayed through the flexible dispatcher for
  every feasible profile in that small instance.
- [experiments/structure.py](experiments/structure.py) is an exploratory
  search and is not part of `verify-ev.sh`. It enumerates all unordered
  fleets with `n=2,3,4` and `T=4,...,8`, deriving retained lists from a
  direct pair formula. The maximum count agrees with the proposed sharp
  bound `min(n-1,max(0,T-3))`. It also finds that not every abstract
  increasing list is attainable. See [structure.md](structure.md) for
  the conditional proof, explicit extremal fleet, counts and a
  counterexample to the naive list conjecture.

### Why the labeled solver tests the policy quantifiers

Enumerate all choices of allowed slots for each car and group the
resulting labeled schedules by aggregate profile. At the last decision
the full profile is visible and these are exactly its winning histories.
Work backwards from t+1 to t. Group the child observations by the
prefix visible at t. In each child truncate every winning history to
its first t columns, then intersect these sets across children. A
surviving history allows some winning extension in each child, chosen
after that child's observation. Conversely a single policy must use
the same history across all these children. Any empty intersection
defeats the policy because every such observation arises from an
offline-feasible profile. At t = 1 a choice for each initial observation
suffices. This solver uses neither histogram symmetry nor the pair
formula. Its exponential storage limits the horizons used in replay.

## What the game solver knows

A histogram counts remaining jobs by (slots left, units left). At each
step choose how many from each type to charge, forcing those with equal
positive counts of slots and units. Decrease time, subtract the selected
units and drop completed jobs. Every move has at least one continuation
if future commands are unrestricted, since every row individually fits.
Jobs of the same type can be relabeled without changing future options.

The state stores the controller's actual histogram, a queue of unserved
visible commands and a **set** of offline histograms after the entire
revealed prefix. Initially the queue is empty and the set contains just
the starting histogram. The set includes offline choices inconsistent
with past controller decisions. Omitting those would let an earlier
mistake remove a legitimate future command from the game.

- When the queue has fewer than L+1 commands, require a win for **every**
  next command possible from any offline state. For each such command,
  take the union of all resulting offline states.
- With a full queue, require **some** controller move matching its head
  that wins after dropping the head. The offline set stays fixed.
- Pad the horizon with zeros. When the actual jobs are exhausted the
  queue must be all zeros and the only offline state empty.

These are the quantifiers of an irreversible policy. Every revealed
prefix extends to a legal profile and the actual histogram loses one
time unit per decision. Zero padding supplies no new information. This
justifies the recursion without using any exchange argument or the pair
formula. It can require exponentially many states. Keep replay caps
small and run larger stress tests separately.

## Inverse results · 19 December 2026

These are local candidate derivations conditional on the forward
pair rule. T is the exact last deadline and the input is the list of
irredundant requirements, with k and d both strictly increasing.

- **Two entries.** For (k,d),(l,D), put s = d−k and t = D−l.
  Within the coordinate bounds the list is realizable exactly when
  k = 1, t ≤ s or l ≤ s+1. Every realizable pair needs exactly three
  jobs. This [condition](inverse.md#complete-two-entry-classification)
  is necessary for every subpair. The triple (2,4),(3,6),(5,7)
  passes all three pair checks and is impossible at every horizon.
- **Longer lists.** A leading slot-1 requirement can be removed at
  a cost of one row when the suffix is nonempty. For lists starting
  at k > d−k, the [lead restrictions](inverse.md#arbitrary-lengths-when-the-first-decision-exceeds-its-lead)
  give a linear-time test and minimum construction with q+1, q+2 or
  q+3 rows for q entries. For (3,5),(5,7),(7,8) the minimum is five
  at T = 10 and six for T ≥ 11.
- **General lists.** For last listed deadline L, existence is
  [independent of the horizon](inverse.md#changing-the-exact-horizon-for-a-general-list)
  once T ≥ L+2. Minimum size stabilizes by 2L+1. The
  [symbolic method](symbolic.md) gives an exact search with polynomial
  bit cost for fixed list length. A general closed form is open here.

### Local checks

The [three inverse tests](verification/test_inverse.py) bring
`bash verify-ev.sh` to 16 tests. For every two-entry target at each
exact horizon 5 through 12, direct enumeration of the possible
three-job demands found 1,060 realizable targets out of 1,254. All
agreed with the classification. Infeasibility with more rows uses
the proof. Further checks cover adjacent deadlines, strict final
drops, unsupported lists and large integer deadlines.

The [separate experiment](experiments/check_inverse.py) compared
with the handoff's [witness enumerator](experiments/inverse_lists.py)
on all 4,352 lists covered by the closed formulas at horizons 4 through
11, and all 480 lists of length at most three at horizons 4 through 9
for the symbolic method. The domains overlap. The availability of a
solution and the minimum size agreed throughout. The forward sweep
checked each returned fleet. Both arithmetic paths also agreed with
direct box enumeration on 600 seeded systems of one to three variables.
These tests concern inversion of the pair rule. They inherit its
mathematical assumptions and do not independently establish the
charging theorem.

## Fleet compression · 19 December 2026

Conditional on the forward pair theorem, the largest possible minimum
fleet for three retained requirements is **six**. For q ≥ 3 the
[compression proof](compression.md) gives q+3 ≤ M(q) ≤ 2q. With
consecutive first deadlines the upper bound is 2q−1, sharp for q = 4.
A horizon equal to the last retained deadline plus two saves one row
in either upper estimate. Only the exact horizon and notice list are
preserved.

Two more [inverse tests](verification/test_inverse.py) bring the EV
suite to 18 tests. They check reconstruction on named fleets and compare
15,456 first-demand queries to direct evaluation at every early demand.
The domain consists of deadlines 2 through 7, every possible index and
every unordered pair of later job types through horizon 10 with
repetitions. These checks use the original pair calculation independently
of the interval scan. The symbolic experiment now uses the reduced upper
bounds. Its prior small-domain comparisons still agree.

## First decision equal to lead · 19 December 2026

The [boundary classification](boundary.md) extends the candidate
minimum-fleet formulas to k = d−k. Three constructions suffice. When
two apply, the one using opposite orientations can save up to two
jobs over the clustered construction. For four requirements a minimum
of eight now requires 2 ≤ k < d−k, a first deadline gap of at least
two and T ≥ L+3 for final listed deadline L. Seven versus eight is
unresolved in general.

- The fixed suite now has 19 EV tests including seven named boundary
  checks. The [inverse comparison](experiments/check_inverse.py)
  matched the earlier witness enumerator for all 5,673 supported
  cases at horizons 4 through 11. A separate overlapping check
  matched all 5,543 lists of at least three entries with first
  k ≥ 2 and d = 2k at exact horizons 7 through 13.
- From this directory run `python3 -B -m experiments.four`. The
  [four-entry screen](boundary.md#implication-for-four-entries) at
  L = 8,…,19 and T = L+3 tested 233,640 candidates. It found 144,565
  realizable lists, each with a forward-checked fleet of at most
  seven jobs. The witness enumerator agreed on existence with at
  most seven jobs in all 203 screened cases through L = 10.
  The search stops at the first such fleet. Its size need not be
  minimal. The remaining candidates failed the bounded search.

## Four-entry cover · 19 December 2026

The [computer-assisted candidate proof](four.md) gives M(4) = 7.
With final listed deadline L, the sharp upper bound at horizon L+2
is six. The same example needs seven at every longer horizon. This
strengthens the former upper bound of eight for nonadjacent deadlines.
It uses the existing forward and inverse lemmas and an exact inclusion
check over unbounded integer parameters.

- The default EV suite has 20 tests, including direct checks of the
  [104 seed fleets](verification/four_fleets.json). Concrete seeds
  alone do not check the inclusion.
- `CHECK_FOUR_COVER=1 bash verify-ev.sh` also checks the symbolic
  families before projection, then the empty remainder. The local
  isl 0.27 GMP replay visited 22,512 regions and used 48 of the 104
  families in its subtraction steps. Counts depend on traversal.
  Both symbolic checks rely on the same library.
- The [five-entry screen](experiments/five.py) at exact horizon 14
  considered 2,356 lists with first index at least two and strictly
  less than its lead, passing the pair test and the closed suffix
  test where applied. It found 1,840 feasible lists, each with a
  forward-checked witness of at most eight rows. This exploratory
  check gives no universal upper bound. The larger example below
  refutes the extrapolation from this screen.

## Second four-entry arithmetic replay · 19 December 2026

The [difference-constraint and Z3 replay](four-smt.md) supports the
same candidate M(4) = 7 with no comparison between the first decision
and its lead needed in the reduction. It independently implements
the symbolic arithmetic from the same concrete examples. All 104
family reconstruction audits passed, and the seven-row premise was
satisfiable before excluding the families and unsatisfiable afterwards.

A [40-family subset](verification/four_subset.json) passed both the
Z3 and isl universal checks with the wider target domain. All 40
single omissions exposed a gap in the Z3 encoding. This selection
is irredundant for that encoding. Global minimum certificate size
is unknown. The default 21 tests include direct demand reconstruction
at every seed. See the [replay instructions](four-smt.md#reproduce)
for the separate unbounded checks. The original seeds and reference
outputs are unchanged. Both approaches rely on the same mathematical
reduction. External review, acceptance and priority remain open.

## Five entries and longer lists · 19 December 2026

The [new family](five.md) gives a candidate **q+4 ≤ M(q) ≤ 2q**
for every q ≥ 5. The upper bound is unchanged. The conjectured q+3
upper bound fails already for (3,14),(5,16),(6,19),(8,21),(12,22).
Its minimum is eight at T = 24 and nine at every T ≥ 25. The
maximum over five-entry lists was narrowed to nine or ten at this stage.

The fixed finite calculation leaves one early demand vector up to
symmetry. The default suite now has 24 EV tests. Z3 4.13.3 additionally
checked the general forced-demand lemma with unbounded deadlines and
list parameter. The subsequent direct proof removes this dependency.
All results are local candidates under the pair characterization.

## Direct lower bound and nonmonotonicity · 19 December 2026

The [direct proof](five.md#direct-proof) uses only inequalities from
the pair characterization. It allows variable first decisions
3 ≤ a, a+2 ≤ c < f ≤ s−5 and preserves the q+4 bound.

For every q ≥ 4 a [related family](five.md#a-longer-horizon-can-reduce-the-minimum)
has minimum q+2, then q+1, then q+2 as the horizon increases by
two hours from its shortest value. The last value persists. This
answers our question about possible decreases in the minimum.
The four-entry example admits exactly two five-car fleets at hour
25 and none at hours 24 and 26, counting jobs in deadline order.

## Sharp maximum at five entries · 19 December 2026

**M(5) = 9** by the [exchange argument](exchange.md) and the
[matching lower bound](five.md), subject to review. Eight jobs
always suffice at the shortest exact horizon L+2. Nine suffice at
each larger horizon. Both bounds are attained. For q ≥ 6 the
current general bounds are q+4 ≤ M(q) ≤ 2q.

The exchange query has no integer solution in either Z3 4.13.3 or
cvc5 1.3.2. The same encoding was used for both. Each of three
single-position omissions admits a solution in Z3. The default
suite now has 29 EV tests, including explicit checks of the omissions.
The optional CHECK_FIVE_SMT run includes the unbounded exchange check.
These are local solver results without independent mathematical review.

## Notice paper review draft · 19 December 2026

The [standalone draft](notice-paper.typ) states the least calendar
as the main result and derives constant preview as a corollary.
The proof uses the [pair construction](proof.md), the [calendar
argument](notice.md) and integer comparisons. The numerical games
are checks on that derivation. They do not establish it for arbitrary
fleet sizes. The inverse results and their arithmetic replays are
outside the paper.

The local audit rechecked the sign of the residual demand difference,
the time of the last observation before committing a column, and the
contribution of an extra job when the two tight sets have different
capacities. The newly added example check enumerates labeled schedules
for all three profile pairs on page one. Only the middle pair permits
a common first action, charging the two original cars.

The default EV suite now has 30 tests. The paper reports the counts
from the labeled calendar games, dispatch traces, deadline sweep and
extra-job checks above. The replay totals agree with those counts.
The six pages were compiled and inspected locally. No independent
mathematical review, external acceptance or priority finding is implied.

## EV1 review revision · 19 December 2026

[Four AI reports](review/findings.md) support retaining Theorem 1.
The revised draft credits prior algorithms and clarifies two proof
details. The new boundary test brings the EV suite to 31 tests.
No numerical benchmark changed. The subsequent [EV2 review](review/findings.md) covered these revisions.

## Bounded extensions · 19 December 2026

[Theorem 2 and Corollary 3](extensions.md) are local candidates. The
original binary benchmark is unchanged. For integer charging from zero
through each car's cap, the same sweep on at most two row types per
car gives the least calendar. It applies to exact commands and to upper
bounds with free disposal. Controller-initiated prefix requests can
defer disclosure on some inputs. Their sharp worst-case endpoint at
each decision remains F*. The dispatcher explicitly expands the rows.

The [physical game](verification/test_extensions.py) used all 200
two-car fleets with respective caps 1 and 2, deadlines in 1..4 and
all positive integer energies through deadline times cap. The three
additional fleets in (deadline, energy, cap) coordinates were
((2,1,1),(4,3,2),(3,1,1)), ((2,3,2),(4,5,2)) and ((3,3,2),(5,2,1)).
For bounds the enumeration stopped at the sum of the caps per slot.

| Local replay | Result |
|---|---:|
| Fixed calendars across both services | 4,332 agreements |
| Exact fleet/profile inputs, each run with both policies | 2,182 |
| Supply-limit inputs, each run with both policies | 16,746 |
| Adaptive decisions with shorter prefixes across these inputs | 1,557 |

Every generated trace was in the physical schedule set. Actual read
counts matched the reported endpoints, with adaptive maxima equal to
F* separately at every decision for each fleet and service. The savings
count includes repeated observations across inputs. It estimates no
real-world frequency. The default suite has 35 tests including 19
forward tests. The EV2 review covered these sections separately from the four
earlier reports.
