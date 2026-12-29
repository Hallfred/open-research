# EV notice paper reviews

**Review complete for the nine-page draft.** Read the [findings](findings.md)
for the verdict, scope and the remaining literature question. The raw
reports are private. The tracked files in [briefs](briefs/) are the
assignments the reviewers received.

| Round | Draft | Assignment | Outcome |
|---|---|---|---|
| EV1 | `fc9e1a0` · 6 pages | [Derivation](briefs/derivation.md), [adversarial](briefs/adversarial.md), [implementation](briefs/implementation.md), [priority](briefs/priority.md) | Four reports. Revised citations, proof details and replay instructions in `767d810`. |
| EV2 | `1547f97` · 9 pages | [Extensions](briefs/extensions.md) and [outstanding EV1 checks](briefs/recheck.md) | Recheck passed. The comparison with Wang et al. remains limited to their abstract. |

The derivation assignment supplied the proposed formula and withheld the
proof. The reviewers disclosed varying prior context. See the register
before interpreting their independence. The inverse problem was outside
both reviews.

## When must the operator reveal hour 3?

The [one-page review note](EV-Notice-Review.pdf) asks whether the
[whole-fleet construction](../proof.md#necessity-by-two-saturated-sets-of-slots)
preserves a two-car conflict in the presence of other cars. This is a
worked example for discussion. The general proof and the open
[prior-work comparison](../literature.md#ev2-source-check) are unchanged.

All three cars connect before hour 1. They draw either 0 or 1 kW.
A needs exactly 2 kWh by hour 3. B and C need 2 and 1 kWh respectively
by hour 5. The operator commits to a growing prefix of a feasible order
on a fixed calendar. Assignments are irreversible.

| Total kW by hour | One assignment by hour | Energy A must have by hour 2 |
|---|---|---|
| 1, 1, 3, 0, 0 | A, B, ABC, idle, idle | 1 kWh because all three must charge in hour 3 |
| 1, 1, 0, 2, 1 | A, A, idle, BC, B | 2 kWh because A cannot charge after hour 2 on this profile |

Both orders allow A to charge first. By the second decision the controller
must know the third total. The two orders alone show necessity. Checking
sufficiency for this fleet requires considering **all** feasible orders.

Run the [standalone check](five_slots.py) from the repository root with
Python 3.10 or later.

~~~sh
python3 -B problems/ev/review/five_slots.py
~~~

The script groups 150 labelled schedules into 63 distinct aggregate
profiles. It works forward, trying a common assignment at each observed
prefix and retaining every continuation consistent with that assignment.
Exactly 32 of 42 calendars work, precisely those with F(2) ≥ 3.
The least calendar is (1, 3, 3, 4, 5). This case is already within the
range of the [backward check](../verification/calendars.py).
Neither method establishes the general theorem from finite tests.

## Rebuild the historical packets

Run from the repository root with Python 3.10+, Typst 0.13.1 on PATH
and Git history containing the pinned commits.

```sh
python3 -B problems/ev/review/package.py
(cd build/ev/review && sha256sum -c SHA256SUMS)
python3 -B problems/ev/review/package_ev2.py
(cd build/ev/ev2 && sha256sum -c SHA256SUMS)
```

The EV1 builder reads the four briefs and [report instructions](briefs/report.md)
from `a5a7ebc`. The EV2 builder combines the earlier questions from
`767d810` with the extension brief from `36cb7c0`. It includes the
forward files and the two source diffs from EV1 through EV2.
Rebuilding replaces local archives. Timestamps can affect checksums.
Preserve distributed copies separately if exact identification matters.

## Handling reports

The five original report filenames in this directory are ignored by
Git. Keep uploads there or in private storage, separate from the
tracked briefs. Local backup copies and checksums are under
`build/ev/received/` and `build/ev/received/ev2/`. Preserve them
before clearing build files. Never package the entire review directory.

If a substantive issue warrants another review, record the draft,
reviewer exposure, evidence and disposition in the register. Reproduce
reported failures before editing the paper. Sending material or contacting
reviewers externally requires separate authorization.
