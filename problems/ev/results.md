# EV preview results and audit · 18 December 2026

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

The scope excludes flexible arrival times, noisy previews, varying power
ratings, opt-outs and discharge. The fleet is fixed before the operator
chooses a profile. A service product restricted to a subset of profiles
could need less notice.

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
runs are same-session local evidence, with no external review or novelty
determination.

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
