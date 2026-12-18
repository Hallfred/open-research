"""Binary charging with common availability from slot one. See proof.md."""
from itertools import combinations


def _fleet(jobs):
    rows = tuple((d, a) for d, a in jobs)
    if not rows or any(type(d) is not int or type(a) is not int or
                       not 1 <= a <= d for d, a in rows):
        raise ValueError("expected nonempty (last slot, required hours) pairs")
    return rows


def _critical(rows):
    """Return the maximum preview and a pair attaining it, early index first."""
    best, pair = 0, None
    for i, j in combinations(range(len(rows)), 2):
        if rows[i][0] > rows[j][0]:
            i, j = j, i
        d, a = rows[i]
        end, b = rows[j]
        r = end - d
        if r < 2 or a == d or b < 2 or b > end-2:
            continue
        lead = d - 1 - max(0, a-b+1, b-a-r+1)
        if lead > best:
            best, pair = lead, (i, j)
    return best, pair


def minimum_preview(jobs):
    """Number of future hourly commands needed in addition to the current one."""
    return _critical(_fleet(jobs))[0]


class Dispatcher:
    """Call step once per slot, with the current command and exact preview.

    The guarantee assumes an offline-feasible profile. Local input checks
    cannot determine the feasibility of unseen commands.
    """
    def __init__(self, jobs):
        rows = _fleet(jobs)
        self.lead = _critical(rows)[0]
        self._deadlines, self._left = zip(*rows)
        self._order = sorted(range(len(rows)), key=self._deadlines.__getitem__)
        self._end = max(self._deadlines)
        self._time = 1
        self._promised = ()

    def step(self, window):
        """Return one 0/1 action per car in original input order."""
        t, d, need = self._time, self._deadlines, self._left
        if t > self._end:
            raise ValueError("past the last slot")
        window = tuple(window)
        if len(window) != min(1+self.lead, self._end-t+1):
            raise ValueError("wrong preview length")
        if any(type(p) is not int or not 0 <= p <= len(need) for p in window):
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
        if not 0 <= loads[0] <= len(optional):
            raise ValueError("impossible current command")
        # Stable sort retains the earlier deadline on a tie.
        optional.sort(key=need.__getitem__, reverse=True)
        for i in optional[:loads[0]]:
            action[i] = 1

        self._left = tuple(a-x for a, x in zip(need, action))
        self._promised = window[1:]
        self._time += 1
        return tuple(action)


def obstruction(jobs):
    """Two witnesses (tight slot set, feasible rows), or None for zero lead.

    All slot sets are one-based. Each row lists its charging slots.
    """
    rows = _fleet(jobs)
    lead, pair = _critical(rows)
    if not lead:
        return None
    early, late = pair
    d, a = rows[early]
    end, b = rows[late]
    k = d-lead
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
