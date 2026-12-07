# Day 7: Balanced Parentheses (Stack)

Use a stack to check whether a string of brackets is balanced.

## Idea

- Scan the string left to right.
- Push every opening bracket (`(`, `[`, `{`) onto a stack.
- On a closing bracket, pop the top of the stack: it must be the matching
  opening bracket, otherwise the string is unbalanced.
- Characters other than brackets are ignored.
- At the end the string is balanced only if the stack is empty.

## Run

```bash
python3 day-07/balanced_parentheses.py
```

The script prints the result for a few examples and runs its own `assert`
self-checks.

## Examples

| Input      | Balanced? |
| ---------- | --------- |
| `()`       | yes       |
| `()[]{}`   | yes       |
| `(]`       | no        |
| `([)]`     | no        |
| `{[]}`     | yes       |
| `` (empty) | yes       |
