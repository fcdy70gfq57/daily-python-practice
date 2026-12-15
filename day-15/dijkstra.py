"""Day 15: Dijkstra's shortest path on a small weighted graph."""

import heapq
import math


def dijkstra(
    graph: dict[str, list[tuple[str, float]]], start: str
) -> dict[str, float]:
    """Return the shortest distance from ``start`` to every node.

    The graph is an adjacency list mapping each node to a list of
    ``(neighbour, weight)`` pairs. Edge weights must be non-negative.
    Unreachable nodes keep a distance of ``math.inf``.
    """
    distances = {node: math.inf for node in graph}
    if start not in graph:
        return distances

    distances[start] = 0
    # Heap entries are (distance, node); the smallest distance pops first.
    heap: list[tuple[float, str]] = [(0, start)]

    while heap:
        distance, node = heapq.heappop(heap)
        if distance > distances[node]:
            continue  # A shorter path to this node was already settled.
        for neighbour, weight in graph.get(node, []):
            new_distance = distance + weight
            if new_distance < distances.get(neighbour, math.inf):
                distances[neighbour] = new_distance
                heapq.heappush(heap, (new_distance, neighbour))
    return distances


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 2)],
        "B": [("C", 1), ("D", 5)],
        "C": [("D", 8), ("E", 10)],
        "D": [("E", 2)],
        "E": [],
        "F": [],  # Isolated node, unreachable from A.
    }

    result = dijkstra(graph, "A")
    assert result == {"A": 0, "B": 4, "C": 2, "D": 9, "E": 11, "F": math.inf}
    assert dijkstra(graph, "E")["E"] == 0
    assert dijkstra({"X": []}, "X") == {"X": 0}
    assert dijkstra(graph, "Z")["A"] == math.inf

    print("Shortest distances from A:", result)
    print("All tests passed.")
