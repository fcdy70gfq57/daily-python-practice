"""Day 13: binary tree traversal.

Build a small binary search tree by inserting values, then walk it in
three orders: preorder (node, left, right), inorder (left, node, right)
and postorder (left, right, node). Inorder traversal of a binary search
tree yields the values in ascending order.
"""

from __future__ import annotations


class Node:
    """A single node in a binary tree."""

    def __init__(self, value: int):
        self.value = value
        self.left: Node | None = None
        self.right: Node | None = None


class BinarySearchTree:
    """A minimal binary search tree supporting insert and traversals."""

    def __init__(self):
        self.root: Node | None = None

    def insert(self, value: int) -> None:
        """Insert a value, keeping smaller values on the left."""
        if self.root is None:
            self.root = Node(value)
            return
        node = self.root
        while True:
            if value < node.value:
                if node.left is None:
                    node.left = Node(value)
                    return
                node = node.left
            else:
                if node.right is None:
                    node.right = Node(value)
                    return
                node = node.right

    def preorder(self) -> list[int]:
        """Visit the node, then left, then right."""
        result: list[int] = []

        def walk(node: Node | None) -> None:
            if node is None:
                return
            result.append(node.value)
            walk(node.left)
            walk(node.right)

        walk(self.root)
        return result

    def inorder(self) -> list[int]:
        """Visit left, then the node, then right (sorted order)."""
        result: list[int] = []

        def walk(node: Node | None) -> None:
            if node is None:
                return
            walk(node.left)
            result.append(node.value)
            walk(node.right)

        walk(self.root)
        return result

    def postorder(self) -> list[int]:
        """Visit left, then right, then the node."""
        result: list[int] = []

        def walk(node: Node | None) -> None:
            if node is None:
                return
            walk(node.left)
            walk(node.right)
            result.append(node.value)

        walk(self.root)
        return result


def main() -> None:
    tree = BinarySearchTree()
    for value in [4, 2, 6, 1, 3, 5, 7]:
        tree.insert(value)
    print("preorder: ", tree.preorder())
    print("inorder:  ", tree.inorder())
    print("postorder:", tree.postorder())


if __name__ == "__main__":
    main()

    # --- self-tests ---
    empty = BinarySearchTree()
    assert empty.preorder() == []
    assert empty.inorder() == []
    assert empty.postorder() == []

    tree = BinarySearchTree()
    for value in [4, 2, 6, 1, 3, 5, 7]:
        tree.insert(value)
    assert tree.preorder() == [4, 2, 1, 3, 6, 5, 7]
    assert tree.inorder() == [1, 2, 3, 4, 5, 6, 7]
    assert tree.postorder() == [1, 3, 2, 5, 7, 6, 4]

    single = BinarySearchTree()
    single.insert(10)
    assert single.preorder() == [10]
    assert single.inorder() == [10]
    assert single.postorder() == [10]
    print("All binary tree traversal checks passed.")
