"""Day 10: a small hash table with separate chaining.

Keys are hashed with Python's built-in hash(), then reduced modulo the
number of buckets. Collisions are handled by storing (key, value) pairs
in a list per bucket (separate chaining). The table grows (rehashes)
when the load factor exceeds 0.75.
"""


class HashTable:
    """A minimal dict-like hash table."""

    def __init__(self, capacity=8):
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _bucket_index(self, key):
        return hash(key) % len(self._buckets)

    def put(self, key, value):
        """Insert or overwrite the value for key."""
        index = self._bucket_index(key)
        bucket = self._buckets[index]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size / len(self._buckets) > 0.75:
            self._rehash()

    def get(self, key, default=None):
        """Return the value for key, or default if the key is absent."""
        bucket = self._buckets[self._bucket_index(key)]
        for k, v in bucket:
            if k == key:
                return v
        return default

    def delete(self, key):
        """Remove key; return True if it was present, else False."""
        bucket = self._buckets[self._bucket_index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def _rehash(self):
        old_buckets = self._buckets
        self._buckets = [[] for _ in range(len(old_buckets) * 2)]
        self._size = 0
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)

    def __len__(self):
        return self._size

    def __contains__(self, key):
        return self.get(key) is not None or any(
            k == key for bucket in self._buckets for k, _ in bucket
        )


if __name__ == "__main__":
    table = HashTable()
    table.put("apple", 3)
    table.put("banana", 5)
    table.put("apple", 4)  # overwrite
    assert table.get("apple") == 4
    assert table.get("banana") == 5
    assert table.get("cherry") is None
    assert table.get("cherry", 0) == 0
    assert len(table) == 2
    assert "banana" in table
    assert "cherry" not in table
    assert table.delete("banana") is True
    assert table.delete("banana") is False
    assert len(table) == 1

    # Force a rehash with many keys and check everything survives.
    for i in range(100):
        table.put(f"key-{i}", i * 2)
    assert len(table) == 101
    for i in range(100):
        assert table.get(f"key-{i}") == i * 2
    assert table.get("apple") == 4

    print("All hash table checks passed.")
