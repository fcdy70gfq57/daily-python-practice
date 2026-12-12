# Day 12: Anagram Check

判断两个字符串是否为变位词（anagram）：忽略大小写和空格后，
两个字符串包含完全相同的字母、且每个字母出现次数相同。

## 做法

`is_anagram(first, second)` 先把两个字符串转小写、去掉空格，
再把字符排序后逐个比较；排序结果相等即为变位词。

## 运行方法

```bash
python3 day-12/anagram_check.py
```

内置少量 `assert` 自测，全部通过后打印 `All anagram checks passed.`
并输出几组示例的判断结果。
