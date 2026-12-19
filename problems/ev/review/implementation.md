# Implementation and reproducibility review

Audit the enclosed paper and Python files. Use a fresh extraction and
Python 3.10 or later. The packet contains the complete forward test
subset. The unrelated inverse tests and optional solvers are excluded.
Run from the extracted directory.

```sh
python3 -B -m unittest -v verification.test_preview verification.test_notice
```

Record the environment, command, exit status, test count and actual
totals. Compare each number and domain in §6 with the loops producing
it. Explain any difference between fleet, profile and calendar counts.

Trace the model through `preview.py` and the verification modules.
Check lookahead indexing, promises, ordering and ties, input assumptions,
truncation at the horizon, witness construction, full jobs, duplicate
jobs and large integer deadlines. Verify that the implementation uses
only available information. Identify any shared logic that weakens an
apparently independent check.

Perform at least one small independent calculation without importing the
production algorithm into the oracle. Also perturb a plausible sign,
deadline cutoff or tie in a disposable copy and see whether a test
detects it. Preserve the original files and expected results.

Return a claim-to-code table with section, function, check, evidence
and residual risk. Include a runnable reproducer for discrepancies
and the outcome of the perturbation. Keep experiments separate from replay.
