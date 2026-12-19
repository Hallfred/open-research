# EV notice paper · sources and priority

## EV2 source check

19 December 2026. The [targeted review](review/findings.md) confirmed
the attribution of the visible-row step to [Brualdi and Dahl, §6.3,
p. 117](https://doi.org/10.1007/978-0-8176-4543-4_6). With jobs as
columns ordered by decreasing deadline, filling from the right selects
the earliest deadline. The eligible row sums are the remaining slot
loads. The exchange proof in §3.1 allows our tie convention. The page
check comes from the reviewer. Earlier access notes below describe
the individual searches. The reviewer also confirmed the common-deadline
priority precedent [10], the rate decomposition [11] and the
version-specific example in [3].

**F004 remains open.** I checked the [institutional abstract](https://research.cuhk.edu.hk/en/publications/online-hierarchical-aggregate-power-flexibility-characterization-/),
[coauthor publication list](https://sites.google.com/view/shengyiwang/publications)
and [publisher link](https://doi.org/10.1109/TTE.2025.3593904) for Wang
et al. Searches by title, DOI, author names and IEEE document 11104140
did not yield an accessible full paper or supplement. The publisher
required browser verification. The abstract describes a time-decoupled
region with feedback. Keep the abstract qualification in §1.

For a future comparison, distinguish a fixed product of per-slot sets
from a region recomputed after each decision. In our exact-energy
model every feasible profile has the same total. If a fixed product
contains two different profiles, replacing one differing coordinate
of the first by that of the second gives a member with a different
total. Thus a fixed product cannot be the entire feasible set for
a fleet with two distinct profiles. This observation says nothing
about a feedback scheme that changes its bounds. Check the full
article for the domain and for a single irrevocable policy serving
all continuations before drawing a priority conclusion.

The following entries retain the original search chronology and access
limits. The [comparison for integer rates](#integer-rates-and-supply-limits--19-december-2026)
concerns the final two sections of the paper.

## Closest direct precedent

Y. Mo, W. Chen, L. Qiu and P. Varaiya, [*Market Implementation of
Multiple-Arrival Multiple-Deadline Differentiated Energy Services*,
arXiv:1906.02904v1, §5, Proposition 11](https://arxiv.org/pdf/1906.02904v1#page=9).
Checked the causal policy definition on pp. 8–9, their treatment of
Longest Duration First, the counterexample and the discussion on p. 10.
**Use version 1.** The [version history](https://arxiv.org/abs/1906.02904)
records a subsequent revision. The eight-page PDF retrieved at the
unversioned URL did not yield the causal result in a text search.

Their two loads are (6,4) and (3,2) in our coordinates. Their supply
vectors are (1,2,0,1,1,1) and (1,2,2,1,0,0). Both sum to six, the entire
demand, so there is no slack to discard. Their uniquely forced decisions
at slot 1 differ. The paper uses this to exclude a universal causal
feasibility policy. The identical first **two** entries also exclude
one future command by inspection. These are exactly our two constructed
profiles in reverse order for this instance. Our formula gives L* = 2.
The [named test](verification/test_preview.py) checks both allocations.

The [earlier conference paper](https://eeqiu.people.ust.hk/wp-content/uploads/2021/09/Differentiated-Energy-Services-Multiple.pdf)
already discusses the difficulty of causal allocation. The survey's
four-slot example is another instance of the same obstruction. Neither
the general possibility of failure at zero notice nor this proof idea
should be claimed as new.

## Matrix construction and related scheduling work

- W. Chen, L. Qiu and P. Varaiya, [*Duration-deadline Jointly
  Differentiated Energy Services*](https://eeqiu.people.ust.hk/wp-content/uploads/2021/09/Duration-Deadline-Jointly-Differentiated-Energy-Services.pdf)
  (2015). The service model and adequacy question provide the
  common-start setting. Adequacy with surplus supply allows a different
  command set. Our theorem fixes every column sum exactly.
- W. Chen, Y. Mo, L. Qiu and P. Varaiya,
  [*Constrained (0,1)-Matrix Completion with a Staircase of Fixed Zeros*](https://eeqiu.people.ust.hk/wp-content/uploads/2021/09/Constrained-01-Matrix-Completion-with-a-Staircase-of-Fixed-Zeros.pdf),
  problem definition, Theorem 4.1 and discussion at the end of §4.
  Sorting jobs by deadline gives the same nested sets of allowed
  positions. They study solvability and describe filling columns
  backwards by remaining demands, crediting R. A. Brualdi and G. Dahl,
  [*Constructing (0,1)-Matrices with Given Line Sums and Certain Fixed
  Zeros*](https://link.springer.com/book/10.1007/978-0-8176-4543-4)
  (2007). The chapter was identified through their reference [5] and
  the contents page. Its full text has not been audited. Our visible-row
  exchange is the corresponding familiar greedy construction with row
  and column roles exchanged.
- [Mukhi, Loho and Abate, §V](https://arxiv.org/pdf/2503.23458)
  study aggregate flexibility and disaggregation of a complete profile.
  [Li et al.](https://arxiv.org/abs/2012.11261) consider feedback for
  real-time aggregation. See the [original review](../../discovery/candidates/preview.md)
  for adjacent work. The information available, the class of admissible
  profiles and the requirement to realize all of them matter to comparisons.

## What might be distinct

The claim to investigate is the exact instance-dependent minimum number
of future commands, the sufficiency of the two greedy operations at
that threshold, and a construction preserving a pair obstruction after
adding arbitrarily many jobs with nested availability. The direct
example in Proposition 11 is substantial overlap. We have not located
a matching characterization in the material inspected.

Web and preprint searches combined duration-deadline and MAMD energy
services with causal allocation, adequate supply, longest duration first,
lookahead, preview, optimal scheduling and power delivery. Other terms
included variable processor profiles, binary matrix realization, staircase
zeros, prescribed margins, Havel–Hakimi and causal EV disaggregation.
The prior [screen](../../discovery/literature/scope.md) was supplemented
by GitHub repository and open pull-request queries for MAMD deadlines,
duration-differentiated energy, causal allocation with deadlines, and
EV charging with preview or lookahead. Up to five results per query were
sampled. No directly relevant pending claim was apparent.

These searches are not a complete forward citation review. In particular,
check later work citing the first arXiv version, scheduling under machine
availability, and online realization of bipartite degree sequences with
forbidden entries. Different terminology, theses, private work and unindexed
submissions can hide relevant results. Priority is unresolved.

## Deeper priority check · 18 December 2026

### Exact zero-preview precedent and version trail

[Mo et al., arXiv:1906.02904v1, Proposition 11](https://arxiv.org/abs/1906.02904v1)
is an exact, important predecessor for the lower-bound phenomenon. Its
two common-start jobs are `(deadline,demand) = (6,4),(3,2)`. The two
adequate aggregate profiles are

    (1,2,0,1,1,1) and (1,2,2,1,0,0).

Their first two commands agree, but their unique first allocations differ.
In our notation `(d,a,H,b) = (3,2,6,4)`, and the proposed formula gives
`Lpair = 2`. Thus the cited example already rules out both zero preview
and one-future-slot preview for that fleet; the latter is an immediate
deduction from its identical two-command prefixes. Do not claim the
causality obstruction, that example, or its two-profile proof idea as new.
The paper does not give the instance-dependent minimum preview or the
maximum-pair characterization.

The arXiv record has v1 (7 June 2019) and v2 (12 March 2020); the published
article is [Automatica 116 (2020), 108933](https://doi.org/10.1016/j.automatica.2020.108933).
The v1 causal-allocation section is absent from the v2 text inspected here.
That revision does not remove the public v1 priority. The related
[2017 IFAC paper](https://doi.org/10.1016/j.ifacol.2017.08.035) and the
[2016 staircase-zero matrix-completion paper](https://doi.org/10.1016/j.laa.2016.08.020)
are direct background for aggregate feasibility and static matrix
realization. Their standard exchange/majorization methods make the
upper-bound greedy step less novel on its own. The IFAC full text was not
audited for the specific Proposition 11 result.

### What the wider comparison does and does not settle

- [Mukhi, Loho and Abate](https://arxiv.org/abs/2503.23458), especially
  their aggregate-flexibility characterization and vertex-based
  disaggregation, concern the feasible set and decomposition of a
  complete aggregate trajectory. The inspected theorem does not impose
  one prefix-consistent decision across all future trajectories.
- [Li et al.](https://arxiv.org/abs/2012.11261) study real-time aggregate
  flexibility feedback for online control, not exact per-car realization
  of every prescribed integer column sum by a guaranteed policy.
- In the scheduling translation, job sizes and deadlines are known
  at time zero. Available parallel capacity is revealed with fixed
  lookahead. Every feasible capacity sequence must be used exactly
  and every job completed. General online hard-deadline scheduling,
  [machine-breakdown scheduling](https://doi.org/10.1016/S0166-218X(00)00266-3),
  semi-online matching (for example
  [Kumar et al.](https://arxiv.org/abs/1812.00134)) and online
  energy-storage control are adjacent. The inspected scheduling/matching
  work uses different information or throughput/competitive objectives;
  aggregate-control work handles profile-level feedback. No direct
  implication to this exact feasibility game was established.
- A forward-citation check of the MAMD paper returned single-digit
  records in OpenAlex and Semantic Scholar. The visible relevant
  descendants concern matrix completion, aggregate flexibility or
  online peak minimization; none located here states a sharp preview
  threshold. OpenAlex title/full-text queries for “online matrix
  realization”, “minimum lookahead” and related scheduling terms were
  noisy or empty. The 2025 paper
  [*Real-time peak-demand minimization with energy storage using competitive ratio*](https://doi.org/10.1016/j.automatica.2025.112687)
  cites the MAMD work, but its indexed record did not expose an abstract
  in this check; its full text still needs comparison.

### Provisional novelty judgement

The defensible possible contribution is narrow: an exact deterministic
lookahead threshold for full-profile feasibility, for any finite
common-start fleet with nested deadline availability, together with a
pairwise maximum formula and a lower-bound construction that survives
arbitrary additional jobs. The older MAMD example already contains a
two-job instance on which the proposed threshold is 2, while classical
matrix theory supplies the static feasibility and exchange machinery.
No exact general threshold was found in the material reviewed. This is
preliminary evidence, not proof of novelty; overlap risk remains
**moderate**, particularly under online scheduling with known jobs and
changing/unknown machine availability.

Coverage on this pass: version-specific reading of the MAMD v1 causal
section and v2 change, the static matrix-completion paper, the generalized
polymatroid aggregate paper, an indexed forward-citation check, and
targeted arXiv/OpenAlex searches. Still missing: a full review of the
2017 IFAC article, backward/forward citation chasing through the
scheduling literature, theses and non-English sources, and the full 2025
online-storage comparison. No external acceptance, independent review,
priority or novelty is established.

## Follow-up to the desk review · 18 December 2026

Checked the six-page author copy of [Mo, Chen and Qiu, IFAC 2017](https://eeqiu.people.ust.hk/wp-content/uploads/2021/09/Differentiated-Energy-Services-Multiple.pdf#page=5).
Proposition 3 uses a flow test for adequacy. Theorems 4–5 and
Proposition 6 address feasibility and the shortfall or supplementary
purchase problem. Section 4 reports numerical evidence against general
causal allocation. I found no analogue of the explicit proof in
[Proposition 11 of the later preprint](https://arxiv.org/pdf/1906.02904v1#page=9)
or a general preview criterion in that conference text. The flow
formulation in our second proof of step 2 uses standard feasibility
machinery. Its role here is to compare the damage to each possible
suffix cut from competing decisions at the current slot.

The [Mo, Chen and Qiu extended abstract on uncertain matrix completion](https://eeqiu.people.ust.hk/wp-content/uploads/2021/09/Staircase-Pattern-Constrained-Zero-One-Matrix-Completion-with.pdf)
asks for existence given interval constraints on line sums. In our
problem every realization must be served and indistinguishable
realizations must share actions. The [publisher abstract and introduction
of Mo, Lin, Chen and Qin](https://www.sciencedirect.com/science/article/abs/pii/S0005109825005849)
describe a competitive ratio for reducing peak demand by consuming
stored energy under unknown future demands. That objective differs
from exact command fulfillment. A full-text check remains outstanding.

### Algorithms and variable notice

- [Wang, Li and Yu, “Online scheduling on single batch machine with
  variable lookahead interval”](https://www.ort.shu.edu.cn/EN/10.15960/j.cnki.issn.1007-6093.2022.01.010),
  Operations Research Transactions 26(1), 134–140 (2022), study jobs
  arriving over time on an unbounded parallel-batch machine, with
  lookahead length `Delta(t)=beta p_max(t)`, and minimize makespan.
  Their information window changes with the processing times already
  observed. Our [calendar](notice.md) is fixed before a profile is
  chosen, announces a prefix of an already-defined aggregate command
  sequence, and asks for universal exact feasibility of known jobs.
  The abstract establishes this model distinction; it is not evidence
  that no other scheduling result overlaps.
- [Murhekar et al., SPAA 2025](https://doi.org/10.1145/3694906.3743338)
  use time-varying capacity as a parallelism limit with nonpreemptive
  profit maximization. We require preemptible jobs, an exact column
  sum and a policy common to every possible continuation. These two
  comparisons use the abstracts.
- [Fenwick (1994)](https://doi.org/10.1002/spe.4380240306) introduced
  the binary indexed tree for cumulative frequencies. We use the
  standard insert-only maximum variant. The reduction to two ordered
  queries comes from the demand and idle-slot identity in this problem.

Additional web and preprint searches included variable lookahead,
causal EV disaggregation, processor availability with known jobs,
changing parallel capacity, online bipartite realization and staircase
matrix completion with uncertainty. The earlier repository and open
pull-request screen concerned the fixed problem. No exhaustive search
for public implementations of variable notice was made. The narrow
question for a priority check is whether earlier work gives necessary
and sufficient prefix announcements for **each** common-start fleet.
The calendar theorem is a consequence of the same pair construction,
so any prior result locating the exact conflicting decision would also
be particularly relevant. Priority remains unresolved.

## Focused equivalence review · 18 December 2026

The comparison below prioritizes exact information and quantifiers over
shared terminology. Sources were checked in their original arXiv HTML or
publisher abstract where noted. A failed search is not evidence of
novelty.

### Strongest direct overlap: Mo et al., Proposition 11

The full [version 1 source, Section 5, Proposition 11](https://arxiv.org/html/1906.02904v1)
defines a policy that sees the current supply but not future supplies and
asks whether it can allocate every adequate profile. Its two jobs have
deadlines and demands `(6,4)` and `(3,2)`, with common start at slot 1.
The two adequate supply profiles are exactly

    (1,2,0,1,1,1) and (1,2,2,1,0,0).

Both have total supply six, equal to total demand. Although their model
only requires allocated supply to be at most the available amount, every
column is therefore filled in any feasible allocation for these
profiles. The full allocations are unique and have different first
columns. The profiles agree through slot 2. Thus Proposition 11 is the
same two-job obstruction as the candidate's pair `(k,d)=(1,3)`: it
establishes impossibility with zero preview, and its displayed profiles
also rule out one future slot by direct inspection. The candidate formula
returns a minimum fixed preview of 2 for this instance.

This is not merely a generic causality precedent; it is exact instance
overlap and the same two-profile proof idea. Its ambient
multiple-arrival, multiple-deadline service model is broader, but the
witness itself has a common start. Its conclusion is only that a fully
causal policy need not exist. It does not quantify the minimum positive
lookahead for each fleet, prove sufficiency at that threshold, or
characterize which future commands must be announced. Its earlier
duration-deadline conference treatment establishes adequacy by flow and
discusses causal allocation, but the inspected
[IFAC 2017 text](https://doi.org/10.1016/j.ifacol.2017.08.035) did not
state this exact Proposition 11 witness.

The proposition is in the public v1 of
[*Market Implementation of Multiple-Arrival Multiple-Deadline
Differentiated Energy Services*](https://arxiv.org/abs/1906.02904v1).
The later v2/published revision does not contain the inspected causal
section. That revision history does not remove v1 as prior public work.
Do not claim the no-preview obstruction, this example, or its
two-profile method as new.

### Static constrained matrices: Brualdi–Dahl and descendants

The relevant chapter is R. A. Brualdi and G. Dahl, “Constructing
(0,1)-Matrices with Given Line Sums and Certain Fixed Zeros,” pp. 113–123,
[DOI 10.1007/978-0-8176-4543-4_6](https://doi.org/10.1007/978-0-8176-4543-4_6).
It is the closest foundational source for binary matrix completion with
fixed forbidden entries. The bibliographic record and citation trail
identify the subject, but the Springer chapter page returned HTTP 406 and
the linked chapter PDF was not text-extracted in this review. No
chapter-level theorem number or detailed implication is claimed.

W. Chen, Y. Mo, L. Qiu and P. Varaiya,
[*Constrained (0,1)-Matrix Completion with a Staircase of Fixed
Zeros*](https://doi.org/10.1016/j.laa.2016.08.020), Theorem 4.1, gives a
static feasibility characterization for prescribed row and column sums
under a staircase zero pattern. Deadline eligibility is a nested
special case of such a pattern. All margins are specified for the
completion problem; there is no sequence of decisions required to be
consistent as the column sums are progressively revealed.

Y. Mo, W. Chen, S. Z. Khong and L. Qiu,
[*A Structure-Tensor Approach to Integer Matrix Completion with
Applications to Differentiated Energy Services*](https://arxiv.org/abs/1905.07532),
Theorem 10, gives a necessary-and-sufficient static completion test for a
binary matrix with fully specified row/column sums and a prescribed
zero-pattern whose columns are piecewise constant (including nested
deadline eligibility). The differentiated-energy application also
treats adequacy of a complete supply vector. This supplies a static
feasibility test for each individual continuation, not a single online
allocation common to indistinguishable continuations. The paper's inputs
already include all column margins, so it does not imply the preview
threshold.

The distinction is the quantifier order, not whether one can solve a
matrix completion after seeing a complete profile:

    for every feasible full profile, choose a schedule

is a static existence statement. The candidate requires

    choose one action from each observed prefix so that
    every feasible continuation remains schedulable.

The latter is an online policy/game condition. Static theorems are
essential background and may help verify each tail, but do not by
themselves establish this policy condition.

The citation trail in the structure-tensor paper identifies the classical
static line-sum sequence: Gale–Ryser for unrestricted binary matrices,
Anstee's case with at most one fixed zero per column, triangular and
fixed-corner zero patterns, and the authors' staircase-zero result.
These are useful foundations for the offline completion problem. The
Brualdi–Dahl chapter is part of this static fixed-zero lineage; because
its text was inaccessible here, this pass does not attribute a more
specific theorem or online implication to it.

### Aggregate flexibility and disaggregation

K. Mukhi, G. Loho and A. Abate,
[*Exact Characterization of Aggregate Flexibility via Generalized
Polymatroids*](https://arxiv.org/abs/2503.23458), characterize exact
aggregate profile sets for a broad class of continuous device models.
For charging-only EVs they recover an exact aggregate flexibility set;
their Theorem 7 gives a vertex-based disaggregation for any complete
aggregate profile in that set. The statement concerns decomposition of
the supplied full profile into device profiles. It does not require the
same irreversible device action for all full profiles sharing a revealed
prefix, nor does it seek a minimum notice calendar. Its wider model
(including continuous power and heterogeneous arrivals/departures) is
not the binary exact-energy common-start model here.

T. Li et al.,
[*Learning-Based Predictive Control via Real-Time Aggregate
Flexibility*](https://arxiv.org/abs/2012.11261), formulate a closed-loop
online system: an operator sends actions to an aggregator, which sends
real-time maximum-entropy flexibility feedback based on its state.
Their objective is online control/optimization with feedback that
summarizes feasible actions, including EV applications. This is a
genuinely online information model, but it does not state the
deterministic all-continuations exact-labeled-realization guarantee or
the instancewise minimum prefix notice studied here. It should be
compared as feedback-control work, not dismissed as merely offline
aggregation.

### Scheduling and online matching neighbors

In scheduling terms, a job needs e units of processing by its deadline
and may use at most one processor per slot. Jobs can be preempted at
slot boundaries. All jobs are known at time zero. The available
number of parallel processors is revealed through a fixed preview. Every
offline-feasible capacity sequence must be used exactly and every job
must finish. This differs from online-job-arrival scheduling, machine
breakdown objectives that maximize throughput, and competitive-ratio
formulations where some jobs may be rejected.

As a concrete nearby preprint, Y. Feng et al.,
[*Online Matching in Convex Bipartite Graphs*](https://arxiv.org/abs/2609.05057)
(2026), know offline resources and receive interval-neighborhood
requests online. They irrevocably match or reject each request and
optimize competitive cardinality. Our matrix has known job rows and
time-slot columns with evolving exact column degrees; every column
degree must be realized and all row degrees met. The graph structure is
related, but the request arrival and objective quantifiers differ.

The 2022 variable-lookahead batch scheduling paper described above is
another relevant model to screen because preview length is time-varying.
Its online jobs arrive during scheduling and its lookahead length is
derived from observed processing times; it does not specify an
ex-ante calendar of aggregate command announcements.

### Search scope, access limits and priority assessment

This pass checked the original MAMD v1 causal section and its v2
version trail; the 2016 staircase-zero source and its Theorem 4.1
citation; the structure-tensor paper and Theorem 10; the Brualdi–Dahl
bibliographic record; and primary-source formulations for aggregate
flexibility, real-time feedback, variable-lookahead scheduling and
interval online matching. Search terms included online bipartite degree
sequence realization, progressive matrix margins, known-job scheduling
with unknown machine availability, variable processor availability,
universal disaggregation and causal allocation. OpenAlex/arXiv
searches and citation-index results were incomplete and noisy; searches
for an exact online-degree-sequence formulation did not surface a
direct match. This does not establish that none exists.

Access limitations: the Brualdi–Dahl chapter was not readable in this
pass; the 2016 author PDF was not machine-extracted for a line-by-line
theorem comparison; the 2025 storage paper was available only through
its indexed abstract/introduction; and no exhaustive thesis, non-English,
repository-history or forward-citation survey was completed. These
limitations restrict the conclusions; they are not evidence of novelty.

**Assessment:** the exact minimum-preview and calendar characterization
remain potential contributions under the stated common-start model, but
novelty and priority are unresolved. The closest direct precedent already
contains the same sharp two-job obstruction and excludes both zero and
one-slot preview for that instance. Classical matrix completion provides
the static feasibility foundation, while newer aggregate methods address
full-profile disaggregation and real-time feedback uses a different
control objective. No source reviewed states the candidate's full
necessary-and-sufficient instancewise notice rule; the present search
does not justify a novelty claim.

## Inverse problem and algorithms

Follow-up · 19 December 2026. The new question prescribes the least
information needed for every feasible command stream and asks for a
smallest fleet attaining exactly that requirement. Several adjacent
uses of inverse modeling have different inputs.

- [An Exact Characterisation of Flexibility in Populations of Electric
  Vehicles](https://arxiv.org/abs/2306.16824) describes aggregate
  flexibility and dispatch from an aggregate signal. Our inverse input
  contains no aggregate power or feasible trajectory set.
- [Forecasting the price-response of a pool of buildings via homothetic
  inverse optimization](https://www.sciencedirect.com/science/article/pii/S0306261921002944)
  estimates aggregate response for forecasting. Here the rows are
  constructed to realize a specified announcement rule.

This was a targeted web and preprint screen at abstract level. Queries
combined minimum fleet, inverse optimization, aggregate flexibility,
EV parameter identification, causal allocation, lookahead and
duration-deadline services. No equivalent inverse theorem was located
in this pass. The terminology is broad. Searching scheduling and
combinatorial realization problems by the equivalent inequalities
remains worthwhile. The coverage limits of the earlier review apply.

The [symbolic experiment](symbolic.md) uses established techniques.
[Pugh, The Omega Test](https://www.cmi.ac.in/~madhavan/courses/theorem-proving-2014/reading/Pugh-OmegaTest-SuperComputing91.pdf)
describes integer projection and rounding. We use only the direct
elimination case with unit coefficients on one side.
[Wolper and Boigelot, An Automata-Theoretic Approach to Presburger
Arithmetic Constraints](https://orbi.uliege.be/bitstream/2268/74877/1/WB95.pdf)
provide background on finite automata for binary representations of
integer vectors. We give the transition and state bound for our
bounded nonnegative systems explicitly. Any potential contribution
lies in the inverse scheduling problem, its structural restrictions
and their use in the formulation. Priority is unresolved.

## Integer-set replay

The [four-entry proof](four.md) uses the Integer Set Library.
See [Verdoolaege, isl: An Integer Set Library for the Polyhedral Model](https://doi.org/10.1007/978-3-642-15582-6_49)
for the method and the [isl manual](https://libisl.sourceforge.io/user.html)
for integer sets, projection, set difference and point sampling.
The replay uses the installed GMP build. Sampling chooses an order
of exact set operations. It supplies no probabilistic inference.
The inverse scheduling priority assessment above remains preliminary.

## Second arithmetic replay

The [alternative check](four-smt.md) uses the Z3 command-line solver.
See [de Moura and Bjørner, Z3: An Efficient SMT Solver](https://www.microsoft.com/en-us/research/publication/z3-an-efficient-smt-solver/)
and the [SMT-LIB logic catalog](https://smt-lib.org/logics-all.shtml)
for the QF_LIA language. Difference constraints are the unit-coefficient
case of the integer elimination discussed above. This work changes
the computational evidence for the scheduling claim. It does not
establish a new solver method or resolve priority.

## Scope of the five-entry comparison

The [five-entry family](five.md) strengthens the lower bound from
our own [final-drop examples](inverse.md#arbitrary-lengths-when-the-first-decision-exceeds-its-lead).
The refuted conjecture was internal. The inverse-problem screen above
concerns the same prescribed information requirements. No additional
priority search specific to the new family was conducted in this step.

The direct proof and the decrease in minimum fleet size compare
with the internal [horizon transfer result](inverse.md#changing-the-exact-horizon-for-a-general-list).
The earlier inverse search did not specifically address nonmonotonicity
under a prescribed maximum deadline. Priority for this effect is unassessed.

## Checking the five-entry exchange

The exchange uses the same inverse formulation and pair characterization
as the earlier compression bounds. Its comparison is with the 2q bound
in this project. The inverse literature screen above does not establish
priority for this result. In addition to Z3, we used the solver described
by [Barbosa et al., cvc5: A Versatile and Industrial-Strength SMT Solver](https://doi.org/10.1007/978-3-030-99524-9_24)
to check the same quantifier-free integer formula.

## Review draft comparison · 19 December 2026

The [draft](notice-paper.typ) treats the two-load obstruction in
Mo et al. as prior work. The [arXiv record](https://arxiv.org/abs/1906.02904)
confirms the version sequence. Direct retrieval of the v1 PDF failed
in this pass. The proposition number and profiles rely on the earlier
version-specific inspection recorded above. Recheck v1 rather than
the unversioned PDF before external circulation.

The [publisher record for Chen et al.](https://doi.org/10.1016/j.laa.2016.08.020)
describes prescribed margins with a restricted set of admissible cells.
The distinction in the draft is whether one allocation must work at
a decision shared by several different continuations.

A further comparison is X. Wang, S. Wang, L. Du and Y. Chen,
[Online Hierarchical Aggregate Power Flexibility Characterization of EV Charging Stations With Disaggregation Feasibility Guarantee](https://research.cuhk.edu.hk/en/publications/online-hierarchical-aggregate-power-flexibility-characterization-/),
IEEE Transactions on Transportation Electrification 11 (2025), 13274–13286.
Their institutional abstract describes a station-level region with
separate time bounds, a guarantee for trajectories inside it and
feedback after dispatch. Our input set includes every offline-feasible
trajectory of the given fleet. Our output specifies the information
needed to preserve all those options. The abstract alone cannot
exclude stronger results in the full paper.

Additional public web, arXiv and GitHub indexing queries used terms
including causal allocation, exact online disaggregation, EV flexibility,
lookahead and processor availability. They returned few direct matches
and substantial noise. No matching general calendar criterion was
identified in this pass. Repositories and unpublished submissions
were not systematically covered. Priority remains open.

## EV1 revisions

The priority report identified the visible-row rule as generalized
Ryser on the transpose, with job columns ordered by decreasing deadline.
The nested sets and largest residual margins agree with that translation.
The [Brualdi–Dahl chapter](https://doi.org/10.1007/978-0-8176-4543-4_6)
was reported read by the reviewer. Direct retrieval failed here.
[Nayyar et al., Theorem 2 and Appendix C](https://arxiv.org/pdf/1404.1112)
give the shared-deadline priority and exchange precedent.

[Sanlaville and Schmidt, §5.3](https://doi.org/10.1007/s002360050143)
describe Schmidt's maximum-lateness approach as needing information about
events before the next due date. This provides a precedent for limited
advance information. [Angeli et al., §III.B](https://arxiv.org/pdf/2203.08659)
give an explicit two-device causal impossibility under partial availability.
Neither comparison supplies the fleet-specific necessary and sufficient
prefix inequalities in the passages checked. The strongest unresolved
comparison remains the full Wang et al. article and supplements.

## Integer rates and supply limits · 19 December 2026

A. Nayyar, M. Negrete-Pincetic, K. Poolla and P. Varaiya,
[Rate-constrained Energy Services: Allocation Policies and Market Decisions](https://arxiv.org/abs/1409.7034)
(2014). The [indexed text, p. 4](https://citeseerx.ist.psu.edu/document?doi=5b64a808a629c10f6d868bf0f8114c2edfea25b4&repid=rep1&type=pdf#page=4)
gives exactly the quotient and remainder unit rows in Definition 2
and allocation equivalence in Lemma 1, with proof in Appendix B.
Their common service period and causal allocation result in Theorem 2
are important precedents. Direct arXiv PDF retrieval was unreliable.
Credit the decomposition to this work. The [policy argument](extensions.md)
shows explicitly why the deadline-specific lower bound transfers
through aggregation even for decisions and requests made online.

Mo et al. v1 §5 already treat adequacy with unused supply. Their
two tight profiles give a direct example of the lower-bound mechanism.
Section 7 also needs a sufficiency argument for supplies whose total
exceeds demand. The visible-row exchange now allows moving a charge
to spare capacity, and the optional count must be capped.

Targeted searches included rate-constrained service, multiple-arrival
multiple-deadline adequacy, heterogeneous rates, causal allocation,
adaptive lookahead and queries in online scheduling. No matching
calendar theorem emerged from this limited pass. The adaptive
worst-case bound also follows formally by taking maxima over read
indices. Treat it as a corollary. These checks establish no priority
for that observation, the cyclic labeling or the combined result.
See the [EV2 source check](#ev2-source-check) for the subsequent review.
