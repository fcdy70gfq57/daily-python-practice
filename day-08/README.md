# Day 8: Fibonacci Sequence

Compute the n-th Fibonacci number (F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2)).

## What it does

- `fib_iterative(n)` — iteration, O(n) time and O(1) space.
- `fib_memo(n)` — memoized recursion, O(n) time and O(n) space; avoids the
  exponential blow-up of naive recursion by caching results.
- `fib_sequence(count)` — returns the first `count` Fibonacci numbers.

Negative inputs raise `ValueError`.

## Run

```bash
python3 day-08/fibonacci.py
```

The script runs its own assertions (both methods agree for n = 0..24,
F(10) = 55, F(20) = 6765) and prints the first 10 Fibonacci numbers.
