# Minimum advance notice for EV charging

How far ahead must the operator announce aggregate power so that a
controller can serve **every feasible charging profile**? All cars
connect before hour one. Their energy needs and deadlines are known.

The [nine-page working paper](notice-paper.typ) gives an exact rule.
Each pair of cars can impose a requirement to see through hour d by
decision k. Together these requirements give the least sufficient
announcement calendar. The proof shows why adding other cars cannot
remove a requirement. Computing the calendar takes O(n log(n+1))
operations for n cars.

**Review status · 19 December 2026.** The [targeted recheck](review/findings.md)
found no required correction. The [comparison with Wang et al.](literature.md#ev2-source-check)
is limited to the abstract. Human review, priority and external acceptance
remain open.

## Example

Two cars require 1 kWh by hour 2 and 2 kWh by hour 4. Each charges at
0 or 1 kW. Two possible sequences of hourly commands start with 1 kW.

| Command in kW | Who must charge in hour 1? | Reason |
|---|---|---|
| 1, 2, 0, 0 | Late car | Both must charge in hour 2, which finishes the early car. |
| 1, 0, 1, 1 | Early car | There is no power for it in hour 2. |

One extra hour of notice is necessary and sufficient. Now add another
car requiring 1 kWh by hour 4. Giving it the first slot in both examples
hides the conflict. The [general construction](proof.md#necessity-by-two-saturated-sets-of-slots)
instead produces these profiles.

| Command in kW | Early car's first decision |
|---|---|
| 1, 3, 0, 0 | Must idle since all three charge next hour |
| 1, 0, 2, 1 | Must charge since its final hour is empty |

## Review draft

Run from the repository root with Bash and Python 3.10 or later.
The default suite uses only the standard library.

```bash
bash verify-ev.sh
```

The suite includes 19 checks for the paper and 16 for the separate
inverse problem. To run only the paper checks, use the commands in
§§6.1 and 8.2 from `problems/ev`. To render the PDF, run these commands
from the repository root with Typst 0.13.1 and its bundled fonts.

```bash
mkdir -p build/ev
typst compile problems/ev/notice-paper.typ build/ev/notice-paper.pdf
```

## Reading guide

| Topic | Where to look |
|---|---|
| Binary model, dispatch and whole-fleet lower bound | [Proof](proof.md) · [Proof audit](proof-audit.md) |
| Variable notice, block announcements and fast computation | [Calendar proof](notice.md) |
| Integer power levels, unused supply and adaptive requests | [Extensions](extensions.md) |
| Running the controller | [Python examples](usage.md) · [Implementation](preview.py) |
| Evidence and limits | [Results](results.md) · [Prior work](literature.md) · [Research log](research-log.md) |
| Review history and reproduction | [Packets and assignments](review/README.md) |

## Which fleets require a given calendar?

The [inverse problem](inverse.md) asks which calendars can occur and
how few cars can require them. This work is separate from the paper.
The proposed worst cases for three, four and five retained requirements
are [six](compression.md), [seven](four.md) and [nine](exchange.md)
cars respectively. The [lower-bound family](five.md) covers longer
lists too. See the [structural analysis](structure.md) and
[examples and optional solver checks](usage.md#which-fleets-require-a-given-calendar).
