# EV2 · focused recheck of the forward draft

Keep this material private. Review the nine-page paper, checking
the changes from the previous seven-page draft in extensions.diff.
The earlier changes from EV1 are in revision.diff. Use recheck.md for
the remaining EV1 questions, including [5] and [9]. Record access
limits rather than inferring priority. Disclose any prior involvement.

1. In §7.1 test whether the spare-capacity move, the saturated exchange
   and the choice of optional count preserve **every** continuation.
   Verify exactly where the argument needs the full set of supplies.
2. Check [11], Definition 2 and Lemma 1 against §7.2. Could a physical
   policy evade the unit-row lower bound by giving different virtual
   labels to the same physical prefix? Check zero rows, nonzero
   remainders, distinct deadlines and the two complexity statements.
3. In §8 audit the worst-case quantifiers, request timing, retained
   promises, residual index conversion and saturation shortcuts.
   Challenge the three example histories. No per-profile optimality
   claim is intended.
4. From the extracted directory run both §6.1 and §8.2 with Python
   3.10+. Check that the oracle enumerates physical powers directly
   and that the policy reads only the claimed portion of its input.

Return one short Markdown report with evidence, severity and necessary
corrections for each outstanding issue. Include the affected case or
passage. Stop after these checks unless a substantive defect emerges.
No external contact, manuscript upload or new model expansion.
