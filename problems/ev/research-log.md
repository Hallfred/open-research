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
