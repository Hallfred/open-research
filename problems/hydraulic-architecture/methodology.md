# Scientific methodology and claim discipline

## Levels of evidence

Use these literal states in data and visible outputs:

1. **Enumerated** — constructible in the declared grammar only.
2. **Compatibility-screened** — passes explicit logical rules; *not* physically feasible by implication.
3. **Analytically evaluated** — applicable equations solved in a declared idealization.
4. **Correlation-screened** — empirical losses/cavitation indicators evaluated within stated validity ranges.
5. **Numerically validated** — an independently checked numerical model, including convergence and boundary-condition sensitivity.
6. **Experimentally supported** — an identified physical test with uncertainties and traceable measurement data.

Add **unassessed**, **out of domain**, **invalid geometry**, and **model failure** as separate outcomes. Never convert unknowns to zero or filter them invisibly.

## Physical conventions

- Record whether the hydraulic source is head-driven or free-stream; avoid ranking unlike resources with a shared hydraulic efficiency denominator.
- Distinguish gross/net head, static/total pressure, water flow rate, shaft power and electrical power. Label reference stations.
- For appropriate steady control volumes: `P_available = rho * g * Q * H_net`, `eta_hydraulic = P_shaft / P_available`. Other conversion categories require their own boundaries.
- For rotodynamic stages in a consistent sign convention: `w_shaft = U_in*Ctheta_in - U_out*Ctheta_out` (with station conventions and rotor geometry stated); document sign reversals.
- Do not claim all architectures are described by Euler's rotodynamic equation—wheels, screws and displacement machines can require other models.
- Use dimensionless specific speed only with a fully stated definition, including whether angular velocity is rad/s; do not plot incompatible formulas on a common axis.
- Handle efficiency within physically meaningful bounds, losses as nonnegative under passive assumptions, and cavitation as a *screening indicator*, not a guarantee of safe operation.

## Model validation matrix

| Check | Minimum evidence |
|---|---|
| Dimensional consistency | Unit-aware tests or explicit symbolic dimensional audit |
| Conservation | Mass/energy/angular-momentum residuals |
| Sign convention | Hand-worked turbine/pump/zero-work cases |
| Reference limits | Ideal jet momentum transfer; zero-turning/no-work case; idealized rotor triangle |
| Monotonicity | Test only where mathematically justified; never impose as universal |
| Numeric repeatability | Fixed seeds and tolerances; dependency lock or pinned constraints |
| Physical applicability | Out-of-domain result carries a reason |
| Robustness | Parameter sweeps with documented baselines |
| Novelty | Dedicated literature and claim-level patent review before public novelty language |

Avoid fitting empirical parameters to a benchmark and then claiming the same benchmark as blind validation. Store source bibliography and raw observations separately from derived labels.

## Reproducibility contract

For each result record: run ID, UTC timestamp, code commit, grammar version, model version, dataset checksum, configuration, units, seed, machine/software versions where needed, and per-candidate evaluation state/reason.

Generated charts must trace back to an immutable machine-readable results file; either ship the small data or a deterministic reproduction command. Include the scope, limitations and source on every exported figure, with uncertainty or model status clearly labeled.

Any architectural "gap" is a hypothesis until confirmed against the known-art catalogue, geometry equivalence, sensitivity and higher-fidelity checks. Report unsuccessful searches and unexpected conventional results.

## Research ethics

No fabricated CFD, flow visualizations, benchmark metrics, measurements or citations. Do not manufacture visual realism through unsupported interpolation. Clearly label toy demonstrations, synthetic inputs, schematic geometry and model-predicted results. Never modify reference outputs merely to make a chart look impressive. Seek approval before external publication, claims of patentability, expensive computing or hardware work.
