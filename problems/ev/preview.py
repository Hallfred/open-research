"""Binary charging with common availability from slot one. See notice-paper.typ."""
from bisect import bisect_right
from collections import deque
from itertools import groupby, islice


def _fleet(jobs):
    rows = tuple((d, a) for d, a in jobs)
    if not rows or any(type(d) is not int or type(a) is not int or
                       not 1 <= a <= d for d, a in rows):
        raise ValueError("expected nonempty (last slot, required hours) pairs")
    return rows


class _PrefixMax:
    """Insert-only Fenwick tree. Store the contributing row as well as its score."""
    def __init__(self, size):
        self.tree = [(0, None)] * (size+1)

    def add(self, pos, score, row):
        while pos < len(self.tree):
            if self.tree[pos][0] < score:
                self.tree[pos] = score, row
            pos += pos & -pos

    def best(self, pos):
        score, row = 0, None
        while pos:
            if self.tree[pos][0] > score:
                score, row = self.tree[pos]
            pos -= pos & -pos
        return row


def _events(rows):
    """Undominated (decision slot, required horizon, early row, late row)."""
    order = sorted(range(len(rows)), key=lambda i: -rows[i][0])
    # Imbalance = demand minus idle slots. Ranks start at one.
    keys = [key for key, _ in groupby(sorted(2*a-d for d, a in rows))]
    demand = _PrefixMax(len(keys))
    idle = _PrefixMax(len(keys))
    candidates = []
    next_late = 0
    for i in order:
        d, a = rows[i]
        if a == d:
            continue
        while next_late < len(rows) and rows[order[next_late]][0] >= d+2:
            j = order[next_late]
            next_late += 1
            end, b = rows[j]
            if 2 <= b <= end-2:
                pos = bisect_right(keys, 2*b-end)
                demand.add(pos, b, j)
                idle.add(len(keys)+1-pos, end-b, j)
        # On the low side only b matters, on the high side only end-b.
        split = bisect_right(keys, 2*a-d)
        for j in (demand.best(split), idle.best(len(keys)-split)):
            if j is not None:
                end, b = rows[j]
                k = 1 + max(0, a+1-b, d-a+1-(end-b))
                if k < d:
                    candidates.append((k, d, i, j))

    # Once slot d has been announced, later decisions retain it.
    last = 0
    for event in sorted(candidates, key=lambda e: (e[0], -e[1])):
        if event[1] > last:
            last = event[1]
            yield event


def requirements(jobs):
    """Return the necessary and sufficient (k, d) pairs.

    When deciding slot k, see through d. Both slots are one-based.
    Each decision also requires its current command.
    """
    return tuple((k, d) for k, d, _, _ in _events(_fleet(jobs)))


def minimum_preview(jobs):
    """Number of future hourly commands needed for a constant preview."""
    return max((d-k for k, d in requirements(jobs)), default=0)


class Dispatcher:
    """Call step once per slot, with the current command and exact preview.

    Default windows have fixed lead truncated at the horizon. With flexible=True
    pass at least window_size commands and retain previously announced entries.
    The guarantee assumes an offline-feasible profile. Local input checks
    cannot determine the feasibility of unseen commands. With curtail=True
    the commands are nonnegative integer upper bounds, with free disposal.
    """
    def __init__(self, jobs, *, flexible=False, curtail=False):
        rows = _fleet(jobs)
        events = requirements(rows)
        self.lead = max((d-k for k, d in events), default=0)
        self._flexible = flexible
        self._curtail = curtail
        self._due = deque(events)
        self._deadlines, self._left = zip(*rows)
        self._order = sorted(range(len(rows)), key=self._deadlines.__getitem__)
        self._end = max(self._deadlines)
        self._time = 1
        self._promised = ()

    @property
    def window_size(self):
        """Commands to send now, including the present and any prior promises."""
        t = self._time
        if t > self._end:
            return 0
        if not self._flexible:
            return min(self.lead+1, self._end-t+1)
        end = self._due[0][1] if self._due and self._due[0][0] == t else t
        return max(len(self._promised), end-t+1)

    def step(self, window):
        """Return one 0/1 action per car in original input order."""
        return self._step(window, self.window_size)

    def _adaptive_size(self, current):
        # A zero command leaves no choice. At saturation all unfinished
        # jobs can charge, moving a later unit forward under curtailment.
        pending = max(1, len(self._promised))
        unfinished = [(d-self._time+1, a) for d, a in zip(self._deadlines, self._left) if a]
        if current == 0 or current >= len(unfinished):
            return pending
        # Only the residual pairs requiring disclosure *now* matter.
        first = next(_events(unfinished), None)
        return max(pending, first[1]) if first and first[0] == 1 else pending

    def _step(self, window, required):
        t, d, need = self._time, self._deadlines, self._left
        if t > self._end:
            raise ValueError("past the last slot")
        window = tuple(window)
        upper = self._end-t+1 if self._flexible else self.window_size
        if not required <= len(window) <= upper:
            raise ValueError("wrong preview length")
        if any(type(p) is not int or p < 0 or (not self._curtail and p > len(need))
               for p in window):
            raise ValueError("invalid aggregate command")
        if window[:len(self._promised)] != self._promised:
            raise ValueError("preview was revised")

        loads = list(window)
        action = [0]*len(need)
        optional = []
        for i in self._order:
            slots = d[i]-t+1
            if not need[i]:
                continue
            if slots <= len(window):
                # A temporary row assignment. Commit only its current bit.
                columns = sorted(range(slots), key=loads.__getitem__, reverse=True)
                for s in columns[:need[i]]:
                    if loads[s] <= 0:
                        raise ValueError("too little visible load")
                    loads[s] -= 1
                    if s == 0:
                        action[i] = 1
            elif need[i] == slots:
                action[i] = 1
                loads[0] -= 1
            else:
                optional.append(i)
        if self._curtail:
            loads[0] = min(loads[0], len(optional))
        if not 0 <= loads[0] <= len(optional):
            raise ValueError("impossible current command")
        # Stable sort retains the earlier deadline on a tie.
        optional.sort(key=need.__getitem__, reverse=True)
        for i in optional[:loads[0]]:
            action[i] = 1

        self._left = tuple(a-x for a, x in zip(need, action))
        self._promised = window[1:]
        if self._due and self._due[0][0] == t:
            self._due.popleft()
        self._time += 1
        return tuple(action)


