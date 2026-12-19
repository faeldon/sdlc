# 477-ansi-c-citation-matches — entries

## [2026-12-20-2] [idea] Read `$'…'` words by ANSI-C rules in `_split()` and `_still_open()`

Left undone by 477-ansi-c-citation-matches, carried forward when it landed: `_split()` and `_still_open()` read a `$'…'` word as a `'…'` one, so a `\'` inside it (`$'it\'s'`) closes their quote early: a call holding one may be split at the wrong place, or kept whole as an open quote, and a citation of it read on past its line. The key (477) reads it right; the splitting doesn't.
See .sdlc/work/477-ansi-c-citation-matches/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-3] [idea] Keep a recorded call on one line when it holds a `splitlines()` break character

Left undone by 477-ansi-c-citation-matches, carried forward when it landed: A `$'\u2028'`, `$'\x85'` or `$'\x1c'` the harness decoded holds a character `str.splitlines()` breaks a line at, so the record writes the call over two lines and reads it back with a newline there. Rare; a citation of it would not match.
See .sdlc/work/477-ansi-c-citation-matches/notes.md in its commit.
Raised 2026-12-20.
