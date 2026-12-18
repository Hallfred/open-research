"""Exact common-prefix checker using labeled search and bipartite max flow."""
from collections import deque
from itertools import combinations


def _feasible_suffix(jobs, profile, start, used):
    remaining = [demand - count for (_, demand), count in zip(jobs, used)]
    slots = [(t, profile[t]) for t in range(start, len(profile))
             if profile[t]]
    total = sum(remaining)
    if sum(amount for _, amount in slots) != total:
        return False
    if any(count < 0 or count > max(0, deadline - start)
           for (deadline, _), count in zip(jobs, remaining)):
        return False
    if not total:
        return True

    source = 0
    slot_start = 1
    job_start = slot_start + len(slots)
    sink = job_start + len(jobs)
    graph = [[] for _ in range(sink + 1)]
    residual = [[0] * len(graph) for _ in graph]

    def add_edge(left, right, capacity):
        graph[left].append(right)
        graph[right].append(left)
        residual[left][right] += capacity

    for offset, (t, amount) in enumerate(slots):
        node = slot_start + offset
        add_edge(source, node, amount)
        for i, (deadline, _) in enumerate(jobs):
            if t < deadline:
                add_edge(node, job_start + i, 1)
    for i, amount in enumerate(remaining):
        add_edge(job_start + i, sink, amount)

    flow = 0
    while flow < total:
        parent = [-1] * len(graph)
        parent[source] = source
        queue = deque([source])
        while queue and parent[sink] == -1:
            node = queue.popleft()
            for other in graph[node]:
                if parent[other] == -1 and residual[node][other] > 0:
                    parent[other] = node
                    queue.append(other)
        if parent[sink] == -1:
            return False
        amount = total - flow
        node = sink
        while node != source:
            previous = parent[node]
            amount = min(amount, residual[previous][node])
            node = previous
        node = sink
        while node != source:
            previous = parent[node]
            residual[previous][node] -= amount
            residual[node][previous] += amount
            node = previous
        flow += amount
    return True


def common_prefix_allocation(jobs, first, second, length):
    """Return row bitmasks for a common labeled prefix, or None.

    The suffix of each profile is checked independently by an integral
    bipartite flow; no preview formula or production dispatcher is used.
    """
    jobs = tuple(jobs)
    if not jobs or any(
            type(deadline) is not int or type(demand) is not int or
            not 1 <= demand <= deadline
            for deadline, demand in jobs):
        raise ValueError("invalid jobs")
    horizon = max(deadline for deadline, _ in jobs)
    profiles = (tuple(first), tuple(second))
    if (type(length) is not int or not 0 <= length <= horizon or
            any(len(profile) != horizon for profile in profiles) or
            any(type(value) is not int or value < 0 or value > len(jobs)
                for profile in profiles for value in profile)):
        raise ValueError("invalid profiles or prefix length")
    if profiles[0][:length] != profiles[1][:length]:
        return None

    used = [0] * len(jobs)
    masks = [0] * len(jobs)
    failed = set()
    feasible = {}

    def suffixes_feasible():
        counts = tuple(used)
        if counts not in feasible:
            feasible[counts] = all(
                _feasible_suffix(jobs, profile, length, counts)
                for profile in profiles
            )
        return feasible[counts]

    def search(t):
        state = (t, tuple(used))
        if state in failed:
            return None
        if t == length:
            if suffixes_feasible():
                return tuple(masks)
            failed.add(state)
            return None

        need = profiles[0][t]
        eligible = [i for i, (deadline, demand) in enumerate(jobs)
                    if t < deadline and used[i] < demand]
        if need > len(eligible):
            failed.add(state)
            return None
        for selected in combinations(eligible, need):
            for i in selected:
                used[i] += 1
                masks[i] |= 1 << t
            result = search(t + 1)
            if result is not None:
                return result
            for i in selected:
                used[i] -= 1
                masks[i] ^= 1 << t
        failed.add(state)
        return None

    return search(0)
