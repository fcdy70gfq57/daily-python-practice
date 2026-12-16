# Day 16: Union-Find

A disjoint-set (union-find) structure over items `0 .. n - 1`, with
path compression in `find` and union by size in `union`, so both
operations run in almost constant amortised time.

## Approach

- Each item starts as its own component: `parent[i] = i`.
- `find(x)` walks parent pointers to the root, then points every node
  on the way directly at the root (path compression).
- `union(a, b)` attaches the smaller tree under the larger one and
  reports whether a merge actually happened.
- `connected(a, b)` compares the roots of the two items, and
  `components` tracks how many separate groups remain.

## Run

```bash
python3 day-16/union_find.py
```

The script runs a few `assert` self-tests, then prints the number of
components left and `All tests passed.`
