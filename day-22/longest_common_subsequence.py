"""Day 22: Longest common subsequence (LCS).

Given two strings, find the length of the longest subsequence that
appears in both strings in the same relative order (not necessarily
contiguous). Solved with dynamic programming: dp[i][j] is the LCS
length of a[:i] and b[:j].
"""


def lcs_length(a: str, b: str) -> int:
    """Return the length of the longest common subsequence of a and b."""
    # dp row for the previous prefix of a; only one row is needed.
    prev = [0] * (len(b) + 1)
    for ch_a in a:
        curr = [0]
        for j, ch_b in enumerate(b, start=1):
            if ch_a == ch_b:
                curr.append(prev[j - 1] + 1)
            else:
                curr.append(max(prev[j], curr[j - 1]))
        prev = curr
    return prev[len(b)]


def lcs_string(a: str, b: str) -> str:
    """Return one longest common subsequence of a and b."""
    # Full table here so we can backtrack and rebuild the subsequence.
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, ch_a in enumerate(a, start=1):
        for j, ch_b in enumerate(b, start=1):
            if ch_a == ch_b:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    result = []
    i, j = len(a), len(b)
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            result.append(a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(result))


if __name__ == "__main__":
    assert lcs_length("abcde", "ace") == 3
    assert lcs_length("abc", "abc") == 3
    assert lcs_length("abc", "def") == 0
    assert lcs_length("", "abc") == 0
    assert lcs_length("AGGTAB", "GXTXAYB") == 4  # "GTAB"

    sub = lcs_string("AGGTAB", "GXTXAYB")
    assert len(sub) == 4
    assert lcs_string("abcde", "ace") == "ace"
    assert lcs_string("abc", "def") == ""

    print("LCS length of 'AGGTAB' and 'GXTXAYB':", lcs_length("AGGTAB", "GXTXAYB"))
    print("One LCS:", sub)
    print("All tests passed.")
