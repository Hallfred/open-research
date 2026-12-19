# Research plan: from morphology to credible discovery

## Guiding principle

Explore broadly, falsify quickly, and make the exploration legible. Good visual design helps understanding; it must not conceal simplifications or weak evidence.

## Milestone 0 — Audit, literature and pre-registration

- Inspect the existing repository, read root `AGENTS.md`, preserve ongoing work.
- Audit the supplied turbine novelty review (its judgments are preliminary; none are proof of novelty). Expand source coverage, including hydraulic turbomachinery textbooks/reviews, NTNU/HydroCen work, technical reports and academic indexes when accessible. Track full-text versus abstract-only access.
- Define physical scope, dimensional conventions, efficiency definition, boundary conditions and independent parameters. Distinguish SI-unit `n_q`, dimensionless `\sigma`, and any alternative specific-speed conventions.
- Record falsifiable hypotheses and *blind* criteria for rediscovery before running searches. Specify a held-out reference dataset, or explicitly declare if no suitable data exist.
- Produce a limitation register, a prior-art register, and an experiment manifest schema.

**Gate:** no architectural novelty claim; no broad search before model/domain definitions are documented.

## Milestone 1 — Architecture atlas v0 (the first fun, complete deliverable)

- Develop a small, explicit **morphological grammar** using flow path, transfer mechanism, admission, moving/stationary interactions and topology. Do not encode named historical turbines as search tokens.
- Build hard compatibility rules with reason codes, tests and examples. Separate logical contradictions from engineering conjectures.
- Canonicalize equivalent graphs so different token sequences cannot inflate the number of architectures. Count raw, rejected, equivalent and unique forms.
- Maintain an *evidence-linked comparison catalogue* of known families, independent of the generator; do not rely on the known-class labels for generation.
- Create exploratory graphics and searchable structured outputs.
- Ensure a deterministic full run finishes with modest local resources; document measured runtime and memory.

**Gate:** independent reviewers can interpret a sampled graph and reproduce the compatibility counts. Do not equate morphological survival with hydraulic feasibility.

## Milestone 2 — Physics evaluator v0

- Support one clearly scoped architecture subset at a time. Begin with ideal mass conservation, Bernoulli/energy balance with explicit loss terms, angular-momentum/Euler work and velocity triangles where applicable.
- Validate units, signed energy transfers, power bounds, nonnegative dissipation and reference analytic limits. Separate ideal lower-complexity reference models from empirical loss correlations.
- Represent physical evaluations as typed results: applicable / inapplicable / unknown / failed. Never silently score an out-of-domain geometry.
- Add losses only with documented sources and applicable ranges; assess sensitivity to coefficients and assumed efficiencies.
- Include cavitation as a carefully scoped screening constraint when sufficiently parameterized; do not claim it predicts actual cavitation onset.

**Gate:** golden analytic examples, independent calculations, sensitivity plots, dimensional tests and explicit applicability tests pass.

## Milestone 3 — Blind rediscovery benchmark

- Freeze the grammar, evaluator, objective, model parameters, success criteria and benchmark splits **before** optimization.
- Hold known turbine identities out of the search grammar, scoring logic and training data. Compare discovered *behavioural regimes*, not merely visual resemblance.
- Test whether preferred solutions transition across operating domains in physically reasonable ways, reporting all failures and counterexamples.
- Compare with reference datasets only where definitions and units are compatible. The Cordier plot is at most a contextual comparison, never proof of optimality or a universal constraint.
- Run ablations: remove one rule or loss term, vary model priors, random seeds and search budget. Report selection bias and model dependence.

**Gate:** document both positive and negative outcomes; rediscovery is not established if the models encode the answer.

## Milestone 4 — Quality-diversity exploration

- Try deterministic enumeration first. Then compare random search, evolutionary search and MAP-Elites or a similarly justified diversity optimizer.
- Preserve distinct architectures across interpretable behavioural axes. Track invalid evaluations, runtime and evaluator uncertainty.
- Use Pareto analysis of **defined and comparable** objectives (efficiency, robustness, complexity), not arbitrary weighted scores alone.
- Identify candidates genuinely separated from known comparison classes; assess whether they are only modelling artefacts.

**Gate:** claims survive baselines, seeds, sensitivity sweeps and an explicit equivalence audit.

## Milestone 5 — Higher-fidelity checks (optional, resource-gated)

- Select a very small number of candidates and matched conventional controls.
- Check geometric realizability, mechanical clearance, pressure boundaries, loss mechanisms and numerical convergence.
- Consider 2D/3D CFD only when justified; mesh independence and boundary sensitivity are mandatory for credible comparisons.
- Never imply experiment-level performance from CFD alone. Prototype only after independent engineering review.

## Candidate stopping points

A useful project does **not** require a new turbine. Valid outcomes include: a clean taxonomy with counterexamples, an open benchmark exposing failures of coarse evaluators, an empirical architecture atlas with uncertainty, or a reproducible negative result showing conventional families dominate within the stated model.

## First agent work package

Implement **Milestone 0 + a deliberately narrow slice of Milestone 1**:

1. Inspect repository status and rules; do not overwrite unrelated user work.
2. Document the initial grammar as a schema and implement a minimal enumerator with explanation-bearing rejection rules.
3. Build a CLI that exports deterministic JSON/CSV with run manifest, schema/version, exclusions and counts. Seed examples must be clearly labeled *illustrative*.
4. Produce at least three figures from actual export data: exclusion waterfall, architecture family matrix, and a searchable/topology graph gallery (static first; interactive if practical).
5. Add tests for deterministic canonicalization, exact counts, reason codes and graph validity.
6. Update the project research log with what was implemented, tested, measured and **not** established.
7. Stop for review at this gate rather than rushing into CFD or an unvalidated optimizer.
