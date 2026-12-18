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
