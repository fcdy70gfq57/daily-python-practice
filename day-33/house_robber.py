"""Day 33: house robber.

Given amounts in houses along a street, find the maximum total that can
be taken without robbing two adjacent houses, using dynamic programming.
"""


def rob(nums: list[int]) -> int:
    """Return the maximum amount obtainable without adjacent picks."""
    prev2 = 0  # best total up to two houses ago
    prev1 = 0  # best total up to the previous house
    for amount in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + amount)
    return prev1


if __name__ == "__main__":
    assert rob([]) == 0
    assert rob([5]) == 5
    assert rob([1, 2, 3, 1]) == 4
    assert rob([2, 7, 9, 3, 1]) == 12
    assert rob([2, 1, 1, 2]) == 4
    print("All house robber tests passed.")
