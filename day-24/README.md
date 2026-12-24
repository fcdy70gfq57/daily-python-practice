# Day 24: Merge Intervals

Merge a list of intervals so that no two remaining intervals overlap.

## Approach

1. Sort the intervals by their start value.
2. Sweep through them once, keeping the last merged interval.
3. If the next interval starts at or before the last merged interval's
   end, it overlaps (or touches), so extend the end to the larger of
   the two ends. Otherwise, start a new merged interval.

Sorting dominates the cost, so the running time is O(n log n) with
O(n) extra space for the result.

## Run

```bash
python3 day-24/merge_intervals.py
```

The script runs a few `assert` self-tests (empty input, unsorted input,
contained intervals, touching intervals, and disjoint intervals) and
prints the merged result for a sample input.
