def waves(graph, targets):
    pending = set(targets)
    to_visit = list(pending)
    while to_visit:
        for dependency in graph[to_visit.pop()]:
            if dependency not in pending:
                pending.add(dependency)
                to_visit.append(dependency)

    result = []
    while pending:
        ready = sorted(s for s in pending if not (set(graph[s]) & pending))
        if not ready:
            raise ValueError("cyclic dependency")
        result.append(ready)
        pending.difference_update(ready)
    return result
