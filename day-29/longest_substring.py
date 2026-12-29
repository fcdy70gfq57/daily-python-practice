"""Day 29: longest substring without repeating characters.

Given a string, find the length of the longest substring that contains
no repeated characters. A sliding window with a dictionary of last-seen
indices gives O(n) time and O(min(n, alphabet)) space.
"""


def longest_substring_length(s):
    last_seen = {}
    left = 0
    best = 0
    for right, char in enumerate(s):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    assert longest_substring_length("abcabcbb") == 3
    assert longest_substring_length("bbbbb") == 1
    assert longest_substring_length("pwwkew") == 3
    assert longest_substring_length("") == 0
    assert longest_substring_length("abcdef") == 6
    assert longest_substring_length("abba") == 2
    print('longest_substring_length("abcabcbb") =',
          longest_substring_length("abcabcbb"))
    print("All tests passed.")
