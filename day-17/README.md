# Day 17: LRU cache

A least-recently-used (LRU) cache with fixed capacity, built on
`collections.OrderedDict`.

- `get(key)` returns the value and marks the key as most recently used.
- `put(key, value)` inserts or updates a key; if the cache exceeds its
  capacity, the least recently used entry is evicted.
- Both operations are O(1) on average.

## Run

```bash
python3 day-17/lru_cache.py
```
