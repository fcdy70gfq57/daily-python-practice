# Day 11: Queue

用 `collections.deque` 实现一个先进先出（FIFO）队列。

## 做法

- `Queue` 类：`enqueue` 从队尾入队，`dequeue` 从队首出队，`peek` 查看队首元素，`is_empty` / `__len__` 查询状态。
- `serve_customers(names)`：模拟售票窗口按到达顺序依次服务顾客，返回服务顺序。
- `queue.py` 末尾用 `assert` 自测：FIFO 顺序、空队列抛 `IndexError`、售票模拟保持到达顺序。

## 运行方法

```bash
python3 day-11/queue.py
```

输出应为 `All queue tests passed.` 及演示的队列状态。
