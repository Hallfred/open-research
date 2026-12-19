# Power bounds, integer rates and adaptive prefix requests

Candidate extension · 19 December 2026 · local derivation for
[Sections 7 and 8](notice-paper.typ). Keep the [common start](proof.md),
one-hour slots, known fleet, irrevocable allocations and binding values.
Take all sequences admitting a schedule with full information.

## Statement

Car i has positive integer deadline Dᵢ, energy Eᵢ kWh and maximum
power cᵢ kW, with Eᵢ ≤ cᵢDᵢ. Its power in a slot can be **any**
integer from 0 through cᵢ before or at its deadline and must be zero
afterwards. Its energy total is exact. Choose one service for the
entire horizon. The announced nonnegative integer pₜ in kW either
equals the aggregate or bounds it above. In the latter case unused
power expires freely and there is no way to buy extra power.

Divide Eᵢ = qᵢcᵢ + rᵢ with 0 ≤ rᵢ < cᵢ. At deadline Dᵢ use rᵢ
unit rows requiring qᵢ+1 hours and cᵢ−rᵢ rows requiring qᵢ hours.
Omit zero rows. Apply the [calendar rule](notice.md) to these rows.
For each pair (d,a),(H,b) with H−d ≥ 2, a < d and 2 ≤ b ≤ H−2, use

    k = max(1, 2+a−b, 2+(d−a)−(H−b)).
    F*(t) = max({t} ∪ {d from pairs with k ≤ t}).

For either service the sufficient fixed calendars are exactly those
above or equal to F* pointwise. If the controller may fetch additional
successive entries before each decision, F* is also the least possible
**worst-case last slot read at each decision**, attained simultaneously
by one policy. The policy can avoid some requests on individual paths.

## Why free disposal leaves the criterion intact

Take unit rows first. Every exact profile is an admissible upper bound.
On that input the sum of supplies already equals total required energy.
All hourly slack is nonnegative and sums to zero, so every schedule
realizes the exact profile. The whole-fleet obstructions therefore
remain valid. A service promising strictly positive surplus could
exclude these inputs. This argument would then need reconsideration.

For sufficiency maintain the [continuation invariant](proof.md).
Fix any feasible continuation and an extending schedule. Process the
unfinished rows with visible deadlines in earliest-deadline order.
Subtract only the plans already set aside. For the next row choose
the largest residual capacities in its remaining window, breaking
ties by time. If a chosen slot s is missing, there is a used slot w
outside the selection. Move the charge from w to s if space permits.
Otherwise among remaining rows

    use(s) = capacity(s) ≥ capacity(w) ≥ use(w).

The current row charges only at w of these two slots. Thus another row
charges at s and idles at w. Both have access to both slots. Swap the
charges. Iteration produces the same provisional row on every continuation.
In particular the argument does not require unseen schedules to use
the same total power at s or w.

After fixing visible rows and charging all remaining forced rows, let
C be the remaining current capacity and m the number of unfinished
optional rows left. Set the optional count to min(C,m). In a completion
using fewer, any currently idle optional row has a future charge.
Moving it forward preserves its energy and releases future capacity.
Repeat until the count is met. The priority exchanges in Section 3.2
now preserve the resulting column totals. Commit only the current
column. This reestablishes the invariant for every continuation.

## Why the unit rows preserve information

