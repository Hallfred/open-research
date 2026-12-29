# What does a surviving layout mean?

**Pre-run scope, 29 December 2026** · Enumeration protocol for [the draft brief](https://github.com/Hallfred/open-research/pull/1) at 9682ecdc77ac5754a5053a81fb3f603ad1332830. The name of a historical turbine is never a generator token.

## Boundary and vocabulary

Consider a head-driven, steady, incompressible water stage with one runner. A common supply feeds one or two parallel stationary modules. These discharge to the same runner, followed immediately by a collector. This grammar describes **port declarations**. It has no dimensions or blade shapes. It makes no assumption that a matching port ensures a constructible machine.

* A jet (J) has an aerated outlet and uses part of the inlet circumference. Two liquid-filled sector feeds are available, a stationary guide (G) and a plain duct (D). Two annular feeds, a guide (A) and a plain duct (B), each occupy the entire circumference. Sector size is unspecified. We only ask whether disjoint sectors can be declared, never whether enough physical space is available.
* The runner's inlet and exit are either both exposed to the same ambient pressure (open) or both liquid-filled (filled). The declared **static** pressure difference between its stations is either zero or positive from inlet to outlet. This idealizes only the station averages. It says nothing about local blade pressure or shaft work.
* A route label records an axial traverse, an inward-to-axial turn, tangential bucket traversal or two crossings of one runner. These are abstract labels. They deliberately do not constrain the interfaces. Doubling this vocabulary doubles the raw counts without teaching us any hydraulics. Two crossings refer to the same rotor.
* The immediate receiver accepts an aerated stream (catch), requires a filled outlet (diffuser), or has an unknown interface (pending). An intermediate free surface, transition or extra casing would require another grammar.
* Feed order carries no azimuth, handedness or elevation. Only permutations of the parallel feeds are equivalent. A repeated label denotes two modules. Swapping parallel modules never changes the reasons or status. There is no equivalence test on real machine geometry.

## Tests specified before enumeration

1. Reject only simultaneous contradictory port declarations, an ambient-to-same-ambient static drop, or exclusive use of the same annulus by several feeds. Record all reasons, even when they overlap. A pending receiver in an otherwise consistent design stays unassessed. Unknown is never assigned a score.
2. The only admissible open interface is one jet or two jets with zero static drop. With the single-annulus restriction, expect four individual filled feeds, plus the three multisets of size two from the two sector feeds. Allow both static pressure tags for each filled pattern. Each consistent pattern has one specified receiver, one incompatible receiver and one unassessed receiver. These sums give an independent check, before any code is run.
3. Remove the single-annulus requirement in a separate sensitivity count. This admits a different model of admission. Expect all ten two-element multisets of the four filled feeds. No other changes are allowed. The difference measures sensitivity to the admission rule.
4. All survivors have **unassessed physics**. An equivalent code, rejected row, pending receiver and survivor must all be inspectable. No model fits, field observations, experimental efficiency estimates or claims of rediscovery.

## Conventions reserved for later work

Station 0 is the upstream total-head boundary, 1 and 2 are the runner interfaces, 3 is the downstream boundary. A later scoped model could use net total head H between 0 and 3 in metres, discharge Q in m³/s, density ρ in kg/m³, and gravitational acceleration g in m/s². Shaft efficiency for this boundary would be P_shaft/(ρgQH), excluding generator losses and separating mechanical and internal hydraulic losses when available. Positive work out of a rotor with valid velocity triangles uses U₁Cθ₁ − U₂Cθ₂ in J/kg, with the positive direction of rotation used at both stations. A double crossing needs its own analysis.

Here n_q denotes numerical rpm × √Q / H^(3/4) in the stated units, whereas σ = ω√Q/(gH)^(3/4) uses angular speed ω in rad/s. Their conversion factor is (2π/60)g^(−3/4) for those units alone. Neither quantity is inferred from a token.

## Conditions for a future blind comparison

No suitable multi-family held-out dataset is loaded. Do not optimize or run a rediscovery test on these rows. Freeze an independent multi-family reference set and its units, split by machine not operating point, remove names from inputs and scores, and lock the evaluator and abstention policy before testing. A proposed benchmark would require a higher balanced identification accuracy than a constant-family baseline on held-out machines, using a predeclared machine-level uncertainty analysis, counting abstentions as misses. Repeat with and without the admission assumption. If labels, near-duplicate geometries, or family-specific parameter ranges leak into features, invalidate the comparison. Registration is pending.

## Remaining limitations

The grammar omits mixed boundaries, elevation, angular location, flow division, passage areas, swirl, leakage, head losses, cavitation, materials, shaft loads, free-stream and displacement machines. Many visually different labels may be geometrically indistinguishable. The only testable claims made here concern a finite vocabulary and its accounting.
