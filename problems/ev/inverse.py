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
    """The first decision exceeds its lead. All subsequent leads are rigid."""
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


def minimum_fleet(events, horizon):
    """Return a minimum fleet, or None for a proved impossible list.

    Events must be the strictly increasing retained (decision, deadline)
    pairs. After removing a possible initial decision at 1, handle up to
    two entries, or any number starting with k > d-k. Other cases raise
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
    raise NotImplementedError("list outside the closed inverse cases")
