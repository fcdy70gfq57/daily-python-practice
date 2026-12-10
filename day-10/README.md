# Day 10: Hash Table

用链地址法（separate chaining）实现一个迷你哈希表，支持 `put` / `get` /
`delete`，负载因子超过 0.75 时自动扩容并重新散列。

## 做法

- 桶数初始为 8，每个桶是一个 `(key, value)` 列表；键经 `hash(key) % 桶数` 定位。
- `put`：键已存在则覆盖，否则追加；插入后负载因子 > 0.75 时触发 `_rehash`。
- `get`：在对应桶里线性查找，找不到返回 `default`（默认 `None`）。
- `delete`：找到则删除并返回 `True`，否则返回 `False`。
- `_rehash`：桶数翻倍，把所有键值对重新散列到新桶。

## 运行方法

```bash
python3 day-10/hash_table.py
```

输出 `All hash table checks passed.` 即通过。自测覆盖：覆盖写、缺失键默认值、
删除不存在的键、以及插入 100 个键触发扩容后数据仍完整。
