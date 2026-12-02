# Day 2: palindrome check

判断一个字符串在忽略大小写、空格和标点后是否为回文。

## 做法

- 用正则去掉所有非字母数字字符，并统一转小写；
- 将清理后的字符串与它的反转比较，相等即为回文。

## 运行

```bash
python3 day-02/is_palindrome.py
```

输出示例：

```
'Racecar': True
'A man, a plan, a canal: Panama': True
'hello': False
all asserts passed
```
