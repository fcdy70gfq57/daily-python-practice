"""Day 11: queue (FIFO) - a simple queue built on collections.deque.

A queue is a first-in, first-out (FIFO) data structure: new items join
at the back (enqueue) and leave from the front (dequeue).
"""

from collections import deque


class Queue:
    """A minimal FIFO queue."""

    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the item at the front of the queue."""
        if self.is_empty():
            raise IndexError("dequeue from an empty queue")
        return self._items.popleft()

    def peek(self):
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("peek at an empty queue")
        return self._items[0]

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"Queue({list(self._items)!r})"


def serve_customers(names):
    """Simulate a ticket counter serving customers in arrival order.

    Returns the order in which customers were served.
    """
    line = Queue()
    for name in names:
        line.enqueue(name)
    served = []
    while not line.is_empty():
        served.append(line.dequeue())
    return served


if __name__ == "__main__":
    # Basic FIFO behaviour.
    q = Queue()
    assert q.is_empty()
    assert len(q) == 0

    q.enqueue("Alice")
    q.enqueue("Bob")
    q.enqueue("Carol")
    assert len(q) == 3
    assert q.peek() == "Alice"

    assert q.dequeue() == "Alice"   # first in, first out
    assert q.dequeue() == "Bob"
    assert q.peek() == "Carol"
    assert len(q) == 1

    # Empty-queue errors.
    empty = Queue()
    try:
        empty.dequeue()
    except IndexError:
        pass
    else:
        raise AssertionError("dequeue on empty queue should raise IndexError")
    try:
        empty.peek()
    except IndexError:
        pass
    else:
        raise AssertionError("peek on empty queue should raise IndexError")

    # Ticket-counter simulation preserves arrival order.
    assert serve_customers(["A", "B", "C", "D"]) == ["A", "B", "C", "D"]
    assert serve_customers([]) == []

    print("All queue tests passed.")
    demo = Queue()
    for name in ["Mason", "Ada", "Grace"]:
        demo.enqueue(name)
    print("Queue:", demo)
    print("Served first:", demo.dequeue())
    print("Next in line:", demo.peek())
