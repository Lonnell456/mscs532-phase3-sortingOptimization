"""
randomized_quicksort_module.py

Iterative Randomized Quick Sort with an explicit stack (Deliverable 3).
Designed to avoid deep recursion and scale to larger arrays.
"""

from typing import Sequence, List, TypeVar
import random

T = TypeVar("T")


def _partition(arr: List[T], low: int, high: int) -> int:
    """Partition the array around arr[high] as pivot."""
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def randomized_quick_sort(data: Sequence[T]) -> List[T]:
    """
    Iterative Randomized Quick Sort.

    Time complexity: O(n log n) average, O(n^2) worst case.
    Space complexity: O(log n) for the explicit stack in typical cases.
    """
    arr = list(data)
    n = len(arr)
    if n <= 1:
        return arr

    stack: List[tuple[int, int]] = [(0, n - 1)]

    while stack:
        low, high = stack.pop()
        if low >= high:
            continue

        # Random pivot selection
        pivot_index = random.randint(low, high)
        arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
        p = _partition(arr, low, high)

        left_size = p - 1 - low
        right_size = high - (p + 1)

        # Always push the larger partition first, then the smaller
        # so the stack depth stays closer to O(log n).
        if left_size > 0 and right_size > 0:
            if left_size < right_size:
                stack.append((p + 1, high))
                stack.append((low, p - 1))
            else:
                stack.append((low, p - 1))
                stack.append((p + 1, high))
        elif left_size > 0:
            stack.append((low, p - 1))
        elif right_size > 0:
            stack.append((p + 1, high))

    return arr


def _self_test() -> None:
    print("Running Randomized Quick Sort self-test...")
    tests = [
        [],
        [1],
        [3, 2, 1],
        [5, 5, 5],
        [10, -1, 3, 3, 7, 0],
        list(range(10)),
        list(range(10))[::-1],
    ]
    for t in tests:
        result = randomized_quick_sort(t)
        assert result == sorted(t), f"Randomized Quick Sort failed on {t}"
    print("Randomized Quick Sort self-test passed.")


if __name__ == "__main__":
    _self_test()
