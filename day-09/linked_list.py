"""Day 9: singly linked list.

A minimal singly linked list with append, prepend, find, delete and
in-place reversal. Nodes only point forward, so traversal is O(n).
"""


class Node:
    """One element of the list."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedList:
    """Singly linked list, head points at the first node."""

    def __init__(self):
        self.head = None

    def append(self, value):
        """Add a value at the end of the list."""
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node

    def prepend(self, value):
        """Add a value at the front of the list."""
        self.head = Node(value, self.head)

    def find(self, value):
        """Return the first node holding value, or None."""
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next
        return None

    def delete(self, value):
        """Remove the first node holding value. Returns True if removed."""
        if self.head is None:
            return False
        if self.head.value == value:
            self.head = self.head.next
            return True
        current = self.head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                return True
            current = current.next
        return False

    def reverse(self):
        """Reverse the list in place."""
        previous = None
        current = self.head
        while current is not None:
            nxt = current.next
            current.next = previous
            previous = current
            current = nxt
        self.head = previous

    def to_list(self):
        """Return the list contents as a plain Python list."""
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values


if __name__ == "__main__":
    lst = LinkedList()
    lst.append(1)
    lst.append(2)
    lst.append(3)
    lst.prepend(0)
    print(lst.to_list())  # [0, 1, 2, 3]

    assert lst.find(2) is not None
    assert lst.find(99) is None

    assert lst.delete(2) is True
    assert lst.to_list() == [0, 1, 3]
    assert lst.delete(99) is False

    lst.reverse()
    assert lst.to_list() == [3, 1, 0]

    empty = LinkedList()
    assert empty.to_list() == []
    assert empty.delete(1) is False
    empty.reverse()
    assert empty.to_list() == []

    print("All assertions passed.")
