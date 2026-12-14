def binary_search(sorted_items, target):
    """Search for a target in a sorted list using binary search."""

    low = 0
    high = len(sorted_items) - 1

    while low <= high:
        mid = (low + high) // 2

        if sorted_items[mid] == target:
            return mid

        elif sorted_items[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1

def merge_sort(items, key=None):
    """Sort items using stable merge sort."""

    if key is None:
        key = lambda x: x

    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2

    left = merge_sort(items[:mid], key=key)
    right = merge_sort(items[mid:], key=key)

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if key(right[j]) < key(left[i]):
            result.append(right[j])
            j += 1

        else:
            result.append(left[i])
            i += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result
def find_duplicates(ids):
    """Return IDs that appear more than once."""

    seen = set()
    repeated = set()

    for id in ids:
        if id in seen:
            repeated.add(id)
        else:
            seen.add(id)

    return sorted(repeated)
def top_k_heaviest(parcels, k):
    """Return the IDs of the k heaviest parcels."""

    if k <= 0:
        return []

    sorted_parcels = merge_sort(
        parcels,
        key=lambda p: (-p[1], p[0])
    )

    return [p[0] for p in sorted_parcels[:k]]


def find_duplicates(ids):
    """Return IDs that appear more than once."""

    seen = set()
    repeated = set()

    for id in ids:
        if id in seen:
            repeated.add(id)
        else:
            seen.add(id)

    return sorted(repeated)


def top_k_heaviest(parcels, k):
    """Return the IDs of the k heaviest parcels."""

    if k <= 0:
        return []

    sorted_parcels = merge_sort(
        parcels,
        key=lambda p: (-p[1], p[0])
    )

    return [p[0] for p in sorted_parcels[:k]]


def build_graph(rows):
    """TODO: one-line description."""
    raise NotImplementedError


def shortest_route(graph, start, end):
    """TODO: one-line description."""
    raise NotImplementedError
