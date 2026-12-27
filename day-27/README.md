# Day 27: Maximum Subarray

Find the largest sum of any contiguous subarray using Kadane's algorithm.

## Approach

Scan the list once, tracking two values:

- `best_ending_here`: the best sum of a subarray that ends at the current
  element. At each step it either extends the previous subarray or restarts
  at the current element, whichever sum is larger.
- `best_so_far`: the largest `best_ending_here` seen anywhere in the scan.

This runs in O(n) time and O(1) extra space. An all-negative list returns
its largest single element, since the subarray must be non-empty.

## Run

```bash
python3 day-27/max_subarray.py
```

The script runs a few `assert` self-tests and prints `All tests passed.`
