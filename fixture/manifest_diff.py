from collections import defaultdict


def delta(local, remote):
    uploads = {p for p in local if p not in remote or local[p] != remote[p]}
    removed = set(remote) - set(local)

    added_by_metadata = defaultdict(list)
    for path in set(local) - set(remote):
        added_by_metadata[local[path]].append(path)

    removed_by_metadata = defaultdict(list)
    for path in removed:
        removed_by_metadata[remote[path]].append(path)

    moves = []
    for metadata, sources in removed_by_metadata.items():
        destinations = added_by_metadata.get(metadata, ())
        if len(sources) == len(destinations) == 1:
            source, = sources
            destination, = destinations
            removed.remove(source)
            uploads.remove(destination)
            moves.append((source, destination))
    return sorted(uploads), sorted(removed), sorted(moves)
