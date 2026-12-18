Read README.md and the target problem's proof before editing. Preserve the precise physical model, units and prior benchmark. Keep experimental search separate from replay. Document failed approaches and the assumptions they actually rule out. Never update reference outputs merely to pass tests. Show the new derivation, compare with prior work, and run bash verify.sh. Distinguish a candidate, a local replay, independent review, external acceptance and novelty. Do not submit results externally without authorization.

## Continuing a research session

- Inspect the working tree first. Preserve user work. Read the problem's results, research log, literature and applicable proofs. Start by reproducing the baseline.
- Keep problem-specific code and records together under problems/. Introduce shared infrastructure only for demonstrated reuse. Keep search out of verification and record the provenance of every certificate.
- Derive the connection from the model to the computation. Audit limiting arguments, exactness, signs, resource bounds and rounding. Seek a different implementation or mathematical route and test small cases and plausible errors. Label empirical findings.
- Maintain a dated log, hypothesis status, source coverage, authoritative results and prioritised next steps. Record human and AI roles only as known. See docs/roadmap.md.
- Use focused local commits when a working Git repository is available. Do not rewrite history, publish, submit, contact others or make significant resource commitments without approval. Consult the user before substantial architectural or research direction changes.
