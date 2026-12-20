"""Day 20: heap sort.

Sort a list by first building a max-heap, then repeatedly moving the
largest element (the root) to the end of the unsorted region.
"""


def _sift_down(values, start, end):
    """Restore the max-heap property below index ``start``.

    Only indices in ``[start, end)`` are considered part of the heap.
    """
    root = start
    while True:
        left = 2 * root + 1
        right = left + 1
        largest = root
        if left < end and values[left] > values[largest]:
            largest = left
        if right < end and values[right] > values[largest]:
            largest = right
        if largest == root:
            return
        values[root], values[largest] = values[largest], values[root]
        root = largest


def heap_sort(values):
    """Return a new list containing ``values`` sorted ascending."""
    result = list(values)
    n = len(result)
    # Build the max-heap bottom-up.
    for start in range(n // 2 - 1, -1, -1):
        _sift_down(result, start, n)
    # Move the maximum to its final position, then re-heapify the rest.
    for end in range(n - 1, 0, -1):
        result[0], result[end] = result[end], result[0]
        _sift_down(result, 0, end)
    return result


if __name__ == "__main__":
    assert heap_sort([]) == []
    assert heap_sort([1]) == [1]
    assert heap_sort([3, 1, 2]) == [1, 2, 3]
    assert heap_sort([5, -1, 5, 0, 8, 2]) == [-1, 0, 2, 5, 5, 8]
    assert heap_sort([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]
    original = [4, 2, 6]
    assert heap_sort(original) == [2, 4, 6]
    assert original == [4, 2, 6]  # input is not mutated
    print("heap_sort([5, -1, 5, 0, 8, 2]) =", heap_sort([5, -1, 5, 0, 8, 2]))
    print("All tests passed.")
