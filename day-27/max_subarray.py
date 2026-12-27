"""Day 27: maximum subarray (Kadane's algorithm).

Find the largest sum of any contiguous subarray in O(n) time and O(1)
extra space: keep the best sum of a subarray ending at the current
element, restarting at the current element whenever extending the
previous subarray would only make the sum smaller.
"""


def max_subarray(nums):
    """Return the maximum sum of a non-empty contiguous subarray."""
    if not nums:
        raise ValueError("nums must not be empty")
    best_ending_here = nums[0]
    best_so_far = nums[0]
    for value in nums[1:]:
        best_ending_here = max(value, best_ending_here + value)
        best_so_far = max(best_so_far, best_ending_here)
    return best_so_far


if __name__ == "__main__":
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6  # [4, -1, 2, 1]
    assert max_subarray([1]) == 1
    assert max_subarray([5, 4, -1, 7, 8]) == 23
    assert max_subarray([-3, -1, -2]) == -1  # all negative: pick the largest
    assert max_subarray([2, -1, 2]) == 3
    print("All tests passed.")
