DECISION: READY

**Why:** By the reviewers' account all eleven requirements are built and tested. Round 2 is `VERDICT: PASS` from all four reviewers, the nine changes the arbiter kept from round 1 were made, and the round-2 gate (`./check.sh`) is green. What is left is a few low-value nits recorded in `findings.md`, and the approved spec settles both open defaults.

**Open items:** none. No CHANGE is unresolved, and there is no `notes.md`, so there are no undone items to dispose of.

**Decisions to confirm**

- SETTLED: D1: The approved spec's edge case says a file whose kind `symbol_spans()` doesn't know (TOML, YAML) has no spans, reads `mentioned only` and never holds by itself. The build follows it with `DATA_SUFFIXES` in `factory.py`, which treats JSON as the same kind of data file.
- SETTLED: D2: The spec's edge case requires a path git can't read to show as `unread` and to hold, so the field carries an approved behaviour. R1 and R7 leave the join between paths open, the spec's Design says core reads none of `overlap`, and `wait_text()` joins with ` | `.

**For the person at ship**

- **Look first at the hold rule** in `plugins/factory/scripts/factory.py`: `waits_on()`, `overlap_of()` and `symbol_spans()`. Then read `held_question()` for the new `yes`-first form.
- **Binary and non-UTF-8 files:** a shared one always reads `unread` and so always holds, whatever the texts name. The spec's `unread` case was written about git failing.
- **Sensitive marker:** an `unread` path also loses its `; sensitive` marker, although R7 marks every sensitive path.
- **Multi-line decorators:** the behaviour check found that a span leaves them out, although the docstring says a span starts at the decorators above it. An edit inside one would not count as the same code.
- **Doc wording:** the build skill omits that an `unread` path also holds. The factory README leaves out the "names a symbol, untouched" measure.
- **Not exercised live:** the spec's person's check, a real `/sdlc-factory:build` dialog, was not run. The seed form of the question was exercised only by tests.
- **Approved interface:** `start`'s `hold.first` and the narrower `hold.on` are built as the approved spec describes them (R8, R9 and *Contracts touched*).

- IMPACT: patch — `start` now offers a hold first only for `depends_on`, the same code or an unreadable path, and shows each overlap's measure. Nobody has to do anything differently, and the hold can still be typed.
