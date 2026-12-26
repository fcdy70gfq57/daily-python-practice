"""Longest increasing subsequence (LIS) via patience sorting.

tails[i] is the smallest possible tail value of an increasing
subsequence of length i + 1 seen so far. For each number, binary
search finds where it extends or improves tails, giving O(n log n).
"""

from bisect import bisect_left


def lis_length(nums):
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


if __name__ == "__main__":
    assert lis_length([]) == 0
    assert lis_length([7]) == 1
    assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4  # 2, 3, 7, 18
    assert lis_length([0, 1, 0, 3, 2, 3]) == 4  # 0, 1, 2, 3
    assert lis_length([5, 4, 3, 2, 1]) == 1
    assert lis_length([1, 2, 2, 3]) == 3  # strictly increasing
    print("All tests passed.")
