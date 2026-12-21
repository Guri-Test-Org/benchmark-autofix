def earliest(start, end, duration, capacity, units, bookings):
    if start >= end or start + duration > end:
        return None

    changes = {start: 0, end: 0}
    for begin, stop, count in bookings:
        begin = max(begin, start)
        stop = min(stop, end)
        if begin < stop:
            changes[begin] = changes.get(begin, 0) + count
            changes[stop] = changes.get(stop, 0) - count

    occupied = 0
    available_since = None
    for at, change in sorted(changes.items()):
        # Check the span up to, but excluding, this event before applying it.
        if available_since is not None and available_since + duration <= at:
            return available_since
        occupied += change
        if occupied + units > capacity:
            available_since = None
        elif available_since is None and at < end:
            available_since = at
    return None
