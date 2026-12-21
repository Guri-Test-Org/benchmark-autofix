def owner(shifts, hour, excluded):
    eligible = []
    for name, start, end, priority in shifts:
        if name in excluded:
            continue
        if start <= hour < end or (start > end and (hour >= start or hour < end)):
            eligible.append((priority, name))
    if not eligible:
        return None
    highest_priority = max(priority for priority, _ in eligible)
    return min(name for priority, name in eligible if priority == highest_priority)
