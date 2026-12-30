"""Day 30: run-length encoding.

Encode a string by replacing each run of repeated characters with the
character followed by the run length, and decode it back.
"""


def encode(text: str) -> str:
    if not text:
        return ""
    parts = []
    run_char = text[0]
    run_len = 1
    for ch in text[1:]:
        if ch == run_char:
            run_len += 1
        else:
            parts.append(f"{run_char}{run_len}")
            run_char, run_len = ch, 1
    parts.append(f"{run_char}{run_len}")
    return "".join(parts)


def decode(encoded: str) -> str:
    parts = []
    i = 0
    while i < len(encoded):
        ch = encoded[i]
        i += 1
        start = i
        while i < len(encoded) and encoded[i].isdigit():
            i += 1
        if start == i:
            raise ValueError(f"missing run length after {ch!r}")
        parts.append(ch * int(encoded[start:i]))
    return "".join(parts)


if __name__ == "__main__":
    assert encode("") == ""
    assert encode("aaabbc") == "a3b2c1"
    assert encode("abcd") == "a1b1c1d1"
    assert encode("aaaaaaaaaaaa") == "a12"
    assert decode("") == ""
    assert decode("a3b2c1") == "aaabbc"
    assert decode("a12") == "a" * 12
    for sample in ["", "x", "hello world", "mississippi"]:
        assert decode(encode(sample)) == sample
    print("run-length encoding: all tests passed")
