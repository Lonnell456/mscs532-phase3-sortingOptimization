"""
merge_sort_module.py

Optimized Merge Sort implementation for Deliverable 3.
Uses a reusable temporary buffer to reduce allocations and improve scaling.
"""

from typing import Sequence, List, TypeVar

T = TypeVar("T")


def merge_sort(data: Sequence[T]) -> List[T]:
    """
    Top-down Merge Sort that returns a new sorted list.

    Time complexity: O(n log n)
    Space complexity: O(n) for the temporary buffer.
    """
    arr = list(data)
    n = len(arr)
    if n <= 1:
        return arr

    temp: List[T] = [arr[0]] * n  # allocate once

    def sort(lo: int, hi: int) -> None:
        if hi - lo <= 1:
            return
        mid = (lo + hi) // 2
        sort(lo, mid)
        sort(mid, hi)

        # merge arr[lo:mid] and arr[mid:hi] into temp
        i, j, k = lo, mid, lo
        while i < mid and j < hi:
            if arr[i] <= arr[j]:
                temp[k] = arr[i]
                i += 1
            else:
                temp[k] = arr[j]
                j += 1
            k += 1
        while i < mid:
            temp[k] = arr[i]
            i += 1
            k += 1
        while j < hi:
            temp[k] = arr[j]
            j += 1
            k += 1

        # copy merged slice back into arr
        for k in range(lo, hi):
            arr[k] = temp[k]

    sort(0, n)
    return arr


def _self_test() -> None:
    print("Running Merge Sort self-test...")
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
        result = merge_sort(t)
        assert result == sorted(t), f"Merge Sort failed on {t}"
    print("Merge Sort self-test passed.")


if __name__ == "__main__":
    _self_test()
