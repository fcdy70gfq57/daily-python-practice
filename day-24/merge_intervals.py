"""Day 24: merge overlapping intervals.

Sort intervals by their start, then sweep through them once, extending
the current merged interval whenever the next one overlaps or touches it.
"""


def merge_intervals(intervals):
    """Return a new list with all overlapping intervals merged."""
    if not intervals:
        return []

    ordered = sorted(intervals, key=lambda interval: interval[0])
    merged = [list(ordered[0])]

    for start, end in ordered[1:]:
        last = merged[-1]
        if start <= last[1]:  # overlaps or touches the previous interval
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])

    return [(start, end) for start, end in merged]


if __name__ == "__main__":
    assert merge_intervals([]) == []
    assert merge_intervals([(1, 3)]) == [(1, 3)]
    assert merge_intervals([(1, 3), (2, 6), (8, 10), (15, 18)]) == [
        (1, 6),
        (8, 10),
        (15, 18),
    ]
    # Unsorted input and a fully contained interval.
    assert merge_intervals([(8, 10), (1, 10), (2, 3)]) == [(1, 10)]
    # Touching intervals merge into one.
    assert merge_intervals([(1, 4), (4, 5)]) == [(1, 5)]
    # Disjoint intervals stay separate and come out sorted.
    assert merge_intervals([(5, 7), (1, 2)]) == [(1, 2), (5, 7)]

    print(merge_intervals([(1, 3), (2, 6), (8, 10), (15, 18)]))
    print("All tests passed.")
