# Day 15: Dijkstra's Shortest Path

## What it does

`dijkstra.py` implements Dijkstra's algorithm over a small weighted
graph represented as an adjacency list (a dict mapping each node to a
list of `(neighbour, weight)` pairs). It uses a min-heap
(`heapq`) to always settle the unsettled node with the smallest known
distance next, relaxing each outgoing edge as it goes. Edge weights
must be non-negative, and unreachable nodes keep a distance of
`math.inf`.

## How to run

```bash
python3 day-15/dijkstra.py
```

Expected output:

```text
Shortest distances from A: {'A': 0, 'B': 4, 'C': 2, 'D': 9, 'E': 11, 'F': inf}
All tests passed.
```

The script includes a few `assert` self-tests covering a normal
shortest-path run, an isolated unreachable node, a single-node graph,
and a missing start node.
