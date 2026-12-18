# EV preview log · 18 December 2026

## Start and hypotheses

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
