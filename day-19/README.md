# Day 19: trie

A trie (prefix tree) stores words character by character, sharing nodes
for common prefixes. Each node holds a dict of children and a flag marking
whether a word ends there.

- `insert(word)` walks/creates one node per character.
- `search(word)` returns True only if the path exists and ends at a word.
- `starts_with(prefix)` returns True if the prefix path exists.

All operations run in O(len(word)) time.

## Run

```bash
python3 day-19/trie.py
```
