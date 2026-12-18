"""Day 18: topological sort (Kahn's algorithm).

Order the nodes of a directed acyclic graph so that every edge
u -> v places u before v. Useful for task scheduling with
dependencies. Raises ValueError if the graph contains a cycle.
"""

from collections import deque


def topological_sort(graph):
    """Return a topological ordering of `graph`.

    `graph` maps each node to an iterable of nodes it points to
    (its dependents). Nodes that only appear as targets are
    included too.
    """
    indegree = {node: 0 for node in graph}
    for node, neighbours in graph.items():
        for nxt in neighbours:
            indegree.setdefault(nxt, 0)
            indegree[nxt] += 1

    ready = deque(sorted(n for n, d in indegree.items() if d == 0))
    order = []
    while ready:
        node = ready.popleft()
        order.append(node)
        for nxt in graph.get(node, []):
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                ready.append(nxt)

    if len(order) != len(indegree):
        raise ValueError("graph contains a cycle")
    return order


if __name__ == "__main__":
    # Course prerequisites: finish a course before its dependents.
    courses = {
        "math": ["physics", "cs"],
        "physics": ["engineering"],
        "cs": ["engineering"],
        "engineering": [],
        "english": [],
    }
    result = topological_sort(courses)
    print(result)

    pos = {node: i for i, node in enumerate(result)}
    assert pos["math"] < pos["physics"] < pos["engineering"]
    assert pos["math"] < pos["cs"] < pos["engineering"]
    assert set(result) == set(courses)
    assert topological_sort({}) == []
    assert topological_sort({"a": ["b"]}) == ["a", "b"]
    try:
        topological_sort({"a": ["b"], "b": ["a"]})
        raise AssertionError("cycle should have been detected")
    except ValueError:
        pass
    print("All tests passed.")
