import random
import time
from algorithms import binary_search
# AI-assisted: Used Claude's guidance to implement benchmarking of list, binary search and set lookups.

for n in [1000, 10000, 100000, 1000000]:

    numbers = list(range(n))
    number_set = set(numbers)

    targets = [random.randrange(n) for _ in range(500)]

    # List search
    start = time.perf_counter()

    for t in targets:
        t in numbers

    list_time = time.perf_counter() - start

    # Binary search
    start = time.perf_counter()

    for t in targets:
        binary_search(numbers, t)

    binary_time = time.perf_counter() - start

    # Set search
    start = time.perf_counter()

    for t in targets:
        t in number_set

    set_time = time.perf_counter() - start

    print(n, list_time, binary_time, set_time)