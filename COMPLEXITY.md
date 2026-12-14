# Complexity

| Function | Time | Space | Reason |
|---|---|---|---|
| binary_search | O(log n) | O(1) | Checks the middle element and eliminates half the remaining elements each time. Uses only low, high and mid variables. |
| merge_sort | O(n log n) | O(n) | Divides the list into halves and merges them. Uses extra lists to store sorted elements. |
| find_duplicates | O(n) | O(n) | Checks each ID once using sets to track seen and repeated IDs. |
| top_k_heaviest | O(n log n) | O(n) | Sorts all parcels using merge sort and creates a result list for the top k IDs. |
| shortest_route | O((V + E) log V + E × V) | O(E × V) | Uses Dijkstra's algorithm with a priority queue. The expression path + [neighbour] copies the current route each time, which adds extra time and memory. |