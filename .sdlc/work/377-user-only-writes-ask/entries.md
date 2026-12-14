# 377-user-only-writes-ask — entries

## [2026-12-15-1] [nit] COMMAND_RE misses a typed command recorded with command-message first

Left undone by 377-user-only-writes-ask, filed as a nit when it landed: pre-existing: scripts/metrics.py:292: `COMMAND_RE` only matches an entry that starts with `<command-name>`. A non-`sdlc` command written `<command-message>` first is therefore not counted as a command, and its tags may be counted as the person's words.
See .sdlc/work/377-user-only-writes-ask/notes.md in its commit.

Theme: metrics
Paths: scripts/metrics.py
Cost: S
Value: med
Raised by: 377-user-only-writes-ask

## [2026-12-15-2] [nit] Clear inherited Bash timeout variables in the sessions timeout test

Left undone by 377-user-only-writes-ask, filed as a nit when it landed: pre-existing: tests/test_machine.py:2402: `test_a_sessions_bash_timeouts_make_room_for_the_wait` doesn't clear inherited `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS`, so it fails in a builder session (from `notes.md`; I didn't rerun it).
See .sdlc/work/377-user-only-writes-ask/notes.md in its commit.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 377-user-only-writes-ask
