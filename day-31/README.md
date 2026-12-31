# Day 31: Depth-First Search

A small recursive depth-first search (DFS) over a graph given as an
adjacency dict. Starting from one node, DFS dives as deep as possible
along each branch before backtracking, recording nodes in pre-order
and visiting each reachable node exactly once. A `has_path` helper
reuses the traversal to check reachability.

## Run

```bash
python3 day-31/depth_first_search.py
```

The script runs a few `assert` self-tests, then prints the DFS order
from node `A` in the sample graph.
