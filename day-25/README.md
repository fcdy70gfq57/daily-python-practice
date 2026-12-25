# Day 25: coin change

Find the fewest coins needed to make a target amount from given
denominations, or `-1` if it is impossible.

Approach: dynamic programming. `dp[x]` is the minimum number of coins
to make amount `x`; for each coin `c <= x`, `dp[x] = min(dp[x], dp[x-c] + 1)`.
This beats a greedy choice (e.g. coins `[1, 3, 4]`, amount `6`: greedy
gives `4+1+1`, the optimum is `3+3`).

Run:

```bash
python3 day-25/coin_change.py
```
