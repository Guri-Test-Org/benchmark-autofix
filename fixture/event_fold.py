def project(changes):
    cache = {}
    versions = {}
    history = {}
    for key, version, data in changes:
        revisions = history.setdefault(key, [])
        for previous_version, previous_data in revisions:
            if version == previous_version:
                if data != previous_data:
                    raise ValueError("conflicting data for key and version")
                break
        else:
            revisions.append((version, data))

        if key in versions and version < versions[key]:
            continue
        versions[key] = version
        if data is None:
            cache.pop(key, None)
        else:
            cache[key] = data
    return cache
