import heapq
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
    """Build a two-way graph of towns and road distances."""

    graph = {}

    for town_a, town_b, km in rows:

        if town_a not in graph:
            graph[town_a] = {}

        if town_b not in graph:
            graph[town_b] = {}

        graph[town_a][town_b] = km
        graph[town_b][town_a] = km

    return graph


def shortest_route(graph, start, end):
    """Find the shortest route between two towns using Dijkstra's algorithm."""

    # Part 1: Check special cases
    if start not in graph:
        raise ValueError(f"Unknown town: {start}")

    if end not in graph:
        raise ValueError(f"Unknown town: {end}")

    if start == end:
        return (0, [start])

    # Part 2: Search
    queue = [(0, start, [start])]
    visited = set()

    while queue:
        km, town, path = heapq.heappop(queue)

        if town == end:
            return (km, path)

        if town in visited:
            continue

        visited.add(town)

        for neighbour, distance in graph[town].items():
            if neighbour not in visited:
                heapq.heappush(
                    queue,
                    (km + distance, neighbour, path + [neighbour])
                )

    # Part 3: No route found
    return (None, [])