"""Closed inverse cases in inverse.md. Jobs use (deadline, demand)."""


def _two(first, last, horizon):
    k, d = first
    later, end = last
    s, t = d-k, end-later
    if t <= s:
        return ((d, s-t+1), (end, 1), (horizon, horizon-t-1))
    if later <= s+1:
        return ((d, s+2-later), (end, t), (horizon, horizon-2))
    return None


def _late_start(events, horizon):
    """Construct the nonincreasing case with clustered partners."""
    k, d = events[0]
    s = d-k
    # Slot d+1 can have its own lead. From d+2 on, all leads agree
    # except for a possible drop at the final deadline.
    start = 2 if events[1][1] == d+1 else 1
    leads = [end-t for t, end in events]
    common = leads[start] if start < len(events) else leads[-1]
    if (not s >= leads[1] >= common >= leads[-1] or
            any(x != common for x in leads[start:-1])):
        return None
    jobs = [(end, x-common+1 if end <= d+1 else 1)
            for (_, end), x in zip(events, leads)]
    if common == leads[-1]:
        jobs.append((horizon, horizon-common-1))
    else:
        last = events[-1][1]
        jobs.extend(((last+1, last-common), (last+2, last+1-leads[-1])))
        if horizon > last+2:
            jobs.append((horizon, horizon))
    return tuple(jobs)


def _boundary(events, horizon):
    """First decision equals its lead, k >= 2. See boundary.md."""
    k, d = events[0]
    t, end = events[1]
    if t == k+1 and end >= d+2 and all(h-j == 1 for j, h in events[2:]):
        # One separated interior row. Every subsequent lead is one.
        return (((d, 1), (end, end-k-1)) +
                tuple((h, 1) for _, h in events[2:]) + ((horizon, horizon-2),))

    tail = [(h, h-j) for j, h in events[1:] if h >= d+2]
    twos = [h for h, lead in tail if lead == 2]
    if (all(lead in (1, 2) for _, lead in tail)
            and all(lead == 2 for _, lead in tail[:len(twos)])
            and (not twos or (twos[-1]-twos[0] <= 1 and
                              (end != d+1 or twos[-1] == d+2)))):
        # Check the mixed case first. It can avoid two extra rows at a drop.
        return tuple((h, h-j) for j, h in events) + ((horizon, horizon-2),)
    return _late_start(events, horizon)


def minimum_fleet(events, horizon):
    """Return a minimum fleet, or None for a proved impossible list.

    Events must be the strictly increasing retained (decision, deadline)
    pairs. After removing a possible initial decision at 1, handle up to
    two entries, or any number starting with k >= d-k. Other cases raise
    NotImplementedError. The empty list still requires a nonempty fleet.
    """
    if type(horizon) is not int or horizon < 1:
        raise ValueError("expected a positive integer horizon")
    events = tuple((k, d) for k, d in events)
    prev_k = prev_d = 0
    for k, d in events:
        if (type(k) is not int or type(d) is not int or
                not prev_k < k < d <= horizon-2 or d <= prev_d):
            raise ValueError("expected increasing (k, d) with 1 <= k < d <= T-2")
        prev_k, prev_d = k, d
    if not events:
        return ((horizon, horizon),)
    k, d = events[0]
    if len(events) == 1:
        return ((d, 1), (horizon, horizon-(d-k)-1))
    if k == 1:
        suffix = minimum_fleet(events[1:], horizon)
        if suffix is None:
            return None
        # Any interior late partner of the final event will do.
        end, demand = next((h, b) for h, b in suffix
                           if h >= events[-1][1]+2 and 2 <= b <= h-2)
        return ((d, max(1, demand-(end-d)+1)),) + suffix
    if len(events) == 2:
        return _two(events[0], events[1], horizon)
    if k > d-k:
        return _late_start(events, horizon)
    if k == d-k:
        return _boundary(events, horizon)
    raise NotImplementedError("list outside the closed inverse cases")


def prepend_demand(event, later):
    """Find a demand giving exactly the requested minimum index at a new deadline.

    All supplied jobs must end strictly later. Return None if impossible.
    To prepend a retained entry its index must also precede the suffix indices.
    """
    k, d = event
    if type(k) is not int or type(d) is not int or not 1 <= k < d:
        raise ValueError("expected 1 <= k < d")
    intervals = []
    for h, b in later:
        if type(h) is not int or type(b) is not int or h <= d or not 1 <= b <= h:
            raise ValueError("expected valid jobs with later deadlines")
        if h >= d+2 and 2 <= b <= h-2:
            # K < k, except that for k=1 we instead collect K = 1.
            threshold = max(k, 2)
            intervals.append((max(1, d+3-threshold-(h-b)), min(d-1, b+threshold-3)))
    if not intervals:
        return None
    if k == 1:
        return intervals[0][0]
    x = 1
    for left, right in sorted(intervals):
        if left > x:
            # Pick a safe integer adjacent to a forbidden one.
            return left-1
        x = max(x, right+1)
    return x if x < d else None


def _exchanges(rows, events):
    """Try replacing one of three disjoint pairs. See exchange.md."""
    pairs = [(rows[i], rows[j]) for _, _, i, j in events[1:]]
    for index, (k, d, _, _) in enumerate(events[1:-1]):
        kept = tuple(job for p, pair in enumerate(pairs) if p != index for job in pair)
        for h, b in kept:
            if h < d+2 or not 2 <= b <= h-2:
                continue
            # Equality in either the demand or idle term of the pair index.
            for x in (b+k-2, d-(h-b+k-2)):
                if 1 <= x < d:
                    yield ((d, x),) + kept


def _compress_five(rows, events, horizon):
    if __package__:
        from .preview import requirements
    else:
        from preview import requirements

    target = tuple((k, d) for k, d, _, _ in events)
    for suffix in _exchanges(rows, events):
        x = prepend_demand(target[0], suffix)
        if x is None:
            continue
        result = ((target[0][1], x),) + suffix
        if requirements(result) == target:
            if max(result)[0] < horizon:
                result += ((horizon, horizon),)
            return result
    raise ArithmeticError("no valid five-entry exchange")


def compress(jobs):
    """Preserve the exact horizon and notice requirements, allowing new demands.

    This does not preserve the feasible command set or minimize fleet size.
    """
    if __package__:
        from .preview import _events, _fleet
    else:
        from preview import _events, _fleet

    rows = _fleet(jobs)
    horizon = max(d for d, _ in rows)
    events = tuple(_events(rows))
    if len(events) <= 2:
        return minimum_fleet([(k, d) for k, d, _, _ in events], horizon)

    prefix = 2 if events[1][1] == events[0][1]+1 else 1
    if len(events) == 5 and events[0][0] == 1:
        prefix = 2  # Slot 1 can always be restored after the second entry.
    indices = {i for _, _, a, b in events[prefix:] for i in (a, b)}
    if len(events) == 5 and len(indices) == 8:
        reduced = _compress_five(rows, events, horizon)
        return reduced if len(reduced) < len(rows) else rows
    suffix = [rows[i] for i in sorted(indices)]
    if max(d for d, _ in suffix) < horizon:
        suffix.append((horizon, horizon))
    result = []
    for k, d, _, _ in reversed(events[:prefix]):
        demand = prepend_demand((k, d), result+suffix)
        if demand is None:
            raise ArithmeticError("lost a feasible first demand")
        result.insert(0, (d, demand))
    reduced = tuple(result+suffix)
    return reduced if len(reduced) < len(rows) else rows
