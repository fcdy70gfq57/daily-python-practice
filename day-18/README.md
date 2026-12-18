# Day 18: Topological Sort

Order the nodes of a directed acyclic graph so every edge `u -> v`
places `u` before `v`, using Kahn's algorithm: repeatedly emit a
node whose indegree (number of incoming edges) is zero and remove
its outgoing edges. If some nodes never reach indegree zero, the
graph contains a cycle and `ValueError` is raised.

Example use: scheduling courses so prerequisites come first.

## Run

```bash
python3 day-18/topological_sort.py
```
