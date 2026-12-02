"""Day 2: palindrome check.

判断一个字符串在忽略大小写、空格和标点后是否为回文。
"""

import re


def is_palindrome(text: str) -> bool:
    """Return True if text reads the same forwards and backwards,
    ignoring case, spaces and punctuation."""
    cleaned = re.sub(r"[^a-z0-9]", "", text.lower())
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    for sample in ["Racecar", "A man, a plan, a canal: Panama", "hello"]:
        print(f"{sample!r}: {is_palindrome(sample)}")


assert is_palindrome("Racecar") is True
assert is_palindrome("A man, a plan, a canal: Panama") is True
assert is_palindrome("No 'x' in Nixon") is True
assert is_palindrome("hello") is False
assert is_palindrome("") is True
assert is_palindrome("12321") is True
assert is_palindrome("12345") is False
print("all asserts passed")
