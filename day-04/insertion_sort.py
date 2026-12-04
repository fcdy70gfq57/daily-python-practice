"""Day 4: insertion sort.

用插入排序把一个整数列表排成升序：依次取未排序部分的
第一个元素，把它插入已排序部分的正确位置。
"""


def insertion_sort(values: list[int]) -> list[int]:
    """Return a new list with the values sorted in ascending order."""
    result = list(values)
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j >= 0 and result[j] > current:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


if __name__ == "__main__":
    numbers = [5, 2, 9, 1, 7, 3]
    print(f"insertion_sort({numbers}) = {insertion_sort(numbers)}")


assert insertion_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
assert insertion_sort([]) == []
assert insertion_sort([42]) == [42]
assert insertion_sort([3, 3, 1, 2, 1]) == [1, 1, 2, 3, 3]
assert insertion_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
assert insertion_sort([1, 2, 3]) == [1, 2, 3]
assert insertion_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
print("all asserts passed")
