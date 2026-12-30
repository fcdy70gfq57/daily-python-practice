# Day 30: run-length encoding

Encode a string by replacing each run of repeated characters with the
character followed by the run length (for example `aaabbc` becomes
`a3b2c1`), and decode the encoded form back to the original string.
Run lengths may have more than one digit, so `decode` reads all
consecutive digits after each character.

## Run

```bash
python3 day-30/run_length_encoding.py
```

The script runs a few `assert` self-tests, including round-trip checks
that `decode(encode(text)) == text`.
