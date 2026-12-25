"""Day 25: coin change (minimum number of coins).

Given coin denominations and a target amount, find the fewest coins
needed to make that amount, or -1 if it is impossible.
Classic dynamic programming: dp[x] = min coins to make amount x.
"""


def coin_change(coins, amount):
    if amount == 0:
        return 0
    unreachable = amount + 1
    dp = [unreachable] * (amount + 1)
    dp[0] = 0
    for x in range(1, amount + 1):
        for coin in coins:
            if coin <= x:
                dp[x] = min(dp[x], dp[x - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3      # 5 + 5 + 1
    assert coin_change([2], 3) == -1            # impossible
    assert coin_change([1], 0) == 0
    assert coin_change([1, 3, 4], 6) == 2       # 3 + 3 beats greedy 4 + 1 + 1
    assert coin_change([5, 10], 15) == 2
    print("coin_change([1, 2, 5], 11) =", coin_change([1, 2, 5], 11))
    print("all tests passed")
