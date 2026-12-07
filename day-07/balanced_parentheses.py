"""Day 7: balanced parentheses checker using a stack.

Given a string containing only the characters '(', ')', '{', '}', '[' and ']',
determine whether the brackets are correctly balanced: every opening bracket
must be closed by the same type of bracket, in the correct (LIFO) order.

Run:
    python3 day-07/balanced_parentheses.py
"""


def is_balanced(s: str) -> bool:
    """Return True if all brackets in s are correctly matched and nested."""
    pairs = {")": "(", "}": "{", "]": "["}
    stack: list[str] = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        # Any other character is ignored.
    return not stack


if __name__ == "__main__":
    examples = ["()", "()[]{}", "(]", "([)]", "{[]}", "", "([{}])", "((()))", "([)]"]
    for example in examples:
        print(f"{example!r:12} -> {is_balanced(example)}")

    # Self-checks.
    assert is_balanced("()") is True
    assert is_balanced("()[]{}") is True
    assert is_balanced("{[]}") is True
    assert is_balanced("([{}])") is True
    assert is_balanced("") is True
    assert is_balanced("(]") is False
    assert is_balanced("([)]") is False
    assert is_balanced("((())") is False
    assert is_balanced("())") is False
    assert is_balanced("a(b)c[d]e{f}g") is True  # non-bracket chars are ignored
    print("All assertions passed.")
