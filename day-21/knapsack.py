"""Day 21: 0/1 knapsack (dynamic programming).

Given items with weights and values and a capacity, pick a subset of
items (each at most once) that maximises total value without exceeding
the capacity.
"""


def knapsack(weights, values, capacity):
    """Return the maximum total value achievable within capacity."""
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length")
    if capacity < 0:
        raise ValueError("capacity must be non-negative")

    # dp[c] = best value using processed items with capacity c.
    dp = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        # Iterate capacity backwards so each item is used at most once.
        for c in range(capacity, weight - 1, -1):
            dp[c] = max(dp[c], dp[c - weight] + value)
    return dp[capacity]


def main():
    weights = [1, 3, 4, 5]
    values = [15, 20, 30, 40]
    capacity = 7
    print(f"weights={weights} values={values} capacity={capacity}")
    print(f"max value = {knapsack(weights, values, capacity)}")


if __name__ == "__main__":
    # Self-tests
    assert knapsack([1, 3, 4, 5], [15, 20, 30, 40], 7) == 55
    assert knapsack([], [], 10) == 0
    assert knapsack([5], [10], 4) == 0
    assert knapsack([2, 2, 3], [3, 3, 4], 4) == 6
    assert knapsack([1, 2, 3], [6, 10, 12], 5) == 22
    main()
    print("all tests passed")
