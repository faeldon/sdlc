VERDICT: PASS

Both README changes kept from round 1 were made:
- `plugins/factory/README.md:959-961`: the config comment now says matches are also redacted "in the filed reply".
- `plugins/factory/README.md:1029`: the sentence "a pattern in it can be edited out by hand" is replaced with "The reply the record sits beside is filed with each match written the same way, and `defuse` rewrites one filed before the rule."

## Notes
- NIT: plugins/factory/scripts/evidence.py:655: `_blank_lines_dropped()` rewrites the whole `command` string on every newline, which is quadratic for a very long call. Calls are short, so this is cosmetic. {robustness S low}
- Done well: the README now matches the code's behaviour, and the wording follows the round-1 suggestion.
- I ran no tests or commands beyond reading the README diff and grepping it for "redact". I did not re-read `evidence.py`, so the nit is carried over from round 1 and not re-checked.
