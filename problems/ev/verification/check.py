"""Check two feasible continuations as a lower bound, without the pair formula."""


def commands(jobs, plan):
    if len(jobs) != len(plan):
        raise ValueError("wrong number of cars")
    totals = [0] * max(d for d, _ in jobs)
    for (deadline, demand), slots in zip(jobs, plan):
        if len(set(slots)) != demand or len(slots) != demand:
            raise ValueError("wrong energy or duplicate charge")
        for t in slots:
            if type(t) is not int or not 1 <= t <= deadline:
                raise ValueError("charge outside availability")
            totals[t-1] += 1
    return tuple(totals)


def conflict(jobs, witness):
    """Find a prefix length k requiring disclosure through slot d by then."""
    first, second = witness
    profiles = []
    cuts = []
    for cut, plan in (first, second):
        profile = commands(jobs, plan)
        if len(cut) != len(set(cut)) or any(
                type(t) is not int or not 1 <= t <= len(profile) for t in cut):
            raise ValueError("invalid cut")
        capacities = [min(a, sum(t <= d for t in cut)) for d, a in jobs]
        if sum(capacities) != sum(profile[t-1] for t in cut):
            raise ValueError("cut not saturated")
        profiles.append(profile)
        cuts.append(capacities)

    # Through k the choices must agree if k + lead < first difference.
    diff = next((s for s, (p, q) in enumerate(zip(*profiles), 1) if p != q), None)
    if diff is None:
        raise ValueError("no divergence")
    limit = min(diff-1, *(min(cut, default=diff)-1 for cut, _ in witness))
    for k in range(1, limit+1):
        cap = sum(min(k, d, a-max(x, y))
                  for (d, a), x, y in zip(jobs, *cuts))
        if sum(profiles[0][:k]) > cap:
            return k, diff
    raise ValueError("no conflicting prefix certified")


def lower_bound(jobs, witness):
    """Derive a fixed preview bound from a certified disclosure requirement."""
    k, d = conflict(jobs, witness)
    return d-k
