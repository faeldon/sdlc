# Notes

> What the build found on the way that this change doesn't do.

## Left for later

- [x] `_split()` and `_still_open()` read a `$'…'` word as a `'…'` one, so a `\'` inside it → seed: 2026-12-20-2
  (`$'it\'s'`) closes their quote early: a call holding one may be split at the wrong place, or
  kept whole as an open quote, and a citation of it read on past its line. The key (477) reads
  it right; the splitting doesn't.
- [x] A `$'\u2028'`, `$'\x85'` or `$'\x1c'` the harness decoded holds a character → seed: 2026-12-20-3
  `str.splitlines()` breaks a line at, so the record writes the call over two lines and reads it
  back with a newline there. Rare; a citation of it would not match.
