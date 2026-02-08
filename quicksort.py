"""
quicksort.py
Randomized Quicksort vs Deterministic Quicksort (first-element pivot)

CORRECTIONS:
- Uses 3-way partitioning (Dutch National Flag) to handle repeated elements efficiently.
- Removes recursion (iterative with explicit stack) to avoid RecursionError on worst-case inputs.
- Randomized pivot chosen uniformly at random from subarray.
- Deterministic pivot is first element of subarray.
"""

from __future__ import annotations
import random
from typing import List, Any, Optional, Tuple


def _three_way_partition(a: List[Any], lo: int, hi: int, pivot_value: Any) -> Tuple[int, int]:
    """
    Partition a[lo:hi+1] into:
      a[lo:lt] < pivot
      a[lt:gt+1] == pivot
      a[gt+1:hi+1] > pivot
    Returns (lt, gt).
    """
    lt = lo
    i = lo
    gt = hi
    while i <= gt:
        if a[i] < pivot_value:
            a[lt], a[i] = a[i], a[lt]
            lt += 1
            i += 1
        elif a[i] > pivot_value:
            a[i], a[gt] = a[gt], a[i]
            gt -= 1
        else:
            i += 1
    return lt, gt


def randomized_quicksort_inplace(a: List[Any], seed: Optional[int] = None) -> None:
    """Iterative randomized quicksort (uniform random pivot per subarray)."""
    if a is None or len(a) <= 1:
        return

    rng = random.Random(seed)
    stack = [(0, len(a) - 1)]

    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue

        pivot_index = rng.randint(lo, hi)
        pivot_value = a[pivot_index]
        lt, gt = _three_way_partition(a, lo, hi, pivot_value)

        # Push larger range first to keep stack smaller on average
        left = (lo, lt - 1)
        right = (gt + 1, hi)

        left_size = left[1] - left[0]
        right_size = right[1] - right[0]

        if left_size > right_size:
            if left[0] < left[1]:
                stack.append(left)
            if right[0] < right[1]:
                stack.append(right)
        else:
            if right[0] < right[1]:
                stack.append(right)
            if left[0] < left[1]:
                stack.append(left)


def deterministic_quicksort_inplace(a: List[Any]) -> None:
    """Iterative deterministic quicksort using FIRST element pivot."""
    if a is None or len(a) <= 1:
        return

    stack = [(0, len(a) - 1)]

    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue

        pivot_value = a[lo]  # first element pivot
        lt, gt = _three_way_partition(a, lo, hi, pivot_value)

        left = (lo, lt - 1)
        right = (gt + 1, hi)

        left_size = left[1] - left[0]
        right_size = right[1] - right[0]

        if left_size > right_size:
            if left[0] < left[1]:
                stack.append(left)
            if right[0] < right[1]:
                stack.append(right)
        else:
            if right[0] < right[1]:
                stack.append(right)
            if left[0] < left[1]:
                stack.append(left)


def is_sorted(a: List[Any]) -> bool:
    return all(a[i] <= a[i + 1] for i in range(len(a) - 1))


if __name__ == "__main__":
    print("=== QUICKSORT OUTPUT TEST (ITERATIVE) ===")

    data = [5, 3, 8, 1, 2, 7, 4, 4, 4, 2, 2]
    print("Original:", data)

    r = data.copy()
    randomized_quicksort_inplace(r, seed=123)
    print("Randomized sorted:", r, "| sorted?", is_sorted(r))

    d = data.copy()
    deterministic_quicksort_inplace(d)
    print("Deterministic sorted:", d, "| sorted?", is_sorted(d))
