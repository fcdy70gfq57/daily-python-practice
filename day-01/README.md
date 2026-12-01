# Day 1: prime check

判断一个整数是否为素数。

做法：小于 2 不是素数；2 是素数；偶数（除 2 外）不是素数；其余只试除到 `sqrt(n)` 的奇数，遇到能整除的就不是素数。

运行：

```bash
python3 day-01/is_prime.py
```

自测：文件末尾有少量 `assert`，运行即执行。
