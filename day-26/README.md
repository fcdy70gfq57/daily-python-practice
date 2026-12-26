# Day 26: longest increasing subsequence

Find the length of the longest strictly increasing subsequence.

## Approach

Patience sorting: keep `tails`, where `tails[i]` is the smallest
possible tail value of an increasing subsequence of length `i + 1`.
For each number, binary search (`bisect_left`) finds the slot it
extends or improves. This runs in O(n log n) time and O(n) space.

## Run

```bash
python3 day-26/longest_increasing_subsequence.py
```
