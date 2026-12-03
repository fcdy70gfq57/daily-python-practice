"""Day 3: binary search.

在已排序的列表中用二分查找定位目标值，返回其下标；
目标不存在时返回 -1。
"""


def binary_search(sorted_list: list[int], target: int) -> int:
    """Return the index of target in sorted_list, or -1 if absent."""
    left, right = 0, len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for target in [23, 2, 91, 7]:
        print(f"binary_search({numbers}, {target}) = {binary_search(numbers, target)}")


assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 23) == 5
assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 2) == 0
assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 91) == 9
assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 7) == -1
assert binary_search([], 1) == -1
assert binary_search([42], 42) == 0
assert binary_search([42], 7) == -1
print("all asserts passed")
