# Research priorities

## EV scheduling

**Targeted review complete · 19 December 2026.** Keep the
[nine-page draft](../problems/ev/notice-paper.typ) at `1547f97`.
The [recheck](../problems/ev/review/findings.md) requested no changes.
The next decision is whether to seek human mathematical review.
External contact and submission require separate approval.

1. Keep the [Wang comparison](../problems/ev/literature.md#ev2-source-check)
   qualified as abstract-only. If full text becomes available, check
   whether the region covers every feasible profile and one irrevocable
   policy serves all continuations. Priority remains open.
2. Reopen the forward proof only for material new evidence. Leave
   continuous rates and selective disclosure parked.
3. Keep [inverse realization](../problems/ev/inverse.md) separate.
   The [four-entry cover](../problems/ev/four.md) and [five-entry
   exchange](../problems/ev/exchange.md) give a natural stopping point
   through five entries. Larger cases and solver-free alternatives
   can wait for a separate decision. No part of the draft depends on
   their resolution.

## Honeycomb programme

The [honeycomb audit](../problems/honeycomb/results.md) now covers
orders through 42 by walks, 48 by log derivatives, and 58 by edge
marginal inversion. The [cylinder calculation](../problems/honeycomb/cylinders.md)
and [rotation quotient](../problems/honeycomb/necklaces.md) give a
separate route without enumerated moments.

The [standalone proof](../problems/honeycomb/certified/README.md)
and two accompanying files have passed the catalogue tools locally.
Prioritize independent mathematical review of the row trace, conversion
from two-column growth to per-site entropy and integer transforms.
The owner authorized a Left to Solve submission. Check the [research log](../problems/honeycomb/research-log.md) before any follow-up. Prioritize review of the [polynomial trace calculation](../problems/honeycomb/filtered/README.md).

1. **Audit the [winding proof](../problems/honeycomb/winding.md) and
   [uniform estimate](../problems/honeycomb/rate.md).** Review the
   conditional monomer estimates, root multiplicities, horizontal sign
   bound and extraction of the vertical generating function. The [weighted sum](../problems/honeycomb/paths.md)
   now has two local implementations. Scrutinize the [rate identity](../problems/honeycomb/bridges.md),
   especially the cut selection, the comparison of vacancy weights across
   volumes and summability of the path tails. Review the
   [first-arrival argument](../problems/honeycomb/ascents.md) for
   forgotten deletions. Determine whether retaining short excursions
   after a dip narrows the rate interval. For the entropy itself,
   work on the weight of one-descent cycles. Compare prior
   double-cover work before assessing priority. At height
   30 the current integer proof fails and memory requirements rise.
   Reassess both before any larger runs.
2. **Challenge the moment extension.** Review the [attachment lemma](../problems/honeycomb/inverse.md)
   and the coefficientwise infinite-volume substitution. Verify orders
   49–58 by a distinct route. Keep earlier replays and compare every
   coefficient. Audit the [finite-memory norm criterion](../problems/honeycomb/cycles.md)
   and distinguish bounds on the relaxed and true trees.
3. **Assess significance.** Follow the [literature gaps](../problems/honeycomb/literature.md)
   on star-graph expansions, inverse activities, matching polynomials
   and finite-memory spectra. Seek independent review before attributing
   novelty. External contact and publication require approval.
4. **Improve the algorithms.** Test graph enumeration against strip
   inversion at small orders. Measure the cost of wider residues and
   larger cycle limits. Plan checkpoints and resources before long runs.
   See the [experiment log](../problems/honeycomb/research-log.md).
5. **Test portability.** Compare a second edge-transitive lattice against
   published coefficients, with a separate support bound and its own
   normalization. Share infrastructure only after demonstrating a need.
   Defer unrelated programmes.

## Thermal memory · 29 December 2026

Keep the [three tests](../problems/thermal-memory/README.md) fixed. See [results and limits](../problems/thermal-memory/results.md) for the current claims.

1. Independently review the [first sine mode](../problems/thermal-memory/information.md), especially the quantifiers and weak parabolic comparison. Test a fluctuation model that transports the initial covariance, with an additional noise term. Distinguish a failure of instantaneous covariance reset from failure of a macroscopic heat law.
2. For the unperturbed flat case, address the gap between the [one-snapshot time window](../problems/thermal-memory/snapshot.md) and linear time. Establish tightness for the [smooth fluctuation field](../problems/thermal-memory/smooth.md), or exhibit a failure. The [controlled pattern test](../problems/thermal-memory/patterns.md) uses a different experiment.
3. Try curvature-weighted trials in the [finite-size conductance recursion](../problems/thermal-memory/conductance.md) at three and four sites. Look for a cancellation stable in size. Keep the fixed-size and large-size limits in their stated order.
4. For a stationary numerical transport study, require the [harmonic control](../problems/thermal-memory/harmonic-current.md), step refinement, both boundary heats and a bulk current, independent seeds and uncertainty that respects time correlations. Reserve temperature pairs and changed frictions. The existing [short simulation](../problems/thermal-memory/trial.md) only tests preparation inference.
