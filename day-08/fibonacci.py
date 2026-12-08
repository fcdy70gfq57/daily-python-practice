"""Day 8: Fibonacci sequence.

Two ways to compute the n-th Fibonacci number (F(0) = 0, F(1) = 1):
- fib_iterative: O(n) time, O(1) space.
- fib_memo: memoized recursion, O(n) time, O(n) space.

Run: python3 day-08/fibonacci.py
"""


def fib_iterative(n: int) -> int:
    """Return the n-th Fibonacci number using iteration."""
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fib_memo(n: int, _cache: dict | None = None) -> int:
    """Return the n-th Fibonacci number using memoized recursion."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if _cache is None:
        _cache = {0: 0, 1: 1}
    if n not in _cache:
        _cache[n] = fib_memo(n - 1, _cache) + fib_memo(n - 2, _cache)
    return _cache[n]


def fib_sequence(count: int) -> list[int]:
    """Return the first `count` Fibonacci numbers."""
    if count < 0:
        raise ValueError("count must be non-negative")
    return [fib_iterative(i) for i in range(count)]


if __name__ == "__main__":
    assert fib_iterative(0) == 0
    assert fib_iterative(1) == 1
    assert fib_iterative(10) == 55
    assert fib_iterative(20) == 6765
    assert fib_memo(0) == 0
    assert fib_memo(1) == 1
    assert fib_memo(10) == 55
    assert fib_memo(20) == 6765
    assert fib_sequence(8) == [0, 1, 1, 2, 3, 5, 8, 13]
    assert fib_sequence(0) == []
    for n in range(25):
        assert fib_iterative(n) == fib_memo(n)
    try:
        fib_iterative(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative n should raise ValueError")
    print("All tests passed.")
    print("First 10 Fibonacci numbers:", fib_sequence(10))
