Read README.md and the target problem's proof before editing. Preserve the precise physical model, units and prior benchmark. Keep experimental search separate from replay. Document failed approaches and the assumptions they actually rule out. Never update reference outputs merely to pass tests. Show the new derivation, compare with prior work, and run bash verify.sh. Distinguish a candidate, a local replay, independent review, external acceptance and novelty. Do not submit results externally without authorization.

## Continuing a research session

- Inspect the working tree first. Preserve user work. Read the problem's results, research log, literature and applicable proofs. Start by reproducing the baseline.
- Keep problem-specific code and records together under problems/. Introduce shared infrastructure only for demonstrated reuse. Keep search out of verification and record the provenance of every certificate.
- Derive the connection from the model to the computation. Audit limiting arguments, exactness, signs, resource bounds and rounding. Seek a different implementation or mathematical route and test small cases and plausible errors. Label empirical findings.
- Maintain a dated log, hypothesis status, source coverage, authoritative results and prioritised next steps. Record human and AI roles only as known. See docs/roadmap.md.
- Use focused local commits when a working Git repository is available. Do not rewrite history, publish, submit, contact others or make significant resource commitments without approval. Consult the user before substantial architectural or research direction changes.

## Research Opportunity Discovery
Public open-problem catalogues are useful starting points but should not constitute the primary source of our research programme.

Widely advertised problems attract substantial parallel AI-assisted research. Other researchers using similar models may independently identify the same promising problems and converge on similar solutions.

Our objective is therefore not merely to solve known open problems, but to identify worthwhile and comparatively unexplored research opportunities.

### Discovery methodology
Regularly investigate specialist mathematical and scientific literature for:

- Explicit unresolved questions.
- Unexplained computational observations.
- Restrictive assumptions in existing theorems.
- Incomplete classifications.
- Gaps between numerical evidence and rigorous results.
- Limitations of existing algorithms.
- Opportunities for generalisation.
- Connections between otherwise separate research disciplines.
- Mathematical questions arising from practical scientific problems.

Do not restrict searches to recent publications. Older literature may contain neglected questions that have become tractable through modern mathematical techniques, computational methods or AI-assisted reasoning.

### Novelty assessment
Before committing substantial resources to a research direction:

1. Establish the precise research question.
2. Identify its original sources and relevant terminology.
3. Search for subsequent results, including alternative formulations.
4. Examine relevant preprints, repositories and pending public submissions.
5. Determine whether the proposed contribution is genuinely distinct from existing work.
6. Identify opportunities for meaningful contributions even if the original question has already been resolved.

Absence of a discovered solution does not establish that a problem is open. Document the scope and limitations of the literature search.

### Competitive differentiation
Prefer research directions where we possess a meaningful advantage through:

- Existing mathematical or computational infrastructure.
- Domain-specific knowledge.
- Independently developed mathematical formulations.
- Novel combinations of established techniques.
- Cross-disciplinary synthesis.
- Stronger verification methods.
- Generalisation beyond a predefined benchmark.

Do not abandon an entire research area merely because another researcher has obtained a particular result.

Instead, investigate whether the underlying methods can produce stronger theorems, broader applications or fundamentally different contributions.

### Original conjecture development
Actively develop original mathematical questions.

Use computational experimentation to identify patterns, formulate conjectures and investigate their relationship to established mathematical literature.

Maintain a clear distinction between an independently formulated conjecture and a conjecture demonstrated to be novel.

### Repository management
Maintain a lightweight research discovery directory containing candidate research opportunities, literature assessments and rejected directions.

Each serious candidate should include:

- A precise statement.
- Its scientific significance.
- Relevant established results.
- Evidence concerning novelty and competition.
- Proposed research approaches.
- Verification requirements.
- Potential intermediate contributions.
- Estimated resource requirements.

Periodically review and prioritise these candidates.

Avoid accumulating hundreds of superficial problem descriptions. A small collection of deeply investigated research opportunities is preferable.
