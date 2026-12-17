"""Day 17: LRU cache.

A small least-recently-used cache built on an ordered dictionary.
Getting or putting a key marks it as most recently used; when the
cache exceeds its capacity, the least recently used entry is evicted.
"""

from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._data = OrderedDict()

    def get(self, key, default=None):
        if key not in self._data:
            return default
        self._data.move_to_end(key)
        return self._data[key]

    def put(self, key, value):
        if key in self._data:
            self._data.move_to_end(key)
        self._data[key] = value
        if len(self._data) > self.capacity:
            self._data.popitem(last=False)

    def __len__(self):
        return len(self._data)

    def __contains__(self, key):
        return key in self._data


if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1      # "a" is now most recently used
    cache.put("c", 3)               # evicts "b", the least recently used
    assert "b" not in cache
    assert cache.get("c") == 3
    assert cache.get("missing") is None
    cache.put("a", 10)              # updating refreshes recency, no eviction
    assert len(cache) == 2
    assert cache.get("a") == 10
    print("all tests passed")
