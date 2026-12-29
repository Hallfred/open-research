# Research log

## 2026-12-19 — Scoping and project brief

**Question:** Can a physics-constrained architecture grammar explain the prevalence of familiar hydraulic turbines and identify testable architectural alternatives?

**Decision:** Start with a deliberately small head-driven hydraulic grammar and an evidence-first architecture atlas. Treat visualizations as research outputs with explicit evidence tiers and traceable data. Defer broad claims, costly CFD and architecture optimization.

**Prior research:** Preliminary user-supplied novelty review suggests methodological gaps but explicitly disclaims exhaustive searching, patent clearance and physical validation.

**Established:** Project specification only. No grammar enumeration, benchmark validation, optimization, novel turbine or experimental data exist at the time of this entry.

**Next work:** Implement Milestone 0 and a small Milestone 1 slice as defined in research-plan.md. Record every failed rule/model and limitations before expanding.

## 2026-12-29 — Single-runner atlas v0.1

The [enumerator](atlas/atlas.py) applies four explicit compatibility rules
and identifies orders that differ only by interchanging parallel feeds.
Of 1,440 ordered descriptions, 1,296 conflict and 72 require a receiver
type. Of 72 fully specified passes, eight repeat another description.
The 64 distinct survivors rise to 120 if the single-ring restriction is
removed. This sensitivity rules out interpreting the raw count as a
measure of unexplored engineering opportunities.

The AI-assisted prototype passed six local tests. A browser replay
checked all 72 combinations of matrix cell and pressure setting. A
representative export took 0.30 seconds with 6.6 MB of peak traced
Python allocations on Linux x86-64 under Python 3.12.16. These figures
exclude interpreter and browser memory. The [atlas guide](atlas/README.md)
documents the source checks and the Francis-99 speed conversion.

Hydraulic feasibility, physical performance and originality remain
unassessed. The next step is to review the admission geometry with
separate axial locations for rings before broadening the search.
