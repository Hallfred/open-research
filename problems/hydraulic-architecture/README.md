# Hydraulic Architecture Discovery (HAD)

**Status:** exploratory / unvalidated research programme  
**Central question:** To what extent do familiar hydraulic turbine architectures arise from physical constraints, rather than historical design choices?

HAD is an open, reproducible research playground for enumerating, evaluating and visualizing hydraulic energy-conversion architectures. It prioritizes **scientifically meaningful experiments with unusually good visual explanations**. It does not claim to have invented a turbine or proven that an architectural gap exists.

## Start here

1. Read [research plan](research-plan.md), [scientific safeguards](methodology.md), and [visualization brief](visualizations.md).
2. Review [prior-art assessment](literature.md) and document missing searches.
3. Implement the smallest working architecture representation and independently testable reference equations.
4. Build an interactive, labeled *exploration* of the enumerated design space using **actual program output**.
5. Only then add physical screening and pre-registered rediscovery experiments.

## Research questions

- Can a useful, non-circular morphology encode impulse, reaction and other hydraulic conversion concepts without naming Pelton, Francis or Kaplan as its primitives?
- Which regions are combinatorially excluded, excluded by explicit physical assumptions, technically unresolved or represented by documented existing machines?
- Do independently justified physical models recover known operating trends under a controlled validation protocol?
- Which architectures, if any, remain interesting after uncertainty, sensitivity and higher-fidelity checks?

## Scope and scientific guardrails

The initial scope is **head-driven, incompressible, steady single-stage hydraulic turbines** with clear boundary conditions. Water wheels, screws, hydrokinetic rotors, multistage systems and deformable runners belong in an explicitly labeled extension catalogue—not in an unvalidated common efficiency ranking. A morphology may represent these categories without claiming one shared evaluator can score them.

Visual output is a first-class result, but each figure must cite its dataset, equation/model version, assumptions, units and validation status. Never present a procedurally generated schematic as a computed flow field. Never label a candidate "new", "optimal" or "feasible" solely on the basis of a meanline calculation.

## Proposed local layout

```text
problems/hydraulic-architecture/
  README.md                 # entry point, reproduction commands once available
  research-plan.md          # phases, milestones, stopping rules
  methodology.md            # model validity, validation, evidence tiers
  visualizations.md         # charts, explorer and graphic integrity
  literature.md             # prior-art questions and source leads
  research-log.md           # dated decisions and failed hypotheses
  src/had/                  # typed Python package (when implemented)
  tests/                    # analytic cases, dimension and property tests
  data/                     # documented input datasets with provenance
  experiments/              # manifests and reproducible run configs
  figures/                  # curated generated visualizations; no manual edits
  explorer/                 # optional interactive UI (only after validated data)
```

Do not create all directories prematurely. Keep computational dependencies project-local. Do not alter unrelated projects or the root verification scripts.

## Initial result target

Produce a reproducible **architecture atlas v0**: a deterministic enumeration, a compatibility audit showing *why* architectures were excluded, a searchable catalogue of surviving designs and at least three accurate graphics from the same exported data. The atlas is a map of a *defined grammar*, not a complete map of physically possible turbines.

See [research plan](research-plan.md) for the acceptance criteria and [visualizations](visualizations.md) for the visual direction.
