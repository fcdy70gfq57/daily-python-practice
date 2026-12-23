# Day 23: Edit Distance

Find the minimum number of single-character insertions, deletions,
or substitutions needed to turn one string into another (the
Levenshtein distance), using dynamic programming.

## Approach

- `edit_distance(a, b)`: keep a single DP row. For each character
  pair, the cost is the cheapest of substituting (free when the
  characters match), deleting a character from `a`, or inserting
  a character from `b`.
  Time O(len(a) * len(b)), extra space O(len(b)).

## Run

```bash
python3 day-23/edit_distance.py
```

The script runs a few `assert` self-tests and prints an example.
