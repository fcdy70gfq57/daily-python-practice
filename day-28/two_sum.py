"""Day 28: two sum.

Given a list of integers and a target, return the indices of the two
numbers that add up to the target. A single pass with a dictionary of
seen values gives O(n) time and O(n) space.
"""


def two_sum(nums, target):
    seen = {}
    for i, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], i]
        seen[value] = i
    return []


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([1, 2, 3], 7) == []
    assert two_sum([], 0) == []
    print("two_sum([2, 7, 11, 15], 9) =", two_sum([2, 7, 11, 15], 9))
    print("All tests passed.")
