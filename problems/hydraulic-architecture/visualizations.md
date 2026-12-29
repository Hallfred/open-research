# Visual research brief: make the physics legible and interesting

The project should feel like a **scientific observatory of possible machines**: exploratory, technically polished and genuinely fun to navigate. Visual identity is secondary to honest derivation. Design charts as interfaces to reproducible results, not decoration.

## Must-have first release (from actual enumeration output)

1. **Architecture atlas:** interactive or searchable map of discrete architecture families and their screened/unknown status. Axis selection and counts must come from the real grammar. Hover/click shows graph, parameters, constraints, reason codes and evidence tier.
2. **Design-space waterfall:** counts through raw generation, logical rejection, equivalence collapse and unique retained designs. Show the denominators and any overlap in rejection reasons.
3. **Morphology matrix:** compact heatmap of combinations with cells explicitly distinguishing invalid, unassessed and surviving—not just red/green.
4. **Machine graph gallery:** clean, readable schematics of a few *actually generated* architecture graphs with labeled stations/flows. Illustrations must say **schematic; not CFD**.

## When physics results exist and pass validation

5. **Operating-envelope maps:** head–discharge or dimensionless operating-point maps, with explicit domains, applicability and uncertainty regions; known turbine ranges cited separately.
6. **Velocity-triangle explorer:** a physically consistent interactive diagram showing `U`, `C`, relative velocity and whirl components, with Euler work and residuals updating together.
7. **Sankey energy budget:** available hydraulic power -> shaft power, residual kinetic energy and categorized losses (only if conservation balances and loss decomposition is valid).
8. **Candidate comparison:** efficiency versus discharge/head, efficiency *predicted* by a named model, with uncertainty/sensitivity bands, and a matched baseline.
9. **Pareto and quality-diversity maps:** searchable elites, constraint violations and lineage, plus side-by-side alternative mechanisms.
10. **Physics-to-geometry view:** coupled model inputs, indicative shape and performance only when there is a real geometry generator; do not suggest a 3D schematic is a simulated runner.

## Experience design

- Use Plotly for exploratory figures if it fits project dependencies; use Matplotlib for stable publication-quality static export. Consider a lightweight Streamlit or Dash explorer only if the data/API merits it.
- Use consistent symbols, SI units, descriptive legends, accessible colors, sensible log axes where justified, selection/filter controls and uncertainty display.
- Make visuals reveal *why* a candidate fails or survives. Expose rejected designs and failure statistics, not only winners.
- Make a **tour mode**: a small set of compelling, reproducible examples with a question, visual, derivation, and the limitation that prevents overclaiming.
- Make a **research mode**: editable operating parameters, source references, comparison runs, exportable chart/data and model applicability badges.
- Preserve accessibility: readable typography, explanatory captions, keyboard navigation where feasible, text equivalent to colors.
- On all model figures, visibly distinguish **measured**, **literature reference**, **analytical prediction**, **correlation estimate**, **CFD result**, **schematic**, and **unknown**.
- Avoid glows, streamlines, 3D renderings or animation if they could be mistaken for observed/simulated flow. Animations of the grammar or search history are fine, but must use real histories.

## Plot review checklist

Can a researcher tell what is observed versus generated? Are units and denominators defined? Are invalid/out-of-domain points shown? Are uncertainty and selection effects visible? Can someone reconstruct the figure? Are axis ranges/charts chosen without misleading truncation? Are geometry silhouettes clearly marked as schematic? If any answer is no, revise before publishing.
