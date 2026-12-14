"""Day 14: breadth-first search (BFS) on a small undirected graph."""

from collections import deque


def bfs(graph: dict[str, list[str]], start: str) -> list[str]:
    """Return nodes in BFS order starting from ``start``.

    Neighbours are visited in the order they appear in the adjacency list,
    and each node is returned at most once.
    """
    if start not in graph:
        return []

    visited = {start}
    order: list[str] = []
    queue = deque([start])

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }

    assert bfs(graph, "A") == ["A", "B", "C", "D", "E", "F"]
    assert bfs(graph, "F") == ["F", "C", "E", "A", "B", "D"]
    assert bfs(graph, "Z") == []
    assert bfs({"X": []}, "X") == ["X"]

    print("BFS from A:", bfs(graph, "A"))
    print("All tests passed.")
