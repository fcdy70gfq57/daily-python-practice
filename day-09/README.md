# Day 9: Linked List

实现一个简单的单向链表（`linked_list.py`），支持：

- `append(value)`：在链表末尾追加元素
- `prepend(value)`：在链表开头插入元素
- `find(value)`：查找第一个等于该值的节点，找不到返回 `None`
- `delete(value)`：删除第一个等于该值的节点，返回是否删除成功
- `reverse()`：原地反转链表
- `to_list()`：把链表内容转为普通 Python 列表，方便查看

链表节点只保存指向下一个节点的引用，所以遍历是 O(n)；反转时用三个指针（前一个、当前、下一个）逐个改向，不需要额外空间。

## 运行

```bash
python3 day-09/linked_list.py
```

输出应为：

```
[0, 1, 2, 3]
All assertions passed.
```

脚本末尾包含少量 `assert` 自测：覆盖追加、前插、查找、删除、反转，以及空链表的边界情况。
