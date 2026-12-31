"""Day 31: depth-first search (DFS) on an undirected graph."""


def dfs(graph: dict[str, list[str]], start: str) -> list[str]:
    """Return nodes reachable from ``start`` in DFS pre-order.

    Neighbours are visited in the order they appear in the adjacency
    list. Nodes missing from ``graph`` are treated as having no
    neighbours, and each reachable node is returned exactly once.
    """
    visited: set[str] = set()
    order: list[str] = []

    def visit(node: str) -> None:
        visited.add(node)
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visit(neighbour)

    visit(start)
    return order


def has_path(graph: dict[str, list[str]], start: str, target: str) -> bool:
    """Return True when ``target`` is reachable from ``start``."""
    return target in dfs(graph, start)


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
        "G": [],  # disconnected node
    }

    assert dfs(graph, "A") == ["A", "B", "D", "E", "F", "C"]
    assert dfs(graph, "G") == ["G"]
    assert dfs({}, "X") == ["X"]
    assert has_path(graph, "A", "F")
    assert not has_path(graph, "A", "G")

    print("DFS from A:", " -> ".join(dfs(graph, "A")))
    print("All tests passed.")
