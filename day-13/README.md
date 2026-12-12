# Day 13: Binary Tree Traversal

用递归实现二叉搜索树的三种遍历：前序、中序、后序。

## 做法

- `BinarySearchTree.insert` 按大小关系把值插到左（更小）或右（更大）子树。
- 三种遍历都是递归：前序是“节点、左、右”，中序是“左、节点、右”，后序是“左、右、节点”。
- 二叉搜索树的中序遍历结果是升序排列的，可以顺便验证插入逻辑。

## 运行方法

```bash
python3 day-13/binary_tree.py
```

内置少量 `assert` 自测，全部通过后打印 `All binary tree traversal checks passed.`，并输出三种遍历的结果。
