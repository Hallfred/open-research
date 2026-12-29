# EV research log

[Latest decision](#ev2-recheck-complete) · [Results](results.md) · [Review register](review/findings.md)

Entries are chronological. Earlier priorities record decisions at the time.

## Start and hypotheses · 18 December 2026

The user selected the EV project and supplied a review in the
[discovery notes](../../discovery/README.md). It highlighted three cars,
the danger of masking a pair obstruction and a backward game on residual
histograms. Codex developed the arguments and local implementations here.
The initial tree at 058410f contained user edits to AGENTS.md and
discovery/README.md plus two untracked discovery placeholders. Left
those intact.

- **Baseline reproduced.** The original survey script gave zero mismatches
  in 546 pair, 910 three-car and 1,183 four-car two-deadline instances.
  The repository's existing `bash verify.sh` passed before editing and
  again after implementing the EV calculation. It covers a separate
  problem. No existing references were edited.
- **Single deadline.** Established longest-remaining-demand priority
  supplies a check. See the [literature](literature.md) for why it was
  set aside as a research target.
- **Maximum-pair conjecture.** Advanced to a [candidate proof](proof.md)
  for any number of deadlines with a common start. The generalization
  uses exactly the same exchanges and lower-bound sets.
- **Open.** Independent review, attribution, novelty and robustness to
  relaxing the common-start hypothesis.

## Failed shortcut and replacement

Start with (2,1),(4,2) and commands (1,2,0,0) and (1,0,1,1).
Add (4,1) at slot 1 in both schedules. The resulting commands
(2,2,0,0) and (2,0,1,1) permit the common first action (1,1,0).
For the first, charge the last two in hour 2. For the second, charge
one of the last two in each of hours 3 and 4. This disproves the
argument that simply superposing the same third schedule always
preserves a pair's conflicting decisions. It does not show the
minimum falls when adding a job.

The replacement saturates different sets of slots after the common
decisions. The filler rows can differ after the shared command prefix.
For the same fleet the actual witness is (1,3,0,0) versus (1,0,2,1).
Checking the third job's contribution suggested matching the number
of hidden positions before filling visible slots. Only that count, and
the use of common visible slots, matter to the argument for more jobs.

For sufficiency the original issue was uncertainty about the split of
late demands after d. Instead of optimizing the late residual vector,
eliminate each visible early row against the largest remaining commands.
A two-row exchange preserves every feasible tail. Deadlines still out
of view admit simple priority comparisons because the available time
has been too short for an ambiguous demand difference to arise.

## Evidence and provenance

- [Fixed checks](results.md) passed with `bash verify-ev.sh` in 1.15 s
  and 83,420 KiB peak locally on Python 3.14.4. The backward solver
  uses a set of possible offline histograms distinct from the actual
  controller state. No max-flow dependency is needed. Every retained
  histogram has some continuation by assigning its rows individually,
  since future totals have yet to be specified.
- [Exploration](experiments/challenge.py) first found the masking
  example by varying the added job's slot. It then compared 6,665
  additional three-car fleets with maximum deadline 7 or 8 and 7,566
  four-car fleets with maximum deadline 6. No disagreement in the game
  or the witness test. Repeated locally in 6.04 s and 99,036 KiB peak.
  Together with the fixed game cases this is 19,728 distinct job
  multisets. The experiments share the game solver with verification.
- Witnesses are generated directly from each input by the construction
  in the proof. No fitted parameters, stored schedules or empirical
  thresholds enter the algorithm. The cited two-load supply vectors
  were transcribed from Mo et al. v1, Proposition 11.

## Priorities

1. Seek an independent mathematical audit of compatibility across all
   continuations, especially temporary row assignments and equation (2)
   when an extra deadline cuts through a hidden set. No external contact
   without authorization.
2. Complete the version-specific priority review in the literature file
   before making any novelty claim.
3. If the proof survives, test the limits of the result for non-common
   arrival times. An arriving job may be unavailable for the earlier
   slot in a proposed exchange. The present proof gives no extension
   to that case. Consult the owner before starting a new direction.

## Adversarial desk review · 18 December 2026

The reviewing assistant found no definite counterexample or fatal gap in
the proposed theorem. This was a same-session AI desk review, not an
independent external review. `bash verify-ev.sh` passed all six tests:
5,497 fleet/game cases and 33,678 fleet/profile replays. These are local
checks of finite cases, not proof of the all-fleet claim.

The upper-bound argument survives the main quantifier challenge provided
its invariant is read continuation-by-continuation: each provisional
visible-row plan depends only on the current preview, while a different
offline completion may witness feasibility for each hidden tail. The
row-swap argument is valid because all rows left after removing the
earliest deadline are eligible in every column being exchanged. For
unseen optional rows, an ambiguous residual difference
`1 <= B-A <= r-1` would require `t-1 >= m`; with
`L >= d-1-m`, this gives `t+L >= d`, contradicting that the early
deadline is outside the preview. Outside that band, the stated
two-row exchanges preserve both column sums and row eligibility.

The lower-bound construction's most delicate point is the filler rows.
For a filler job with deadline `D`, write
`u=|U∩[1,D]|`, `q_s=|V_s∩[1,D]|`, and
`v=max(q_0,q_1)`. Its two tight-set capacities have maximum
`min(e,u+v)`. Ordering its eligible `U` slots first, then all eligible
`V_s` slots before the other `v-q_s` hidden slots, makes it attain that
capacity. If it reaches the final increasing block, its eligible `P`
slots occur first there, so its use of `P` is
`min(k,D,max(0,e-u-v))`, exactly its term in equation (2). The
pre-`d` parts of the two filler schedules agree because the hidden
blocks differ only at slots `>=d` and have equal length. Together with
the selected pair's `A+B+1` units on `P` against pair capacity `A+B`,
this yields the required one-unit contradiction.

Before calling the argument independently reviewed, ask a second
mathematician to formalize that filler-order lemma and check all boundary
identities (`k+h<=d`, `V_1⊆[1,H]`, and the cases where either of `A,B`
is zero). The proof text currently gives the right ingredients but
compresses these verifications. Then separately challenge the
continuation invariant and the visibility timing at slot `k`; finite
replay does not substitute for either audit.

The novelty review found a stronger prior instance than a generic
zero-notice obstruction: Mo et al. v1 Proposition 11 gives the same
two-job fleet `(3,2),(6,4)` and two aggregate profiles that agree for
two slots while their unique first allocations differ. The proposed
formula returns 2 for it. This rules out claiming that example,
causality failure, or two-profile idea as new, but does not state the
general minimum-preview theorem. See the expanded version and citation
assessment in [literature.md](literature.md). Priority remains unresolved.

## Follow-up after the adversarial review · 18 December 2026

Started at be14bdd with a clean tree. The user reported a review by
another model. Codex reproduced the six EV tests, the separate
14,231-game challenge and the repository baseline before editing.
The changes below are a local follow-up. No independent mathematician
has reviewed them here.

- **Fixed preview remains a candidate.** No counterexample found. The
  [proof](proof.md) now states the continuation quantifiers, accounts
  for the observation at k, checks the three parameter ranges and
  proves the filler lemma. The capacity of each extra row on its own
  tight set can differ between profiles. Only the maximum of the two
  enters the bound on the common prefix. A second proof of the unseen
  priority rule minimizes loss on every future flow cut simultaneously.
- **Variable notice advanced to a candidate theorem.** The same proof
  pinpoints when each requirement becomes necessary. Keep availability,
  energy, power and admissible profiles unchanged. Fix announcement
  times before choosing the profile. This yields the
  [least calendar and finest blocks](notice.md).
- **Peak notice alone fails for variable calendars.** For (2,1),
  (6,1), (8,4), both (2,2,6,6,6,6,7,8) and (1,2,6,6,6,6,7,8)
  peak at three hours ahead. The second calendar hides hour 2 when
  deciding hour 1. The labeled game accepts the first and rejects
  the second. This rules out using only the maximum available lead
  when its timing varies. The original constant-lead criterion stands.
- **Computation.** Replaced the production pair loop with the
  two-query sweep. The direct loop remains in verification. Checked
  charging/idling symmetry on the sweep fleets without full jobs.
  All witnesses are generated locally from the selected pair and
  fleet. The filler test pins the selected pair even if dominated.
  No stored outputs were changed. See [results](results.md) for
  counts, domains, and the separate labeled solver's quantifiers.
- **Resource audit.** The first sweep implementation used a set to
  deduplicate integer keys and a dictionary for due events. Hash
  collisions would make a worst-case operation count unjustified.
  Grouping sorted keys and consuming events in order avoids that
  assumption. Explicit witness generation still uses sets.
- **Replay.** All eleven tests passed with `bash verify-ev.sh` (3.14 s,
  84,924 KiB peak on the final local run). Both README examples worked. The
  separate `python3 -B -m experiments.challenge` reproduced the masked
  conflict and 6,665 plus 7,566 additional games. `bash verify.sh`
  passed again (109.89 s). It checks a separate problem.
- **Priority.** Checked the 2017 conference text and additional work
  on information timing and capacity. See the [coverage notes](literature.md#follow-up-to-the-desk-review--18-december-2026).
  Neither priority nor external acceptance is established.

### Next steps in order

1. Obtain independent mathematical scrutiny of the two-profile lemma,
   the comparison of all suffix cuts and necessity at the decision
   instant. No external contact without authorization.
2. Trace the scheduling and matrix literature for equivalent results,
   especially information about future machine counts and the full
   Brualdi–Dahl chapter. Check whether any earlier pair obstruction
   implies the calendar theorem directly.
3. Keep later arrivals and adaptive disclosure separate. Later arrivals
   break the overlap used by the exchanges. Adaptive disclosure could
   convey information by its timing. Consult the owner before pursuing
   either model.

## Literature, proof and structure follow-up · 18 December 2026

The original `bash verify-ev.sh` baseline (11 tests) and `bash verify.sh`
were reproduced before the current implementation edits. No reference
outputs were changed. The current targeted `verification.test_notice`
suite passes all seven tests. An initial attempt to run that module from
the repository root failed because its package path is relative to
`problems/ev`; rerunning from that directory passed. This was a working
directory error, not a missing dependency or code failure.

### Literature and priority

- Read the primary-source HTML for Mo et al. v1, including Section 5,
  Proposition 11. It confirms the exact same common-start two-job fleet
  and both six-slot supply profiles used in our obstruction. Their
  conclusion is impossibility of a policy seeing only current supply;
  since the two profiles agree through slot 2, the same example also
  excludes one future command. It does not state the all-fleet threshold
  or a sufficient preview rule. This is substantial prior art, not a
  novelty claim.
- Read the structure-tensor paper through Theorem 10: it is static
  completion with all row and column sums known. The cited staircase
  paper's Theorem 4.1 is likewise a static margin-feasibility result.
  The Brualdi-Dahl chapter's bibliographic identity and pages were
  confirmed, but Springer returned 406 and no chapter-level theorem was
  inferred.
- Read the original formulations for Mukhi et al. Theorem 7, Li et al.'s
  closed-loop feedback model, Wang-Li-Yu's 2022 variable-lookahead
  batch-scheduling model and Feng et al.'s 2026 online convex matching
  model. Their full-profile disaggregation, feedback optimization,
  arriving-job makespan and competitive matching quantifiers differ
  from a fixed calendar of exact aggregate column degrees.
- Searches covered source citations, arXiv/OpenAlex terms, preprints and
  repository/pull-request screens. Searches were incomplete/noisy; they
  establish neither absence of an equivalent nor priority. See
  [literature.md](literature.md) for precise comparisons, links and
  source-access limits.

### Proof audit and new verification

- The local adversarial reconstruction found no fatal gap. It spells out
  the three `delta=b-a` cases, proves the filler ordering for deadlines
  cutting through either hidden set, derives the one-unit prefix
  contradiction, and checks that profiles and labeled schedules agree
  up to the exact conflict slot `k`. The alternative upper bound checks
  every suffix cut and preserves each feasible continuation separately.
  See [proof-audit.md](proof-audit.md). This remains same-session AI
  review, not independent mathematical review.
- Proved the maximal-violating-calendar comparison: if `G(k)<d`, then
  `G` is pointwise dominated by `F_bar(t)=d-1` through `k` and `T`
  afterwards. The two witness profiles agree through `d-1`, so this
  maximal violator loses. This argument is now in
  [notice.md](notice.md).
- Added [common_prefix.py](verification/common_prefix.py), a labeled
  prefix search with independent integral max-flow suffix checks. The
  tests pin the Mo et al. witness, verify a three-job common prefix of
  length one but no common prefix of length two, replay maximal
  violators, and exercise an irregular sufficient calendar with
  overlapping requirements. All seven notice tests pass; the finite
  fleet/calendar replay still checks 33,987 games and 29,871 dispatcher
  profile runs. These are local computational results only.

### Structural exploration

- Proved, conditional on the retained-requirement theorem, the sharp
  maximum count `min(n-1,max(0,T-3))`. The attaining fleet uses
  `(2,1),...,(m+1,1)` and terminal `(T,T-2)`, with repeated terminal
  jobs if needed; it yields consecutive requirements
  `(1,2),...,(m,m+1)`. A list of `q` distinct retained deadlines needs
  at least `q+1` jobs.
- Corrected a bad construction suggestion from the earlier handoff:
  terminal demand 2 makes the one-unit early jobs' requirements share
  decision 1, so only one survives retention. The correct terminal
  demand for the consecutive extremal family is `T-2`. This invalidates
  that proposed construction, not the bound.
- Added isolated exploratory enumeration in
  [experiments/structure.py](experiments/structure.py). All unordered
  fleets with `n=2,3,4` and `T=4,...,8` were checked against all abstract
  strictly increasing lists within the elementary coordinate/length
  bounds. The maximum agrees with the formula in every case, but some
  lists are unattainable. For example, with three jobs and `T=7`,
  `((2,3),(3,5))` is not a retained list: a fleet can generate both raw
  events, but also generates `(1,3)`, which dominates `(2,3)`. This is
  a counterexample to the naive list conjecture and illustrates
  cross-pair redundancy. No general list characterization is claimed.

### Final replay

`bash verify-ev.sh` passed all 13 EV tests. It reported 5,497 game
fleets, 1,251 positive bounds, 33,678 fleet/profile replays, 462
selected-pair filler cases with 66 extra job types each, 33,987
fleet/calendar games, 29,871 dispatcher profile runs and 19,062 sweep
comparisons. `python3 -B -m experiments.structure` reproduced the
enumeration table above. The separate repository command
`bash verify.sh` also passed. `git diff --check` passed; reference
outputs remain unchanged.

### Current status and next work

The pair and calendar theorems remain candidates. Local replay, an
adversarial AI audit and primary-source comparisons are recorded
separately; independent mathematical review, external acceptance,
novelty and priority remain unresolved. Next priorities are (1) obtain
independent scrutiny of the filler lemma and all-continuations invariant,
without contacting anyone absent authorization; (2) continue the
Brualdi-Dahl and online degree-sequence citation trail when full text is
accessible; and (3) investigate exact realizability/minimum-fleet
conditions for a prescribed requirement list. Do not expand the physical
model or use experimental output as fixed reference data.

## Extremal propagation and inverse lists · 18 December 2026

Started from `add773d` with only the untracked exploratory
`experiments/inverse_lists.py` present. Reproduced `bash verify-ev.sh`
(13 tests and its game/calendar/profile checks) and `bash verify.sh`
before the documentation and explorer changes below. No reference output
or production behavior was changed.

### Propagation

- Proved the propagation claim in [structure.md](structure.md), keeping
  the pair-eligibility bounds explicit. The extremal witness for
  `(d-1,d)` has one of two complementary forms; charging/idling
  complementation reduces to early demand 1 and late demand `H-2`.
  Pairing that early job with every later deadline restricts each later
  demand to `{1,E-2,E-1,E}`. A witness for a later retained requirement
  must then use late demand `H-2`; its early demand can only be 1,
  `D-2`, or `D-1`. The last two would create an event at D dominating
  the extremal first requirement, leaving only demand 1 and decision
  index `D-1`.
- The adjacent deadline `D=d+1` follows separately from strict increase
  of both retained coordinates: its decision index must be d.
- A first attempted strengthening claimed that no later requirement was
  possible for `d>=4`. This was an eligibility error: a late demand-one
  job does not form a positive pair. The fleet `(4,1),(6,1),(8,6)` has
  retained list `((3,4),(5,6))`, which is consistent with the stated
  theorem and disproves that stronger claim.
- An independent demand-coordinate enumeration checked 455,039 fleets
  with two to four jobs through horizon 10. It found 1,862 later
  retained requirements after an extremal first entry; every one had
  decision index `D-1`. This is bounded computational evidence, not the
  proof or an independent mathematical review.

### Compression, prescribed pairs and a counterexample

- Proved the `2q+1` compression bound by retaining one witness pair per
  retained requirement and adding an inert full horizon job if needed.
  The proof explicitly preserves every dominator, so deleting rows
  cannot expose a previously dominated raw event as a new retained
  requirement.
- The inverse solver enumerates witness pairs in idle coordinates and
  prunes partial unions only when they generate an event not dominated
  by the target. For a two-entry list this gives an exact finite
  witness-option criterion with at most five rows, recorded in
  [structure.md](structure.md). The criterion is not yet a simple
  closed set of inequalities.
- The exact search found no two-entry list needing more than three jobs
  through `T=16`. This supports, but does not prove, universal
  three-job realizability. Exhaustive comparison also agreed for all
  abstract candidate lists at `T=9` up to four jobs and `T=10` up to
  three jobs: respectively 302 candidates/249 realized lists and 225
  candidates/198 realized lists.
- The proposed `q+1` bound is false for three-entry lists. At `T=10`,
  the fleet `(5,4),(7,6),(8,7),(9,3),(10,2)` has retained list
  `((3,5),(5,7),(7,8))`. A four-row fleet would have to use deadlines
  5, 7, 8 and 10; the idle-coordinate case split in `structure.md`
  shows that its minimum event at deadline 5 can only be 1 or 2, never
  the required 3. Thus this list has minimum fleet size five, strictly
  above `q+1=4`.
- No three-entry counterexample to `q+1` was found at horizons through
  9, and no two-entry counterexample through 16. The exact search
  minimizes over witness-option unions, not arbitrary job multisets;
  its completeness follows from choosing one witness for every
  retained entry and the compression argument. The concrete
  five-job realization was also replayed by the independent
  demand-coordinate `experiments/structure.py` formula.

### Replay and status

`python3 -B -m experiments.inverse_lists` passed its exhaustive
comparisons for `T=4,...,8`, the expanded `T=9`/`T=10` comparisons, and
replayed the five-job witness. `python3 -B -m experiments.structure`
reproduced its enumeration table. A separate pair-formula cross-check
compared the idle-coordinate calculation with the demand-coordinate
implementation for all two-job types through horizon 10.
After the final edits, `bash verify-ev.sh` passed all 13 tests and its
listed game/calendar/profile replays; `bash verify.sh` passed the
repository suite. `git diff --check` passed. The inverse solver remains
exploratory and is not included in fixed verification.

The propagation derivation is a local candidate proof, not independent
mathematical review. The length-two three-job claim and any global
minimum-fleet characterization remain conjectural. No literature or
novelty claim was added; the EV scheduling theorem's independent review,
novelty, priority and external acceptance remain unresolved.

## Inverting the notice rule · 19 December 2026

The user requested continuation after the handoff. Codex started at
4ebba7b on a clean main branch. Replayed all 13 EV tests, the inverse
witness search, the original structure enumeration and the separate
repository verification before editing. The horizon is always the last
actual deadline. The arrival, binary power and exact-energy assumptions
are unchanged.

### Derivations and failed shortcuts

- **Two entries advanced to a candidate theorem.** A retained (k,d)
  with k ≥ 2 constrains every eligible later row, including both
  endpoints of a later witness when the gap permits. Bounding the sum
  of the two thresholds gives a necessary inequality. Two explicit
  three-row fleets and removal of an initial slot-1 decision give
  sufficiency. See [inverse.md](inverse.md).
- **Pairwise compatibility fails.** Exploratory screening found
  (2,4),(3,6),(5,7) among the lists that pass all subpair checks yet
  fail the witness search at T = 9. A demand case split now excludes
  this triple for every horizon. This rules out a characterization by
  the two-entry condition alone.
- **A class of arbitrary lengths.** For k > d−k, one of the two
  thresholds excludes interior partners altogether in that orientation.
  The remaining partners occupy at most two consecutive deadlines.
  This yields a minimum construction and subsumes the earlier extremal
  propagation result. A later demand-one job cannot be used as an
  interior partner. The separate treatment of d+1 avoids applying the
  two-slot gap assumption too early.
- **Horizon effects.** The handoff's five-job example needs six jobs
  from T = 11 onward. Feasibility alone transfers both ways between
  admissible horizons by splitting a shared witness if needed.
  This does not establish monotonicity of the minimum. A separate
  argument proves stabilization by 2L+1 for last retained deadline L.
- **General lists.** The [symbolic experiment](symbolic.md) labels
  early witnesses, branches on violated inequalities and projects
  integer bounds. A binary fallback avoids rounding a real interval
  with two fractional endpoints as though it contained an integer.
  Complexity is polynomial in horizon bit length for fixed q.
  Growth in q limits practical use. The algorithm remains separate
  from replay.

### Local evidence and priority

- `bash verify-ev.sh` passed 16 tests (3.05 s, 84,992 KiB peak).
  The [coverage record](results.md#inverse-results--19-december-2026)
  includes the three-job demand enumeration. All README examples ran.
  `bash verify.sh` passed again (109.68 s, 284,444 KiB peak).
  No reference outputs changed.
- From this directory `python3 -B -m experiments.check_inverse` took
  10.41 s and 16,076 KiB on one run. It reproduced all 4,352 closed
  cases and 480 symbolic comparisons with the prior witness search.
  Its 600 arithmetic systems use seed 7351. All test instances and
  schedules are regenerated from the documented domains.
- For the targets (2,4),(3,6),(5,7) and (3,5),(5,7),(7,8), and
  separately (2,5),(3,7),(5,8) and (2,5),(3,7),(4,8), ran
  `experiments.symbolic.realize` at L+2, L+3, 2L+1 and 10⁴⁰.
  Respectively the searches returned no fleet at any horizon,
  sizes (5,6,6,6), (5,6,6,6) and (4,4,4,4). Forward requirements
  and exact horizon checked for each witness. These are exploratory
  results. The first two targets also have direct proofs.
- Corrected the scheduling translation to variable parallel capacity
  with at most one processor per job per slot. A
  [targeted literature screen](literature.md#inverse-problem-and-algorithms)
  covers aggregate flexibility, inverse modeling and the algorithmic
  ingredients. No independent mathematical review, external acceptance,
  novelty or priority is claimed.

### Next steps

1. Audit the sufficiency constructions, the adjacent-deadline case,
   horizon transformations and symbolic branch completeness alongside
   the original scheduling proof. No external contact without permission.
2. Investigate the remaining boundary k = d−k after slot-1 removal.
   Both orientations of later partners may survive. Look for a
   classification of triples and additional forbidden sublists.
3. Determine the largest possible minimum fleet for q entries and
   whether it can decrease with T. The known q+3 examples give a
   lower bound for q ≥ 3 by extending the constant-lead segment
   before the final drop. Compare with the general 2q+1 bound.

## Adjusting the first demand · 19 December 2026

Started from a clean tree at 84d0f15. Codex reproduced the 16 EV tests
and the arithmetic and inverse comparisons. The separate repository
replay `bash verify.sh` also passed. No reference output changed.

- **Candidate proof.** For fixed later partners, the least index at
  the first deadline varies by at most one per unit change in demand.
  Its minimum is always one when any eligible partner exists. Deleting
  partners can only enlarge the attainable range if at least one
  survives. This removes the need to reserve the first late witness.
  Consecutive first deadlines allow two independent adjustments.
  See [compression.md](compression.md) for the sharp three-entry result
  and the four-entry result under adjacency. These are local
  consequences of the existing pair theorem. No independent review,
  novelty determination or external acceptance is claimed.
- **Failed shortcuts.** A five-row example in the proof resists all
  single deletions but shrinks after changing demands. Also, minimizing
  a suffix independently can destroy extendibility. The proof uses
  actual surviving partners. Neither example rules out more general
  transformations. The earlier [source review](literature.md#inverse-problem-and-algorithms)
  covers the inverse formulation. This pass did not extend the search.
- **Replay.** The revised EV suite passed 18 tests. The experimental
  comparison command `python3 -B -m experiments.check_inverse` passed
  again with the smaller symbolic upper bounds. In a separate local
  sweep, for each fleet from `verification.game.fleets(n,T)` with
  (n,T) = (3,9),(4,8),(5,6), compared the horizon and forward
  requirements before and after `inverse.compress`. All 16,215,
  82,251 and 53,130 fleets respectively agreed. Only named cases and
  the fixed interval checks enter replay.
- **Next.** Resolve seven versus eight for four entries. An eight-job
  example must start at k ≥ 2 (otherwise remove slot 1), with k ≤ d−k
  (otherwise the closed classification applies), nonadjacent first
  deadlines and T at least three past the last listed deadline.
  Study which suffix transformations preserve a feasible first demand.

## Four entries and the equality case · 19 December 2026

Codex started at 21489d5 with a clean tree. Reproduced the 18 EV
tests and prior inverse comparisons. The separate `bash verify.sh`
replay passed. No reference output or physical assumption changed.

- **Four-entry search.** A first exploratory enumeration suggested no
  eight-job minimum at the shortest remaining horizon. The reproducible
  [screen](experiments/four.py) uses bit sets for first demands and
  explicit witnesses for later entries. See [results](results.md) for
  its domains and counts. Extending a horizon can change a minimum.
  The tested horizon cannot stand in for all larger ones.
- **Equality advanced to a candidate proof.** At d = 2k a balanced
  early witness allows two orientations for interior partners. An
  unbalanced one restricts idle counts to k+1 after complementation.
  Two such partners separated by at least two slots force index k+1.
  The [proof](boundary.md) gives minimum constructions in both cases.
  Merely extending the previous clustered rule to equality fails.
  The list (2,4),(4,6),(5,7),(7,8) at horizon 12 needs five jobs
  although the clustered construction uses seven. A separated partner
  can also permit an increase in lead.
- **Checks.** The revised EV suite passed all 19 tests. Closed formulas
  agreed with the previous witness solver through horizon 13 on the
  equality domain. Experiments remain outside fixed verification.
  These are local consequences of the original pair rule. The
  [source assessment](literature.md#inverse-problem-and-algorithms)
  is unchanged. Independent review, acceptance and novelty remain open.
- **Next.** Audit the two orientations and the latest separated
  partner argument. For four entries, study whether two private
  partners can be replaced together when k < d−k. A candidate needing
  eight must resist adjustment of the second demand while preserving
  an admissible first demand. Use exact horizon comparisons if
  extending the search.

## A symbolic cover for four requirements · 19 December 2026

Codex started at e690d7c on a clean tree. Reproduced the 19 EV tests,
arithmetic and inverse comparisons and the separate repository replay.
No model assumptions or existing reference results changed.

- **Candidate advance.** The [four-entry argument](four.md) reduces
  the universal question to six cars at the shortest allowed horizon.
  If six fail, the three suffix witnesses must be disjoint and each
  selected early row must have a unique exact partner. This supplies
  a system of necessary integer constraints. The empty remainder
  check gives M(4) = 7 conditional on the earlier lemmas and replay.
- **Failed approaches.** Restricting both auxiliary deadlines to L+1
  and L+2 missed (2,5),(3,7),(5,8),(7,9) at T = 11. The exploratory
  restricted construction required each of the last three early rows
  to use a partner in those final slots. A more general six-row fleet
  is (5,3),(7,3),(8,3),(9,2),(10,8),(11,9). The restricted search
  does not exclude other ways of sharing early rows. Directly
  materializing the full disjunction also grew rapidly. A bounded
  pilot timed out. Splitting sets and applying violated conditions on
  demand made replay tractable.
- **Certificate provenance.** For each uncovered integer point, took
  the four target entries and ran the suffix witness search at L+2
  with stopping size six. Lifted the resulting concrete fleet to
  a family before continuing. The 104 fleets in
  [four_fleets.json](verification/four_fleets.json) were extracted
  from the initial traversal in discovery order. From problems/ev,
  `python3 -B -m experiments.discover_four` printed identical JSON
  on the local isl 0.27 GMP build, checked with cmp on a temporary
  file. Fixed replay only reads the stored fleets.
- **Verification.** `CHECK_FOUR_COVER=1 bash verify-ev.sh` passed
  all 20 EV tests and the [inclusion replay](verification/four_cover.py).
  Rechecked the full unprojected families in demand-difference
  coordinates. The traversal reported an empty remainder after
  22,512 regions. Supplying an empty certificate to verify raised an
  uncovered-case error as expected. `bash verify.sh` passed again.
  These are same-session local checks. The two symbolic checks share
  a library and the discovery and replay share set operations.
  Independent verification, external acceptance and priority are open.
- **Beyond four.** `python3 -B -m experiments.five` reproduced the
  small horizon-14 screen in [results](results.md). The q+3 conjecture
  survived this check only. No proof for general q is claimed.

### Next priorities

1. Check the disjointness reduction and the integer-set inclusion
   independently, ideally with a different solver or checkable
   arithmetic certificates. Review the prior boundary classification.
2. Seek a short structural argument explaining the successful
   constructions. Explore whether adjacent private partners can
   always be consolidated across longer suffixes.
3. Continue checking priority under alternative scheduling formulations.
   No submission or external contact has been made.

## 2026-12-19 · A second arithmetic check for four

- Derived the [difference-constraint replay](four-smt.md). Removing
  demands by all pairs of bounds worked but produced 74,300 inequalities.
  Using equalities as pivots reduced this to 5,440. Both searches found
  no uncovered point on the original domain.
- The wider domain a < D works without a separate lead classification.
  Greedy deletion left 40 of 104 families. Repeating the experiment
  reproduced the saved indices. Removing any one of these 40 opened
  a gap in this encoding. Dropping the designated private partner
  conditions also left a gap in exploratory testing. Neither finding
  excludes other constructions.
- Z3 4.13.3 (temporary executable) checked all reconstructions, coverage
  and deletion controls. The reduced isl run visited 21,715 regions,
  using all 40 families. The original replay visited 22,512. Both
  optional EV checks, the 21 EV tests and bash verify.sh passed.
  This is local computational corroboration. The model reduction
  and seed data are shared. Independent review and priority remain open.

## 2026-12-19 · The q+3 conjecture fails

- **Discovery.** In scratch Python and Z3 experiments, searched for
  five-entry targets at the shortest horizon with one initial row
  and four witness pairs. Tried to cover them by seven-job examples.
  Fixing the extra deadline at a constant offset from a listed one
  produced a sequence of shifting offsets. That behavior alone says
  nothing about the bound. Allowing a free extra deadline, projecting
  its lower and upper bounds after eliminating demands, and solving
  concrete instances directly gave a candidate at deadlines
  111,163,201,213,214 with indices 17,69,75,90,122.
- Reducing coordinates and varying the final decision led to the
  [25-hour example](five.md). The experimental cover and its negative
  solver queries are unnecessary for the proof. No reference output
  was changed. The five early demands from a suffix enumeration
  suggested the parameterized family. Its three late partners are
  forced into the last two hours of the shortest horizon.
- **Checks.** The finite relaxation survives in sizes 10,88,61,2,1.
  From problems/ev, `python3 -B -m experiments.five_demands` found
  exactly the two complementary vectors using all 1,474,200 tuples
  and a different pair formula. The optional CHECK_FIVE_SMT replay
  checked the general lemma in Z3 4.13.3. A scratch check with the
  same solver used both orientations and only shortened partner
  demands x+2−k and x+k, again excluding all other vectors.
  All 24 EV tests and bash verify.sh passed.
  These local checks share the mathematical model. No external review,
  submission or priority claim.
- **Next.** Seek a human-checkable proof of the forced demands.
  Decide between M(5) = 9 and 10 by trying to compress four disjoint
  suffix pairs to seven suffix rows at the shortest horizon. Check
  whether additional forced partners can accumulate for longer lists.

## 2026-12-19 · Direct proof and an exact-horizon decrease

- **Derivation.** The [pair bounds](five.md#direct-proof) first
  force the last early demand to 1 up to reflection. The alternative
  forces the third row to violate the second row's idle bound.
  The remaining inequalities force the other demands. The proof
  works for 3 ≤ a, a+2 ≤ c < f ≤ s−5. This removes the arithmetic
  oracle from the lower bound and extends the family.
- **Changing the assumptions.** Removing the first requirement leaves
  the last three demands forced while the second demand can rise to
  2. Two partners can then coincide at exactly one horizon. This
  gives a [decrease followed by an increase](five.md#a-longer-horizon-can-reduce-the-minimum)
  for every length from four onward. The earlier feasibility transfer
  does not preserve fleet size.
- **Exploration.** For 7 ≤ T ≤ 16 a scratch search tried all three
  distinct deadlines in 2,…,T−2, early demands 1 or d−1 and one
  interior partner at T+1. For each distinct three-entry output
  the idle-coordinate search found a realization at T with at most
  four jobs. This only rules out decreases to four for those
  constructions in the tested range.
- **Local checks.** Reproduced the baseline. All 27 EV tests and
  the three Z3 checks passed with CHECK_FIVE_SMT=1. A separate
  backwards enumeration found 0, 2, 0 five-car fleets for the
  four-entry example. bash verify.sh passed. No external review,
  priority determination or submission.
- **Next.** Test whether M(5) ≤ 9 using private suffix partners.
  Seek a classification of horizon decreases at length three.
  Review both proofs independently and broaden the literature search
  for realization under a fixed maximum deadline.

## 2026-12-19 · Five-entry upper bound

- **Baseline.** Replayed the prior 27 EV tests, lower-bound queries
  and bash verify.sh. The previous worst-case interval was [9,10].
- **Derivation.** With four disjoint suffix pairs, tried deleting a
  designated partner and changing its early demand to hit another
  job. The two equality cases give 30 trials. Only safety is needed
  for the original first demand since we can restore its index later.
  A scratch demand-difference encoding adapted from the four-entry
  checker excluded blocked configurations at L+2 with private partners.
  Dropping uniqueness, the first hit and the horizon restriction
  also worked in Z3. The [fixed replay](verification/exchange.py)
  uses demand and idle counts and explicit disjunction over dominators.
  Z3 4.13.3 and cvc5 1.3.2 both reported unsat. Both were temporary
  local binaries. The second solver shares the final encoding.
- **Controls.** Each omission of a movable position admits a blocked
  case under the fixed first-demand safety condition. The saved examples
  and generation constraints are described in [exchange.md](exchange.md).
  At four entries this move test alone also permits blocked cases.
  This concerns the local procedure only. A scratch six-entry query
  with all four moves timed out after 50 seconds in Z3. No inference
  about the six-entry bound follows from that timeout.
- **Implementation.** Extended compress for five requirements.
  In a scratch sample of 40,000 random 14-job fleets (Python seed
  20261219, deadlines 4 to 80, demands uniform from 1 to deadline),
  all 1,026 five-entry outputs passed direct pair checks but none had
  eight distinct suffix witnesses. Separately generated 150 distinct
  targets in Z3 with private suffix partners and an initial hit,
  appending a full row two slots past the largest deadline. All reduced
  to at most nine rows and passed direct pair checks. These are
  exploratory samples. The 29 EV tests, CHECK_FIVE_SMT replay and
  bash verify.sh passed. No external review or priority claim.
- **Next.** Seek a direct proof of the exchange and a smaller
  obstruction test for six entries. Review the pair characterization,
  the two solver reductions and scheduling priority before publication.

## 2026-12-19 · Review draft and stopping point

- **Scope.** The user asked for a natural end to this phase.
  Prepared [a standalone manuscript](notice-paper.typ) on the least
  notice calendar, its two proof directions and the algorithm. The
  draft includes no claim of priority or author attribution. Codex
  drafted it from this workspace and ran the local checks. No
  submission or external contact took place.
- **Audit.** Checked that the signed difference is later demand minus
  earlier demand. Its distance from [1,r−1] counts past slots before
  the conflict can arise. Checked tight capacities when an extra
  deadline falls between the two hidden blocks. Adding the same
  charge at slot 1 to both profiles can hide a conflict. This
  defeats that extension recipe only. The new labeled schedule test
  verifies the three opening examples without the dispatch policy.
- **Replay.** The baseline EV run with all optional flags and
  bash verify.sh passed. After adding the example test, both the
  default and full EV runs passed with 30 tests. Rendered and
  inspected six pages using a temporary Typst 0.13.1 compiler.
  The source is tracked and the local PDF is in build/ev.
- **Decision.** Stop expansion here. The proposed notice theorem
  covers arbitrary fleet size within its hypotheses. The inverse
  results through five are a separate body of work. Neither a
  six-entry case nor a solver-free inverse proof is a prerequisite
  for review. The next useful evidence is independent scrutiny of
  the proof and a priority check, especially of related online
  guarantees. See [source limits](literature.md#review-draft-comparison--19-december-2026).

## 2026-12-19 · EV1 review packets

- Froze the forward manuscript and code at fc9e1a0. Prepared four
  [isolated assignments](review/README.md) and an empty findings register.
  The derivation packet exposes the conjecture and no proof.
- Replayed the 30 EV tests and bash verify.sh. Built four ZIP files
  with Typst 0.13.1, checked contents and checksums, and ran all 14
  forward tests in a temporary extraction without repository imports.
- No reviews were commissioned or completed. Await separate reports
  before consolidation. Research scope and claim status are unchanged.

## 2026-12-19 · EV1 consolidation

Received four AI reports over the brief paths. Preserved the originals
locally and pinned the packet builder to the original brief commit.
[Findings](review/findings.md) record exposures, the alternative proof,
source limits, revisions and disposable mutation checks. Baseline EV
and bash verify.sh passed. Revised EV tests passed with unchanged counts.
Compiled the seven-page revision with Typst 0.13.1. Next action is one
targeted recheck, with no submission or new case expansion.

## 2026-12-19 · bounded expansion after EV1

- The user authorized the proposed phase. Codex derived the
  [extensions](extensions.md), checked sources, implemented the
  dispatcher and revised the paper. Baseline 767d810 passed 31 EV
  tests and bash verify.sh. The four locally supplied review files
  and the unrelated turbine directory were left untouched.
- **Supply bounds supported.** The exact witnesses exhaust the
  available supply. For sufficiency a spare slot permits a direct
  move and the count of optional charges must allow disposal. No
  claim for service with guaranteed positive slack.
- **Integer rates supported.** [Nayyar et al.](literature.md#integer-rates-and-supply-limits--19-december-2026)
  already decompose integer demand. Carrying the cyclic label across
  slots gives a prefix-preserving simulation. Divisibility is unnecessary.
  Keeping only floor durations fails on (2,1,1),(4,3,2). Off/full
  charging changes feasibility even for one car.
- **Adaptive improvement in the worst case ruled out** for successive
  controller queries with binding answers. Both the two-profile
  argument and a fixed calendar of maximum read indices suffice.
  Recomputing the residual requirement can save notice on individual
  paths. Checked all three §8 histories, correcting a draft table
  label for the idle first hour example and testing the actual actions.
- **Local replay.** All 35 EV tests passed with the optional isl and
  Z3 checks, including the five-entry exchange. The physical game
  agreed on 4,332 calendars across both services. The original counts
  did not change. bash verify.sh passed. Rendered the nine-page
  working paper locally with Typst 0.13.1. These additions await
  review. There is no novelty decision, submission or external contact.

## 2026-12-19 · EV2 scope freeze

The [combined recheck](review/briefs/extensions.md) uses the forward paper
and code from 1547f97. Built build/ev/ev2/recheck.zip with
[the EV2 builder](review/package_ev2.py). Local archive SHA-256
`b1ad3614dfaf446c09ff28d653c08cf59b81ec2e261e193c14a40193ed354b6e`.
Checked membership, checksum and agreement with the current forward
sources. Both manuscript commands passed in a clean extraction
(15 + 4 tests). The earlier packets and private reports are separate.

Next, obtain one targeted review, especially the two full-text
comparisons and the new transfer arguments. Resolve material issues
or qualify comparisons, then stop for a human review decision.
Continuous rates, selective disclosure and further inverse cases
remain parked. No packet was sent.

## EV2 recheck complete

19 December 2026. The user supplied the review over the old recheck
brief. The [register](review/findings.md) maps the report by subject to
the original findings. It requests no proof, implementation or citation
changes. The reviewer confirmed the Brualdi–Dahl attribution. A further
[access check](literature.md#ev2-source-check) left F004 open. The
existing abstract qualification is appropriate. Keep the forward draft
and code at 1547f97. Pause here for a human review decision.

Codex verified the local archive checksum and compared its source files
with the working tree. Both paper commands passed in a clean extraction.
All 35 EV tests with optional isl and Z3 checks passed, as did
`bash verify.sh`. The historical packet builders reproduced all five
file lists and non-PDF contents in temporary storage.

The five private uploads remain in place with local checksummed copies.
Tracked briefs moved to [review/briefs](review/briefs/). The EV2 builder
now also reads its extension brief from Git. The [project guide](README.md)
separates paper reproduction from the [examples and solver checks](usage.md).
No submission or external contact took place.

## Five-hour review example · 29 December 2026

Prepared an AI-assisted [review note](review/README.md#when-must-the-operator-reveal-hour-3)
and a standalone forward search for the three jobs (3,2), (5,2), (5,1).
The controller can delay its first request for advance notice until hour 2.
The forward search and the existing backward check agree on all 42
calendars, with 32 sufficient. This is one fleet within the earlier
test range. The 35 default EV tests passed locally.

The draft, historical packets and review findings are unchanged.
No external contact or submission took place. Human review and the
full-text comparison in F004 remain open.
