# Day 29: longest substring without repeating characters

Find the length of the longest substring of a string that contains no
repeated characters.

## Approach

Use a sliding window `[left, right]` that always holds distinct
characters. A dictionary records the last index where each character
was seen; when the current character repeats inside the window, move
`left` just past its previous occurrence. Track the widest window
seen. This runs in O(n) time with O(min(n, alphabet)) extra space.

## Run

```bash
python3 day-29/longest_substring.py
```
