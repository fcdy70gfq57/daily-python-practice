# Day 22: Longest Common Subsequence

Find the longest subsequence shared by two strings (same relative
order, not necessarily contiguous) using dynamic programming.

## Approach

- `lcs_length(a, b)`: keep a single DP row. For each character pair,
  if they match, extend the diagonal value by 1; otherwise take the
  best of skipping a character from either string.
  Time O(len(a) * len(b)), extra space O(len(b)).
- `lcs_string(a, b)`: build the full DP table, then backtrack from
  the bottom-right corner to rebuild one longest common subsequence.

## Run

```bash
python3 day-22/longest_common_subsequence.py
```

The script runs a few `assert` self-tests and prints an example.
