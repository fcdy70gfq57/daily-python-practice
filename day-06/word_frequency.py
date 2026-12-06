"""Day 6: word frequency.

统计一段英文文本里每个单词出现的次数：先把文本转成小写，
去掉标点，只保留字母和数字，再用字典按单词计数。
"""

import re
from collections import Counter


def word_frequency(text: str) -> dict[str, int]:
    """Return a dict mapping each word in text to how many times it appears."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return dict(Counter(words))


def most_common(text: str, n: int = 3) -> list[tuple[str, int]]:
    """Return the n most frequent words as (word, count) pairs."""
    return Counter(word_frequency(text)).most_common(n)


if __name__ == "__main__":
    sample = "the cat sat on the mat, the cat slept"
    print(f"word_frequency({sample!r}) = {word_frequency(sample)}")
    print(f"most_common({sample!r}, 2) = {most_common(sample, 2)}")


assert word_frequency("the cat sat on the mat, the cat slept") == {
    "the": 3,
    "cat": 2,
    "sat": 1,
    "on": 1,
    "mat": 1,
    "slept": 1,
}
assert word_frequency("") == {}
assert word_frequency("Hello, HELLO! hello?") == {"hello": 3}
assert word_frequency("one 2 three 2 one") == {"one": 2, "2": 2, "three": 1}
assert most_common("a b a c b a", 2) == [("a", 3), ("b", 2)]
assert most_common("x y z", 5) == [("x", 1), ("y", 1), ("z", 1)]
print("all asserts passed")
