---
id: 276
slug: stop-on-agent-ledger-edit
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 276 — A factory run stops when an agent edits decisions.md or spec.md · plan

> The builder's plan for a Tier 1 change whose Approach reaches past a couple of files.

## Files to change

- `plugins/factory/scripts/factory.py`: `WATCHED` (`decisions.md`, `spec.md`, and the stop record
  itself) and `EDITED` (`runs/edited.md`); `watched_texts()` reads them before and after a session;
  `session_edits()` compares them and writes the vouched record (`_vouch()`, as a park is) and a
  `runs/<file>.<session>.before` copy of each file as it was, written over anything there and named
  on the record's `COPY:` line; `edit_problems()` reads the record back as problems, offering the
  copy only while its hash is the record's `WAS:` (round 1's kept change). `cmd_agent()`
  takes the texts just before `_claude()` and again right after it, before any script write
  (`_file_draft()`, the reply, `record_answer()`), for the roles that edit (`EDITS_ROLES`: builder,
  resolver), and emits a `problem` naming the file on a change.
- `plugins/factory/scripts/run_state.py`: `loop_state()` adds `edit_problems()` to its problems: a
  `stop`, way `rerun`, never mendable.
- `plugins/factory/scripts/landing.py`: `land_verdict()` adds them too, so a landing stops on it.
- `plugins/factory/scripts/factory.py`'s `RECORD_GLOBS` holds `runs/edited.md`, so `land` refuses
  a forged one (`forged_records()`).
- `tests/test_factory_edits.py` (new) and `tests/test_factory_loop.py`: the tests below.
- `plugins/factory/README.md`: the record in *What it leaves in the change's folder*; `AGENTS.md`'s
  sentence on what `verdicts` reads; `run_state.py`'s docstring likewise.

Reused: `_vouch()`, `vouched()`, `_record_digest()`, the `_claude()` stand-in tests use.

## Work order

1. A builder session that edits `decisions.md` stops: `agent` emits a problem naming the file,
   writes `runs/edited.md`, and `verdicts` reads a `rerun` stop. Then `land-verdicts` likewise.
2. A session that leaves them alone writes nothing; the script's own writes between sessions
   (`move`, `write-spec`) never trip the next one, since only what changes during a session is
   read.
3. A later session that removes or rewrites the record is itself a stop; a record the script
   didn't write is a stop too.
4. README.

## Tests

- `test_a_builder_session_that_edits_the_ledger_stops_the_run`: Outcome 1 (decisions.md): the
  problem, the vouched record, the `.before` copy, `verdicts`' `rerun` stop.
- `test_a_builder_session_that_writes_the_spec_stops_the_run`: Outcome 1 (spec.md, created).
- `test_a_reviewer_is_not_watched`: the Constraint: only the roles that edit are watched.
- `test_the_script_s_own_writes_never_trip_the_next_session` (`write-spec`, an answer) and
  `test_move_never_trips_the_builder_s_next_session` (`move`, in `test_factory_loop.py`): Outcome 2.
- `test_a_session_cannot_clear_the_stop`: removing the record is an edit; a forged one is a stop
  and is in `RECORD_GLOBS`.
- `test_a_landing_stops_on_an_agent_s_edit`: `land-verdicts`.
- `test_a_copy_the_agent_placed_is_never_the_restore_source`: a copy planted ahead of the script,
  or rewritten after, is never offered; the stop names the `WAS` digest instead.

## Rollback

`git revert` covers it. A `runs/edited.md` left in a change's folder by a run would stop that run
under the reverted script no more: the file is then inert, and the person removes it.
