# EV preview · source and priority review · 18 December 2026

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
- In the scheduling translation, all unit-work jobs and deadlines are
  known at time zero; only the per-slot machine capacity is revealed, with
  fixed lookahead. Every feasible capacity sequence must be used exactly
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

- [Online batching with variable lookahead](https://www.ort.shu.edu.cn/EN/10.15960/j.cnki.issn.1007-6093.2022.01.010)
  already considers a changing length of preview. There the length
  scales with observed processing times and reveals arriving jobs for
  makespan minimization. Our [calendar](notice.md) fixes prefix lengths
  before any command is seen and asks which lengths suffice for
  universal feasibility.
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
