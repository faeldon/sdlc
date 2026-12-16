# 407-train-reading-asks-git-less — entries

Retire 2026-12-16-15: taken in by 407-train-reading-asks-git-less

## [2026-12-17-3] [nit] make test_a_sessions_bash_timeouts_make_room_for_the_wait delenv both Bash timeout variables first

Left undone by 407-train-reading-asks-git-less, filed as a nit when it landed: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` (`host0`, `host2`) fails inside a factory builder session. The session sets `BASH_DEFAULT_TIMEOUT_MS=420000` and `BASH_MAX_TIMEOUT_MS=900000`, and the test only sets the variables its case names, never `delenv`-ing the rest, so it reads the session's raised values. It passes with both unset. This change touches nothing in its path. The fix is for the test to `delenv` both before it sets its own.
See .sdlc/work/407-train-reading-asks-git-less/notes.md in its commit.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 407-train-reading-asks-git-less
