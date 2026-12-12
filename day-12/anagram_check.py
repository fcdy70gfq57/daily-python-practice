"""Day 12: anagram check.

Check whether two strings are anagrams of each other: they contain
exactly the same letters with the same counts, ignoring case and
spaces. The comparison is done by sorting the cleaned characters.
"""


def is_anagram(first: str, second: str) -> bool:
    """Return True if `first` and `second` are anagrams of each other."""
    def cleaned(text: str) -> list[str]:
        return sorted(ch for ch in text.lower() if not ch.isspace())

    return cleaned(first) == cleaned(second)


def main() -> None:
    pairs = [
        ("listen", "silent"),
        ("Astronomer", "Moon starer"),
        ("hello", "world"),
        ("dormitory", "dirty room"),
        ("python", "typhon"),
        ("apple", "papel"),
        ("", ""),
    ]
    for first, second in pairs:
        print(f"{first!r} vs {second!r}: {is_anagram(first, second)}")


if __name__ == "__main__":
    assert is_anagram("listen", "silent")
    assert is_anagram("Astronomer", "Moon starer")
    assert is_anagram("dormitory", "dirty room")
    assert is_anagram("", "")
    assert not is_anagram("hello", "world")
    assert not is_anagram("apple", "apples")
    assert not is_anagram("python", "java")
    print("All anagram checks passed.")
    main()
