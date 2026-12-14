# 378-mid-run-findings — entries

Retire 2026-12-10-14: taken in by 378-mid-run-findings
Retire 2026-12-14-28: taken in by 378-mid-run-findings

## [2026-12-15-3] [idea] Stop when an agent removes a direction told during its session

Left undone by 378-mid-run-findings, carried forward when it landed: `session_edits()` compares each watched file's text as the session started with its text as it ended. A builder that removed a direction `tell` wrote mid-session, putting back exactly the text its session started with, reads as no change at all, so the direction is lost without a stop. Closing it needs the records ledger's length (or the newest person's-write row for the change) noted when the session starts, and a stop when a row was added during the session but the ledger ends where it began. Out of R3's scope; follow-up.
See .sdlc/work/378-mid-run-findings/notes.md in its commit.
Raised 2026-12-15.

## [2026-12-15-4] [nit] Clear BASH_DEFAULT_TIMEOUT_MS and BASH_MAX_TIMEOUT_MS in the bash-timeouts test before it runs

Left undone by 378-mid-run-findings, filed as a nit when it landed: pre-existing: tests/test_machine.py:2414: `test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]` and `[host2-told2]` fail when `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set in the shell running the tests, as in an agent session. The test doesn't clear them first.
See .sdlc/work/378-mid-run-findings/notes.md in its commit.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 378-mid-run-findings
