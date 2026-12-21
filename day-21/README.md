# Day 21: 0/1 knapsack

## What it does

Solves the 0/1 knapsack problem: given items with weights and values
and a knapsack capacity, find the maximum total value of a subset of
items (each item taken at most once) whose total weight fits.

## Approach

One-dimensional dynamic programming. `dp[c]` holds the best value
achievable with capacity `c` using the items processed so far. For
each item, iterate capacity backwards so the item cannot be reused
within the same round. Runs in O(n * capacity) time and O(capacity)
space.

## Run

```bash
python3 day-21/knapsack.py
```

The script runs a few `assert` self-tests, then prints an example.
