---
id: 654
slug: session-starts-written-whole
tier: 1
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T03:27Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-18
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-28-18]
---

# 654 — Parallel sessions record their starts without losing or tearing one

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses` went red on
the remote gate in 619's run (gate-mirror run 52042763539): the change ended `held`, not
`landed`, with "`runs/session-start.jsonl` isn't a record the script wrote: remove it, then run
this again; nothing was run", and passed on rerun. The cause is product code, not the test.

`record_session_start()` (`plugins/factory/scripts/factory.py:6367-6377`) reads the whole
`runs/session-start.jsonl`, appends a row, vouches the new text in the records ledger, then
`path.write_text()`s it: no lock across the read and the write, and a write that truncates first.
Only the ledger line itself is locked (`_append_ledger()`, `RECORDS_LOCK`). A change's reviewers
start together, in autopilot (`autopilot.py:946-948`, `together=True`) and in
`/sdlc-factory:build` alike, so two failures follow:

- **A torn read.** Another session's `_unvouched_refusal()` (factory.py:6351-6358, called from
  `cmd_agent` at 12113-12116) reads the file while a writer has it truncated or half written,
  finds no ledger line for that text, and refuses the session. Autopilot turns that into a hold;
  the person in `/sdlc-factory:build` is told to remove the file, which deletes every row. A probe
  with one writer and one reader refused 9 times in 14,085 reads.
- **Lost rows, silently.** Two writers read the same text and the last write drops the other's
  row; its file is still vouched, so nothing notices. In 6 local runs of the test the change's
  file held 6, 3, 6, 7, 6 and 5 rows against 7 sessions; five processes appending at once lost 76
  of 100 rows. A lost row makes a resumed session run on the config's model with no effort (454
  R5).

## Outcome

- Concurrent `record_session_start()` calls on one folder lose no row, and the file they leave is
  vouched: a test with 8 threads × 20 calls finds 160 rows and `vouched()` true (it fails today
  almost every time).
- A reader never refuses a file the script is writing: a test loops `_unvouched_refusal()` while
  others append and never gets a refusal (a stress assertion beside the dependable one above).
- An edited file is still refused: the existing test (`tests/test_factory_agent.py`, the edited
  `session-start.jsonl` refusal) stays green.
- `test_autopilot_run_lands_a_seed_through_real_subprocesses` also asserts the committed
  `runs/session-start.jsonl` holds a row for each new session (builder, each reviewer, approver),
  which fails today in about 5 runs of 6.

## Adds or removes

Adds a lock around one function's read-write and an atomic replace, reusing what is there
(`RECORDS_LOCK`, `_write_atomic()`). Nothing underneath would do it: the file is vouched whole at
each append (`scripts/run_records.py`, `SESSION_STARTS`), so it can't simply be opened for append
like the other `runs/` files.

## Affected

- **Area:** the factory's run records.
- **Files & components:** `plugins/factory/scripts/factory.py` (`_append_ledger()`,
  `record_session_start()`), `tests/test_factory_agent.py`, `tests/test_autopilot.py`.
- **Downstream:** every agent session's start record, which `session_start()` reads to resume a
  session on its model and effort; autopilot's holds; the build skill's parallel reviewers.
- **Contracts:** a record is a verdict only while the ledger vouches for it, so the vouch still
  comes before the write; the scripts run on Windows (any lock import stays inside its function).

## Constraints

- Fix the code that races, not the test: no retry, skip, longer timeout or `flaky` mark (647's
  rule).
- No change to the row, the ledger line or the file's format.
- A ledger that can't be locked within `RECORDS_LOCK_WAIT` still raises OSError and writes nothing,
  which callers already let pass.

## Open questions

- Re-check `vouched()` under the lock, or rely on the caller's earlier check? Recommended, not
  decided: re-check; one read, and it closes the gap between the caller's check and the write.
- Fix `cmd_open_seed`'s vouch-after-move order (factory.py:15022-15031) too? Recommended, not
  decided: no; it isn't this race, and it is left as a later nit.

## Approach

Test first. Split the lock out of `_append_ledger()` into a context manager, `_records_locked(root)`
(same lock file, wait and error); `_append_ledger()` becomes the lock plus the append. In
`record_session_start()`, under `_records_locked(root)`: read the file; if it exists and isn't
`vouched()`, raise OSError and write nothing; append the ledger line for the new text **without
taking the lock again** (calling `_vouch()` there would block on its own lock for
`RECORDS_LOCK_WAIT`, then raise, and the caller's `suppress(OSError)` would hide it, so a test
pins that the row is written); then `_write_atomic(path, text)` in place of `write_text`. The lock
serialises writers, so no row is lost; the atomic replace means a reader without the lock only
ever sees a whole version whose ledger line came first. Update the docstring to say appends are
serialised.
