# Research priorities

The [honeycomb audit](../problems/honeycomb/results.md) reproduced the
original candidate locally and produced an extension. The next steps in
priority order are:

1. **Challenge the extension.** Recheck the phase average, degree cutoff,
   modular lifting and independent rounding calculations. Seek a distinct
   walk enumeration beyond order 32. Maintain the original replay.
2. **Assess significance.** Follow up the [literature gaps](../problems/honeycomb/literature.md).
   Keep an independent specialist review separate from a new implementation.
   External contact and publication require approval.
3. **Test structural improvements.** Study honeycomb-specific spectral
   support and symmetry reductions. See the [hypotheses and proposed
   tests](../problems/honeycomb/research-log.md). Quantify the gain per
   unit cost before committing to longer runs.
4. **Check portability.** Compare a second lattice against published
   coefficients with its own support and normalisation. Extract shared
   code only if the benefit is demonstrated. Defer unrelated programmes.
