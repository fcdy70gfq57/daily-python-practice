# Day 28: two sum

Return the indices of the two numbers in a list that add up to a target.

## Approach

Scan the list once, storing each value and its index in a dictionary.
For the current value, check whether `target - value` was already seen;
if so, those two indices are the answer. This runs in O(n) time with
O(n) extra space, instead of the O(n^2) double loop.

## Run

```bash
python3 day-28/two_sum.py
```
