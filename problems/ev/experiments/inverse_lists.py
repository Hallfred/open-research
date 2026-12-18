"""Targeted inverse search for fleets realizing retained requirement lists.

Jobs are represented by (deadline, idle slots). This exploratory tool
enumerates witness-pair options and prunes partial unions as soon as any
pair creates a requirement not implied by the target list. It is not part
of fixed verification.

The search is complete: every retained target entry has a two-job
witness, and the union of those witnesses plus an inert horizon job
contains every event the reduced fleet can produce. The independent
demand-coordinate explorer is used for small-domain cross-checks.
"""
from itertools import combinations_with_replacement


def pair_requirement(first, second):
    """Return a positive pair event (k,d), using idle-slot coordinates."""
    d, u = first
    h, v = second
    if d > h:
        d, u, h, v = h, v, d, u
    gap = h - d
    if gap < 2 or not 1 <= u <= d - 1 or not 2 <= v <= h - 2:
        return None
    k = 1 + max(0, u + 1 - v, v - u - gap + 1)
    return (k, d) if k < d else None


def pair_events(jobs):
    events = []
    for first, second in combinations_with_replacement(jobs, 2):
        if first[0] != second[0]:
            event = pair_requirement(first, second)
            if event is not None:
                events.append(event)
    return events


def retained(jobs):
    result = []
    last_deadline = 0
    for k, d in sorted(set(pair_events(jobs)), key=lambda event: (event[0], -event[1])):
        if d > last_deadline:
            result.append((k, d))
            last_deadline = d
    return tuple(result)


def witness_options(requirement, horizon):
    """All two-job witnesses for one exact requirement, in idle coordinates."""
    k, d = requirement
    options = set()
    for h in range(d + 2, horizon + 1):
        gap = h - d
        for u in range(1, d):
            if k == 1:
                idle_values = range(max(2, u + 1), min(h - 2, u + gap - 1) + 1)
            else:
                idle_values = {
                    u + 2 - k,
                    u + gap + k - 2,
                }
            for v in idle_values:
                if 2 <= v <= h - 2 and pair_requirement((d, u), (h, v)) == requirement:
                    options.add(tuple(sorted(((d, u), (h, v)))))
    return tuple(sorted(options))


def _dominated(event, target):
    k, d = event
    return any(required_k <= k and required_d >= d
               for required_k, required_d in target)


def _compatible(jobs, target):
    return all(_dominated(event, target) for event in pair_events(jobs))


def realize(requirements, horizon, *, max_jobs=None):
    """Find a smallest fleet realizing requirements at the given horizon.

    Returns (fleet_size, jobs) where each job is (deadline, idle slots);
    a full job at the horizon is added when needed. Returns None if no
    realization is found within max_jobs.
    """
    target = tuple(requirements)
    if not target:
        if max_jobs is not None and max_jobs < 1:
            return None
        return 1, ((horizon, 0),)
    if (type(horizon) is not int or horizon < 1 or
            any(type(k) is not int or type(d) is not int or
                not 1 <= k < d <= horizon - 2
                for k, d in target) or
            any(k1 >= k2 or d1 >= d2
                for (k1, d1), (k2, d2) in zip(target, target[1:]))):
        return None

    choices = [(req, witness_options(req, horizon)) for req in target]
    if any(not options for _, options in choices):
        return None
    choices.sort(key=lambda item: len(item[1]))
    best = None
    seen = set()

    def search(index, jobs):
        nonlocal best
        if max_jobs is not None and len(jobs) > max_jobs:
            return
        if best is not None and len(jobs) >= best[0]:
            return
        state = index, tuple(sorted(jobs))
        if state in seen:
            return
        seen.add(state)
        if index == len(choices):
            fleet = set(jobs)
            if not any(deadline == horizon for deadline, _ in fleet):
                fleet.add((horizon, 0))
            ordered = tuple(sorted(fleet))
            if ((max_jobs is None or len(ordered) <= max_jobs) and
                    retained(ordered) == target):
                best = len(ordered), ordered
            return
        _, options = choices[index]
        for option in options:
            combined = jobs.union(option)
            if not _compatible(combined, target):
                continue
            search(index + 1, combined)

    search(0, frozenset())
    return best


def abstract_lists(horizon, max_length):
    pairs = [
        (k, d)
        for d in range(2, horizon - 1)
        for k in range(1, d)
    ]
    result = {()}

    def extend(start, prefix):
        if prefix:
            result.add(tuple(prefix))
        if len(prefix) == max_length:
            return
        for index in range(start, len(pairs)):
            pair = pairs[index]
            if not prefix or (
                    pair[0] > prefix[-1][0] and
                    pair[1] > prefix[-1][1]):
                extend(index + 1, prefix + [pair])

    extend(0, [])
    return result


def exhaustive_lists(horizon, max_jobs):
    """Enumerate all retained lists for comparison with the inverse search."""
    types = [
        (deadline, idle)
        for deadline in range(1, horizon + 1)
        for idle in range(deadline)
    ]
    result = set()
    for count in range(1, max_jobs + 1):
        for jobs in combinations_with_replacement(types, count):
            if jobs[-1][0] == horizon:
                result.add(retained(jobs))
    return result


def compare_with_exhaustive(horizon, max_jobs):
    """Check inverse-solver feasibility against exhaustive small fleets."""
    expected = exhaustive_lists(horizon, max_jobs)
    candidates = abstract_lists(
        horizon, min(max_jobs - 1, max(0, horizon - 3))
    )
    for target in candidates:
        answer = realize(target, horizon, max_jobs=max_jobs)
        predicted = answer is not None
        if predicted != (target in expected):
            raise AssertionError(
                (horizon, max_jobs, target, answer, target in expected)
            )
    return len(expected), len(candidates)


def find_q_plus_one_counterexamples(horizon, count):
    """Return realizable length-count lists whose minimum exceeds count+1."""
    counterexamples = []
    for target in abstract_lists(horizon, count):
        if len(target) != count:
            continue
        answer = realize(target, horizon)
        if answer is not None and answer[0] > count + 1:
            counterexamples.append((target, answer))
    return counterexamples


def main():
    for horizon in range(4, 9):
        fleets, candidates = compare_with_exhaustive(horizon, 4)
        print(
            f"T={horizon}: inverse/exhaustive agree on "
            f"{candidates} candidate lists ({fleets} realized)"
        )

    for horizon, max_jobs in ((9, 4), (10, 3)):
        fleets, candidates = compare_with_exhaustive(horizon, max_jobs)
        print(
            f"T={horizon}: inverse/exhaustive agree on "
            f"{candidates} candidate lists ({fleets} realized), "
            f"up to {max_jobs} jobs"
        )

    counterexample = ((3, 5), (5, 7), (7, 8))
    minimum = realize(counterexample, 10)
    if minimum is None or minimum[0] != 5:
        raise AssertionError((counterexample, minimum))
    print(f"T=10: five-job witness for {counterexample}: {minimum[1]}")


if __name__ == "__main__":
    main()
