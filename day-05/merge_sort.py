"""Day 5: merge sort.

用归并排序把一个整数列表排成升序：把列表不断对半拆分，
直到每片只剩一个元素，再按顺序两两合并成有序列表。
"""

def merge_sort(values: list[int]) -> list[int]:
    """Return a new list with the values sorted in ascending order."""
    if len(values) <= 1:
        return list(values)
    mid = len(values) // 2
    left = merge_sort(values[:mid])
    right = merge_sort(values[mid:])
    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    numbers = [5, 2, 9, 1, 7, 3]
    print(f"merge_sort({numbers}) = {merge_sort(numbers)}")


assert merge_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
assert merge_sort([]) == []
assert merge_sort([42]) == [42]
assert merge_sort([3, 3, 1, 2, 1]) == [1, 1, 2, 3, 3]
assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
assert merge_sort([1, 2, 3]) == [1, 2, 3]
assert merge_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
print("all asserts passed")
