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
    """TODO: one-line description."""
    raise NotImplementedError


def find_duplicates(ids):
    """TODO: one-line description."""
    raise NotImplementedError


def top_k_heaviest(parcels, k):
    """TODO: one-line description."""
    raise NotImplementedError


def build_graph(rows):
    """TODO: one-line description."""
    raise NotImplementedError


def shortest_route(graph, start, end):
    """TODO: one-line description."""
    raise NotImplementedError
