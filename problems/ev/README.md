# EV charging with advance notice

**How many future aggregate commands must an allocator see to honor
every feasible request?** For binary hourly charging with all cars
present from the start, the [candidate theorem](proof.md) gives a
simple prescription. Compute a number for every pair of cars and take
the largest. It works with any number of deadlines in the proposed proof.

If the amount of notice can vary, the [calendar theorem](notice.md)
gives the latest time to announce each command. It also identifies which
hours must stay together when the operator announces commands in blocks.
Both calculations use a single O(n log(n+1)) sweep over n jobs.

The [results and audit](results.md) describe the tests and scope. See
the [adversarial proof audit](proof-audit.md), [structural exploration](structure.md),
and [prior work](literature.md). The [log and next steps](research-log.md)
record remaining work. No external acceptance, priority or independent
review is claimed.

## Review draft

See the [consolidated reviews](review/findings.md) and the [combined targeted recheck](review/extensions.md).

[Minimum advance notice for binary EV charging with a common start](notice-paper.typ)
is a nine-page revised working paper. It covers the forward problem through
the least announcement calendar, the dispatch policy and the fast
algorithm. Sections 7 and 8 cover [integer rates, supply limits and
adaptive requests](extensions.md). The inverse results below are separate. No solver or
inverse classification is needed to check the paper.

From the repository root, with Typst 0.13.1, run

```bash
mkdir -p build/ev
typst compile problems/ev/notice-paper.typ build/ev/notice-paper.pdf
bash verify-ev.sh
```

Only PDF rendering requires Typst. The draft uses its bundled fonts.
The generated PDF is local to the ignored build directory.
The numerical checks in Section 6 are in
[test_notice.py](verification/test_notice.py). See the [review record](results.md#notice-paper-review-draft--19-december-2026)
for the verification boundary.

## Which fleets require a given calendar?

[Five requirements need at most nine cars](exchange.md) by a
computer-assisted exchange argument. The [matching example](five.md)
also gives a lower bound of q+4 for every q ≥ 5 by a direct argument.
[A longer horizon can reduce the minimum](five.md#a-longer-horizon-can-reduce-the-minimum)
for every q ≥ 4. Run `CHECK_FIVE_SMT=1 bash verify-ev.sh` with Z3
for the exchange proof and additional checks of the lower bounds.
The compressor itself uses no solver.

For four requirements the [computer-assisted argument](four.md)
gives an exact worst case of seven cars. To replay the symbolic
inclusion run `CHECK_FOUR_COVER=1 bash verify-ev.sh` from the repository
root with the isl shared library available. Alternatively run
`CHECK_FOUR_SMT=1 bash verify-ev.sh` with Z3 on PATH for the
[second implementation and reduced certificate](four-smt.md).
The default checks exercise the concrete examples and reconstructed
demands for this result.

The [compression proof](compression.md) shows that every realizable
list of three requirements can be achieved with at most six cars.
Some lists need all six. Use `compress(jobs)` in
[inverse.py](inverse.py) to construct a fleet with the same requirements
and horizon. It may change individual demands, total energy and feasible
commands. It does not generally minimize fleet size.

The [inverse results](inverse.md) give a complete rule for two entries.
After removing a possible initial slot-1 entry, they also cover any
length starting at a decision at least as large as its lead, including
the [equality case](boundary.md). For example, run this from
the repository root.

```bash
python3 -B - <<'PY'
from problems.ev.inverse import minimum_fleet
from problems.ev.preview import requirements

events = ((3, 5), (5, 7), (7, 8))
for horizon in (10, 11):
    jobs = minimum_fleet(events, horizon)
    assert requirements(jobs) == events
    print(horizon, len(jobs), jobs)
PY
```

The minimum rises from five to six cars. The horizon is the last
actual deadline. Jobs use (deadline, demand) in hours and kWh.
`minimum_fleet` returns `None` for a proved impossibility in its domain
and raises `NotImplementedError` for uncovered lists. The
[symbolic solver](symbolic.md) covers general lists at a computational
cost that grows rapidly with list length. Run
`python3 -B -m experiments.symbolic` and
`python3 -B -m experiments.check_inverse` from `problems/ev` for the
exploratory examples and comparisons. Neither runs during replay.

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

## Run locally

From the repository root use `bash verify-ev.sh` for the fixed checks.
Python 3.10 or later and Bash suffice. No external data or packages
are required. To try the three-car example from the same directory run

```bash
python3 -B - <<'PY'
from problems.ev.preview import Dispatcher, minimum_preview, obstruction

jobs = [(2, 1), (4, 2), (4, 1)]  # (last slot, required hours)
print("Extra hours", minimum_preview(jobs))
for tight, rows in obstruction(jobs):
    profile = [sum(t in row for row in rows) for t in range(1, 5)]
    controller = Dispatcher(jobs)
    print("Commands", profile, "tight slots", sorted(tight))
    for i in range(len(profile)):
        print(i+1, controller.step(profile[i:i+controller.lead+1]))
PY
```

A fresh dispatcher expects the current command and exactly the next
L commands at each call, truncated at the horizon. Its output is one
bit per job in input order. The input stream must be feasible offline
and previously announced entries may never change. The dispatcher checks
some malformed inputs and cannot promise service for forecast errors.
`obstruction` returns two lower-bound examples if L is positive and
`None` otherwise. Jobs and witnesses use one-based slot numbers.

The [exploratory challenge](experiments/challenge.py) is separate.
Run `python3 -B -m experiments.challenge` from this directory.

## Varying the notice

From the repository root, this example supplies just the required
prefix at each decision. The dispatcher sees only the slice passed to
`step`. The operator knows all jobs in advance.

```bash
python3 -B - <<'PY'
from problems.ev.preview import Dispatcher, requirements

jobs = [(2, 1), (6, 1), (8, 4)]
profile = (1, 0, 1, 1, 1, 0, 1, 1)
print(requirements(jobs))  # ((1, 2), (3, 6))
controller = Dispatcher(jobs, flexible=True)
for i in range(len(profile)):
    end = i + controller.window_size
    print(i+1, "known through", end, "charge", controller.step(profile[i:end]))
PY
```

See through hour 2 when deciding hour 1 and through hour 6 when deciding
hour 3. Every current command is also required. With `flexible=True`,
`window_size` includes the current command and any outstanding promises.
Longer windows are accepted up to the end of the horizon. The
`lead` attribute still reports the minimum constant lead, here 3.
`obstruction(jobs, by=t)` returns a witness for the furthest future
command needed by decision t, or `None` when no future command is due.

## Integer charging rates and requests during dispatch

Use (last slot, exact kWh, maximum kW) triples. Every integer level
from zero through the cap must be available. From the repository root
run

```bash
python3 -B - <<'PY'
from problems.ev.preview import rate_requirements, dispatch_rates

cars = [(2, 1, 1), (4, 3, 2)]
print(rate_requirements(cars))  # ((1, 2),)
for end, powers in dispatch_rates(cars, iter([1, 3, 0, 0]), adaptive=True):
    print("read through", end, "car powers", powers)
PY
```

Each yield reports the last one-based slot consumed and the powers in
input order. Supply must be feasible for the whole horizon. By default
the iterator uses the least fixed calendar for exact aggregate commands.
Set `adaptive=True` to let the controller defer some requests and
`curtail=True` to give upper bounds with free disposal. The calendar
calculation uses at most two row types per car. The dispatcher allocates
min(energy, cap) unit rows per car in these one-hour units. See the
[proof and limits](extensions.md) and [physical replay](verification/test_extensions.py).
