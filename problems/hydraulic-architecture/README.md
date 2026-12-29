# Hydraulic Architecture Discovery (HAD)

**Status:** exploratory / unvalidated research programme  
**Central question:** To what extent do familiar hydraulic turbine architectures arise from physical constraints, rather than historical design choices?

HAD is an open, reproducible research playground for enumerating, evaluating and visualizing hydraulic energy-conversion architectures. It prioritizes **scientifically meaningful experiments with unusually good visual explanations**. It does not claim to have invented a turbine or proven that an architectural gap exists.

## Run the atlas

With Python 3.10 or later, run these commands from the repository root.
The generator uses only the standard library.

~~~sh
python problems/hydraulic-architecture/atlas/atlas.py
python -m unittest discover -s problems/hydraulic-architecture/atlas -v
~~~

Open `problems/hydraulic-architecture/atlas/output/Hydraulic-Atlas.html`
in a browser. The same folder contains the CSV, JSON catalogue and run
manifest. The [atlas guide](atlas/README.md) explains the views and how to
replay the [protocol](atlas/protocol.md) with a separate output folder.

The initial grammar yields 64 distinct configurations with compatible
declared interfaces. Changing the rule for a shared admission ring raises
that count to 120. All hydraulic performance remains unassessed.

See the [research plan](research-plan.md), [methodology](methodology.md),
[visualization brief](visualizations.md) and [prior-art assessment](literature.md).
The [research log](research-log.md) records the scope of this first experiment.

## Research questions

- Can a useful, non-circular morphology encode impulse, reaction and other hydraulic conversion concepts without naming Pelton, Francis or Kaplan as its primitives?
- Which regions are combinatorially excluded, excluded by explicit physical assumptions, technically unresolved or represented by documented existing machines?
- Do independently justified physical models recover known operating trends under a controlled validation protocol?
- Which architectures, if any, remain interesting after uncertainty, sensitivity and higher-fidelity checks?

## Scope and scientific guardrails

The initial scope is **head-driven, incompressible, steady single-stage hydraulic turbines** with clear boundary conditions. Water wheels, screws, hydrokinetic rotors, multistage systems and deformable runners belong in an explicitly labeled extension catalogue—not in an unvalidated common efficiency ranking. A morphology may represent these categories without claiming one shared evaluator can score them.

Visual output is a first-class result, but each figure must cite its dataset, equation/model version, assumptions, units and validation status. Never present a procedurally generated schematic as a computed flow field. Never label a candidate "new", "optimal" or "feasible" solely on the basis of a meanline calculation.

## Next check

Check whether the admission model distinguishes separate rings from
co-located sectors. Review the [family comparisons](atlas/README.md#comparisons-kept-outside-the-generator)
before adding physical screening. The current catalogue tests declarations
and records their incompatibilities. A prediction of performance will need
an independently validated model for a specified subset of designs.
