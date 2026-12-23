"""Day 23: Edit distance (Levenshtein distance).

Given two strings, find the minimum number of single-character
insertions, deletions, or substitutions needed to turn one into
the other. Solved with dynamic programming: dp[i][j] is the edit
distance between a[:i] and b[:j].
"""


def edit_distance(a: str, b: str) -> int:
    """Return the Levenshtein distance between a and b."""
    # Keep only the previous DP row; prev[j] is the distance for
    # the prefix of a processed so far against b[:j].
    prev = list(range(len(b) + 1))
    for i, ch_a in enumerate(a, start=1):
        curr = [i]
        for j, ch_b in enumerate(b, start=1):
            substitute = prev[j - 1] + (0 if ch_a == ch_b else 1)
            delete = prev[j] + 1
            insert = curr[j - 1] + 1
            curr.append(min(substitute, delete, insert))
        prev = curr
    return prev[len(b)]


if __name__ == "__main__":
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("flaw", "lawn") == 2
    assert edit_distance("abc", "abc") == 0
    assert edit_distance("", "abc") == 3
    assert edit_distance("abc", "") == 3
    assert edit_distance("", "") == 0
    assert edit_distance("intention", "execution") == 5

    print("Edit distance of 'kitten' and 'sitting':", edit_distance("kitten", "sitting"))
    print("All tests passed.")
