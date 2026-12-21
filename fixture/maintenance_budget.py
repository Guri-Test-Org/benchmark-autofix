def downtime(start, end, outages, maintenance):
    """Return the time in the window with an outage and no planned maintenance."""
    events = []
    for intervals, outage_delta, maintenance_delta in (
        (outages, 1, 0),
        (maintenance, 0, 1),
    ):
        for a, b in intervals:
            left = max(a, start)
            right = min(b, end)
            if left < right:
                events.append((left, outage_delta, maintenance_delta))
                events.append((right, -outage_delta, -maintenance_delta))

    result = 0
    previous = start
    active_outages = active_maintenance = 0
    for point, outage_delta, maintenance_delta in sorted(events):
        if active_outages and not active_maintenance:
            result += point - previous
        active_outages += outage_delta
        active_maintenance += maintenance_delta
        previous = point
    return result