def obstruction(jobs, *, by=None):
    """Two witnesses (tight slot set, feasible rows), or None if none needed.

    By default certify the minimum fixed lead. With by=t, certify the last
    future slot that must be visible by decision t, if any.
    All slot sets are one-based. Each row lists its charging slots.
    """
    rows = _fleet(jobs)
    if by is None:
        event = max(_events(rows), key=lambda e: e[1]-e[0], default=None)
    else:
        if type(by) is not int or not 1 <= by <= max(d for d, _ in rows):
            raise ValueError("decision slot outside horizon")
        event = max((e for e in _events(rows) if e[0] <= by < e[1]), default=None)
    if event is None:
        return None
    return _witness(rows, event)


def _witness(rows, event):
    """Construct the two schedules for any positive pair in this fleet."""
    k, d, early, late = event
    a = rows[early][1]
    end, b = rows[late]
    h = min(a, b-1)
    j = min(end-d-2, max(0, b-a-1))
    u = set(range(k+1, k+h))
    hidden = (set(range(d, d+j+1)), set(range(d+1, d+j+3)))
    cuts = [frozenset(u | v) for v in hidden]
    schedules = [[], []]
    for i, (deadline, demand) in enumerate(rows):
        allowed = set(range(1, deadline+1))
        size = max(len(v & allowed) for v in hidden)
        for side, v in enumerate(hidden):
            if i == early:
                chosen = u | set(range(1, a-h+1)) | {d if side == 0 else k}
            elif i == late:
                chosen = u | v | set(range(1, b-h-j))
                if side == 0:
                    chosen.add(k)
            else:
                # Fill an equal number of hidden positions on each side,
                # preferring the tight set, before using the initial k slots.
                tail = sorted(x for x in allowed if x >= d)
                tail.sort(key=lambda x: x not in v)
                order = sorted(u & allowed) + tail[:size]
                order += sorted(allowed.difference(order))
                chosen = order[:demand]
            schedules[side].append(frozenset(chosen))
    return tuple((cut, tuple(plan)) for cut, plan in zip(cuts, schedules))


def _groups(jobs):
    """Nonempty groups of identical unit-rate jobs for each physical car."""
    groups = []
    for i, (d, energy, cap) in enumerate(jobs):
        if (any(type(v) is not int for v in (d, energy, cap)) or
                d < 1 or cap < 1 or not 1 <= energy <= cap*d):
            raise ValueError("expected (deadline, energy, cap) with 1 <= energy <= cap*deadline")
        q, r = divmod(energy, cap)
        if r:
            groups.append((i, (d, q+1), r))
        if q:
            groups.append((i, (d, q), cap-r))
    if not groups:
        raise ValueError("expected a nonempty fleet")
    return groups


def rate_requirements(jobs):
    """Notice for (deadline, kWh, integer kW cap), allowing every level 0..cap."""
    # Pair constraints ignore multiplicity. Avoid expanding large caps.
    return requirements(row for _, row, _ in _groups(jobs))


def dispatch_rates(jobs, supply, *, curtail=False, adaptive=False):
    """Yield (last slot read, tuple of car powers) at each one-based decision.

    Jobs are (deadline, kWh, integer kW cap). Use a feasible stream of
    nonnegative integer commands or, with curtail=True, supply limits.
    Read only the least fixed calendar or use adaptive prefix queries.
    Dispatch explicitly expands min(energy, cap) unit rows per car.
    """
    groups = _groups(jobs)
    rows = [row for _, row, count in groups for _ in range(count)]
    controller = Dispatcher(rows, flexible=True, curtail=curtail)
    source = iter(supply)
    for t in range(1, max(rows)[0]+1):
        window = list(controller._promised)
        if not window:
            window.extend(islice(source, 1))
        if not window:
            raise ValueError("missing current command")
        if type(window[0]) is not int or window[0] < 0:
            raise ValueError("invalid current command")
        size = controller._adaptive_size(window[0]) if adaptive else controller.window_size
        window.extend(islice(source, size-len(window)))
        bits = iter(controller._step(window, size))
        power = [0]*(groups[-1][0]+1)
        for i, _, count in groups:
            power[i] += sum(islice(bits, count))
        yield t+size-1, tuple(power)
