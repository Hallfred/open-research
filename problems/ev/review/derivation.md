# Independent derivation

Attempt to prove or refute the conjecture below from scratch. Use a fresh
context with no repository access. This brief contains the entire input.
Do not seek an existing proof. You may use local scratch calculations.

## Model

There are n ≥ 1 known cars. Car i is available from slot 1 through its
positive integer deadline Dᵢ inclusive. During each one-hour slot it may
charge at 0 or 1 kW. It must receive exactly eᵢ kWh, an integer from 1
through Dᵢ. Charging can pause and restart freely. There are no losses,
discharge or additional feeder limits. T is the maximum deadline.

A feasible aggregate profile p is any length-T vector of column sums of
a binary allocation matrix with the stated row sums and zeros after each
deadline. The controller must realize every such profile exactly, with
one deterministic policy. The fleet is known before slot 1. A calendar F
is fixed before the profile is chosen. It has integer values t ≤ F(t) ≤ T
and is nondecreasing. Just before committing all car decisions for slot t,
the controller knows the binding command prefix through F(t), its own past
actions and no other information about future commands. Decisions cannot
be revised.

## Conjecture

For each pair with deadlines d < H and respective demands a and b, put
u = d−a and v = H−b. Include the pair only if H−d ≥ 2, u ≥ 1, b ≥ 2 and
v ≥ 2. Equal deadlines give no condition. For each included pair set

    k = max(1, 2+a−b, 2+u−v).

A calendar is sufficient if and only if F(k) ≥ d for every included pair.

## Deliverable

Give separate verdicts on necessity and sufficiency. Supply a complete
argument for each direction you establish, including the quantifiers
over policies, profiles and arbitrary finite fleets. For a refutation give
concrete data and a checkable reason the asserted direction fails. If stuck,
identify the exact unresolved implication. Derive the least calendar and
minimum fixed number L of future slots, F(t) = min(T,t+L), conditional
on the conjecture. Report this attempt before seeing any other material.
