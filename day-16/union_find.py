"""Day 16: Union-Find (disjoint set) with path compression and union by size."""


class UnionFind:
    """Track connected components among items ``0 .. n - 1``."""

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self.parent = list(range(n))
        self.size = [1] * n
        self.components = n

    def find(self, x: int) -> int:
        """Return the representative (root) of ``x``, compressing the path."""
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        # Path compression: point every node on the way straight at root.
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a: int, b: int) -> bool:
        """Merge the components of ``a`` and ``b``.

        Return True if they were separate, False if already connected.
        """
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        # Union by size: attach the smaller tree under the larger one.
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        self.components -= 1
        return True

    def connected(self, a: int, b: int) -> bool:
        """Return True if ``a`` and ``b`` are in the same component."""
        return self.find(a) == self.find(b)


if __name__ == "__main__":
    uf = UnionFind(6)
    assert uf.components == 6
    assert uf.union(0, 1) is True
    assert uf.union(1, 2) is True
    assert uf.union(0, 2) is False  # Already in the same component.
    assert uf.connected(0, 2)
    assert not uf.connected(0, 3)

    uf.union(3, 4)
    assert uf.components == 3  # {0,1,2}, {3,4}, {5}
    uf.union(2, 4)
    assert uf.connected(0, 4)
    assert uf.components == 2

    print("Components left:", uf.components)
    print("All tests passed.")
