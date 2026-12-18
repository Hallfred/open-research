# Honeycomb maintenance audit · 2026-12-18

## Confirmed

- Replayed `bash verify.sh` before edits successfully. It reproduced the
  stored order-58 output, exact Hermite bins and current regression suite.
  This is a local replay, not independent mathematical review or acceptance.
- Re-ran `bash verify.sh` after edits; all checks passed, including 13 unit
  tests across the two suites.
- All 11 Markdown files were checked for local links; none are broken.
- No internal numerical inconsistency was found in the candidate table or
  its stated decimal comparisons. Historical research-log entries are
  dated and describe the state at their respective checkpoints.
- Independently recomputed the three SHA-256 values recorded in
  [results](results.md). All match their corresponding moment files.
- Exact decimal arithmetic confirms the order-58 candidate width is
  `37023/10^24`. The prior width `5056/10^20` divided by this width is
  `50560000/37023` (about 1365.64). The order-58 `[0,8]` width is
  `38978/10^24`; replacing 8 by `7.774` reduces width by
  `1955/38978` (about 5.01565%). Both current endpoints round to
  `0.581700366379569566` at 18 decimal places.
- Reviewed all six C++ enumerators for array/index bounds, shifts,
  unsigned wraparound, integer widths and compile-time order limits. No
  concrete overflow, out-of-bounds access or undefined behavior was found
  within the documented orders. The modular arithmetic in the rectangle,
  strip and inverse programs is intentional; the bounded direct counts
  have separate stated limits.
- Added negative tests for malformed replay input, strip parameters,
  insufficient lifting moduli, invalid certificate parameters and a
  singular lower-witness system. These do not modify any reference output.

## Unresolved concerns

- Orders 49–58 still come from one underlying inverse-marginal enumeration.
  Reflection, phase, direction and reversion checks are useful internal
  checks, but they are not an independent enumeration.
- The key mathematical hinge for further scrutiny is the passage from
  finite-graph inverse marginal series to the bulk edge series in
  [inverse.md](inverse.md), particularly coefficient stabilization under
  the marked-support cutoff. This audit found no counterexample and does
  not claim to validate that argument independently.
- The spectral and entropy enclosures remain candidates. No external
  review, acceptance, exact value or novelty claim is established here.

## Reproduction and follow-up

From the repository root, run `bash verify.sh`. It uses a temporary build
directory, compares rather than rewrites references, and includes the
order-58 replay. Optional slower checks are `WALK_ORDER=42 bash verify.sh`
and `CHECK_RECTANGLES=1 bash verify.sh`. Start with [results](results.md)
and [research priorities](../../docs/roadmap.md) for the evidence map and
next independent-check objectives. Do not extend enumeration past order 58
without a separate resource and proof review.
