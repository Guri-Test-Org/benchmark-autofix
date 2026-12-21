def _coverage(start, end, intervals):
    clipped = sorted((max(start, left), min(end, right)) for left, right in intervals)
    merged = []
    for left, right in clipped:
        if left >= right:
            continue
        if merged and left <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(right, merged[-1][1]))
        else:
            merged.append((left, right))
    return merged


def downtime(start, end, outages, maintenance):
    if start >= end:
        return 0

    outages = _coverage(start, end, outages)
    maintenance = _coverage(start, end, maintenance)
    result = sum(right - left for left, right in outages)

    # Subtract each intersection of the two disjoint coverage lists once.
    outage_index = maintenance_index = 0
    while outage_index < len(outages) and maintenance_index < len(maintenance):
        left, right = outages[outage_index]
        planned_left, planned_right = maintenance[maintenance_index]
        result -= max(0, min(right, planned_right) - max(left, planned_left))
        if right <= planned_right:
            outage_index += 1
        else:
            maintenance_index += 1
    return result
