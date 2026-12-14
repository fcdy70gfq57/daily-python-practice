# Day 14: Breadth-First Search

## What it does

`graph_bfs.py` implements breadth-first search (BFS) over a small
undirected graph represented as an adjacency list (a dict mapping each
node to its neighbours). BFS explores the graph level by level: it uses
a queue (`collections.deque`) so nodes are visited in the order they
were first discovered, and a `visited` set so each node is returned at
most once.

## How to run

```bash
python3 day-14/graph_bfs.py
```

Expected output:

```text
BFS from A: ['A', 'B', 'C', 'D', 'E', 'F']
All tests passed.
```

The script includes a few `assert` self-tests covering a normal
traversal, a different start node, a missing start node, and a
single-node graph.
