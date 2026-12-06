# Day 6: word frequency（词频统计）

统计一段英文文本里每个单词出现的次数：先把文本转成小写，去掉
标点，只保留字母和数字，再用字典按单词计数。`word_frequency`
返回 `{单词: 次数}` 的字典，`most_common` 返回出现次数最多的
前 n 个单词。

运行方法：

```bash
python3 day-06/word_frequency.py
```

输出应为示例文本的词频统计和 `all asserts passed`。