The quotient and remainder construction is established
[prior work](literature.md#integer-rates-and-supply-limits--19-december-2026).
An offline correspondence alone would leave a gap in a necessity proof.
A decomposition chosen after seeing the entire physical schedule could
assign different unit actions to identical physical histories.

For each car, read its powers in chronological order. Give its successive
units to labels 1 through cᵢ cyclically, continuing the cycle across slot
boundaries. The x units delivered in a slot use x distinct labels because
x ≤ cᵢ. At the end every label has qᵢ units and the first rᵢ have one
more. If qᵢ is zero the omitted labels were never used. All labels inherit
the car's deadline. After any prefix the label assignment is determined
by that prefix alone. Conversely, summing binary decisions by car is
immediate and preserves the same aggregate. Either simulation can run
the original policy internally, including its requests. Even if multiple
unit allocations have the same physical sum, a successful physical
policy would induce a successful unit policy. This transfers necessity
as well as sufficiency.

For (D,E,c) = (2,1,1),(4,3,2) the later demands are 2 and 1. Using
only the floor duration would erase (1,2). Indeed (1,3,0,0) and
(1,0,2,1) require the early car to idle and charge respectively in
slot 1. Restricting a car to off or full power also changes feasibility.
A single (2,2,2) can track (1,1) only with an intermediate level.
Neither observation rules out a different formula for other models.

## What adaptation can change

By decision t the controller sees at least the current value, retaining
all earlier answers. It can request the next unobserved value repeatedly.
The profile is fixed and the sender conveys no extra information.
Write Hπ(p,t) for the last index read by a successful deterministic
policy π. For a pair (k,d), the two whole-fleet witnesses agree through
d−1. Before requesting d the two interactions must agree, down to the
choice to ask or commit. If one ran through k without asking for d,
both would have identical decisions through k, which is impossible.
Both therefore force a read through d by k. Retention gives

    max over feasible p of Hπ(p,t) ≥ F*(t).

The maximizing input may differ across t. Another derivation takes the
maximum read index of π separately at each t. These maxima exist even
for unbounded supply values since the indices lie in [t,T]. They form
a fixed calendar under which one can simulate π, hiding unread values.
The fixed-calendar theorem gives the same bound. Following F* attains it.

A more selective policy starts each step with the current value and
outstanding promises. Discard completed unit rows, shift deadlines to
Dᵢ−t+1 and use remaining demands. Compute the largest deadline triggered
at residual slot 1, defaulting to 1. Fetch that far in original time if
necessary. Execute just the first dispatch step. This step belongs to
the residual least calendar enlarged pointwise to retain the known
prefix. The residual proof applies to every feasible continuation still
possible. Known entries beyond the last remaining deadline are immaterial.
After completion, idle through the original horizon.

A residual trigger has demand difference B−A in [1,H−d−1]. The early
row still has an idle slot. The later row still has at least two charges
and two idle slots. These counts could only have been greater or equal
initially. The original pair was eligible and its difference could have
moved by at most t−1. Its original k is therefore at most t. Every new
request ends at or before F*(t), as do retained promises by monotonicity.

At zero power no current choice is possible. If power reaches the
number of unfinished rows, fix the visible plans from the retained
prefix and charge all remaining rows. The exact service forces this.
With free disposal, each missing charge can be moved forward. Neither
shortcut needs fresh future values.

For (3,1),(5,3) the calendar requires seeing slot 3 by decision 2.
After a zero first command the demand difference remains 2. On
(0,1,1,1,1) the policy can charge the later car in hour 2 without
reading hour 3. On (1,1,0,1,1) and (1,1,2,0,0) a common first
allocation is possible, but the earlier car must respectively receive
one and zero units through hour 2. The controller must distinguish
these paths by then. This example concerns the timing of disclosure.
It gives no distributional estimate or per-input optimality claim.

## Cost and replay

Multiplicities add no conditions since equal deadlines impose none.
The sweep uses at most 2n rows for n physical cars, O(n log(n+1))
arithmetic operations and O(n) words allowing for indices, deadlines,
energies and caps. Division with remainder counts as one operation.
The reference dispatcher expands M = Σ min(Eᵢ,cᵢ) positive rows and
can recompute the sweep on them each hour. With w visible slots,
sorting the visible capacities anew per row costs at most
O(M w log(w+1)) operations in addition to O(M log(M+1)) for the
row sorts and sweep. This implementation is pseudopolynomial.
Supply values can also require more bits than the fleet data.

[The direct check](verification/test_extensions.py) builds labeled
physical schedules first. It groups each under its exact profile and
under every dominating bound up to the sum of caps per hour, then
uses the backward game on physical powers. The bound on enumeration
keeps every exact obstruction. The proof covers larger supplies too.
The generator check counts actual iterator reads before each yield.
See [results](results.md) for the finite domains and counts.
