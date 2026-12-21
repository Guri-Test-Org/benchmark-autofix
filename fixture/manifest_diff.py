from collections import defaultdict


def delta(local, remote):
    added = set(local) - set(remote)
    removed = set(remote) - set(local)
    uploads = added | {p for p in local.keys() & remote.keys() if local[p] != remote[p]}
    moves = []
    added_by_metadata = defaultdict(list)
    removed_by_metadata = defaultdict(list)
    for path in added:
        added_by_metadata[local[path]].append(path)
    for path in removed:
        removed_by_metadata[remote[path]].append(path)

    for metadata, destinations in added_by_metadata.items():
        sources = removed_by_metadata.get(metadata, ())
        if len(destinations) == len(sources) == 1:
            source, path = sources[0], destinations[0]
            removed.remove(source)
            uploads.remove(path)
            moves.append((source, path))
    return sorted(uploads), sorted(removed), sorted(moves)
