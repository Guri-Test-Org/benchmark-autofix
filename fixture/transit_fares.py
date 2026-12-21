from collections import defaultdict


def fares(rows, cap):
    paid = defaultdict(int)
    daily = {}
    for rider, minute, fare in rows:
        key = (rider, minute // 1440)
        last_charge, spent = daily.get(key, (None, 0))
        if last_charge is None or minute - last_charge >= 60:
            capped = min(cap, spent + fare)
            paid[rider] += capped - spent
            daily[key] = (minute, capped)
    return dict(paid)
