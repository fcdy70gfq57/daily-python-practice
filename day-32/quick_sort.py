"""Day 32: quick sort."""


def quick_sort(values):
    """Return a new list with values sorted in ascending order."""
    if len(values) <= 1:
        return list(values)

    pivot = values[len(values) // 2]
    smaller = [value for value in values if value < pivot]
    equal = [value for value in values if value == pivot]
    larger = [value for value in values if value > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


if __name__ == "__main__":
    assert quick_sort([]) == []
    assert quick_sort([1]) == [1]
    assert quick_sort([3, 1, 2]) == [1, 2, 3]
    assert quick_sort([5, -1, 5, 0, 3]) == [-1, 0, 3, 5, 5]
    assert quick_sort([4, 3, 2, 1]) == [1, 2, 3, 4]
    print("quick_sort tests passed")
