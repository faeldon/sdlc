# 401 — Plan

> How the change is built, written after reading the code: the files it touches, the order of its
> slices, the test that proves each outcome, and what a revert wouldn't undo.

## Files to change

- `scripts/factory_records.py`: `in_train(folder)`, whether `runs/land-step.md` names a train
  place (`TRAIN:`), read with `read_land_step()`; `upgraded(folder)`, whether any
  `build/round-<P>.upgraded.md` exists (`UPGRADED_FILE_RE`); `cost()` reads the file as bytes and
  parses each line with `json.loads()`, so a line that won't decode is a `ValueError`, counted
  unknown like a line that won't parse.
- `plugins/factory/scripts/factory.py`: `run_cost()` reads the same way, so the pinned pair stays
  in step.
- `scripts/factory_records.py` also takes `TRAIN_RUN_LOCK`, the board's pinned copy of
  `landing.py`'s name, moved here so `sdlc.py` and the board share one copy (the pin test now
  reads it here).
- `scripts/sdlc.py`: `train_run_held(home)`, the read-only lock try moved
  from the board, built on the existing `_ticket_alive()` (opens read-only, never creates, lets
  a free lock go); `needs_of()` reads a new `loop_idle` at `test` or `shipped`
  (`landing loop not running: rerun /sdlc-factory:land NNN`), so `column()` puts the card under
  Needs you with no rule of its own; `cli_status()` sets `loop_idle` on an in-flight train
  landing, trying the lock once a reading and only when such a change is met.
- `scripts/board.py`: `train_run_held()` calls `sdlc.train_run_held()`; `TRAIN_RUN_LOCK` is
  `sdlc`'s (still pinned to `landing.py`'s); `_mark_unattended()` becomes `_mark_loops()`: with the
  lock held it marks `unattended` as today, with it free it sets `loop_idle` and rereads the
  card's `needs`, `answered`, `next` and `column`; `_entry()` sets `in_train` and `upgraded`;
  `next_action()` names the idle loop after a stopped landing and before a landing under way, and
  for an upgraded Tier 2 at `plan` names `/sdlc-factory:build NNN` before `/sdlc:spec`;
  `_spec_progress()`'s docstring gains the recheck sentence (nit 2026-12-08-34).

Reused: `factory_records.landing()` (in flight), `read_land_step()`, `_ticket_alive()`,
`git_common_dir()`, `needs_of()` and `column()` unchanged in shape.

## Work order

1. **Cost decode.** Test: a `costs.jsonl` with a `\xff` line, read by both copies, equal, that
   line unknown. Then the two readers.
2. **Upgraded run's next step.** Test: a Tier 2 factory card at `plan` with
   `build/round-2.upgraded.md` never reads `/sdlc:spec`, and names `/sdlc-factory:build`; a
   `PRECEDENCE` row. Then `upgraded()`, the entry field and `next_action()`.
3. **Idle loop.** Tests: a train card in flight with no lock is under Needs you, its next step
   naming `/sdlc-factory:land`; held, it stays under Landing, unattended; `status --json` puts it
   in the same column both ways; a `PRECEDENCE` row. Then the lock move, `needs_of()`, the board's
   mark and `cli_status()`.
4. **Docstring nit**, `AGENTS.md`'s board paragraphs where they name `train_run_held()`, and
   `docs/REFERENCE.md`'s board paragraph (the host-facing word on a train card with no loop).

## Tests

- `test_a_cost_file_with_a_byte_that_wont_decode_reads` (tests/test_board.py): outcome 3.
- `test_an_upgraded_run_at_plan_names_the_factory_build`: outcome 2.
- `test_a_train_with_no_loop_running_needs_you` and the held case in it, plus a `status --json`
  check: outcome 1.
- The existing 167 tests (`unattended`, no probe without a train, nothing created) keep passing.
  `test_a_train_of_three_shows_its_step_place_and_wait` now holds the run lock, as the loop it
  pictures does: without it, its cards are rightly under Needs you.

## Rollback

Nothing outside the code: the board and `status` write nothing. `git revert` undoes it all.
