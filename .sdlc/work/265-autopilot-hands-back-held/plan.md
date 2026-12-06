# 265 — Plan

> How the change is built: the files it touches, the order of its slices, the tests that prove
> it, and what a revert wouldn't undo.

## Files to change

- `plugins/factory/scripts/autopilot.py`: `finish()` runs `commands("finish")` (the existing
  `factory.py stage <NNN> test`, the supervisor's step 3) before returning a hold; a new
  `hand_back()`, called first in `end_run()`, retries that move for any held change whose last
  reading (`mine["reading"]["next"]`) is `done` and whose intent is still at `stage: build`, and
  notes it in the change's `runs/autopilot.md` (`note()`). Reuses `run_all`, `run_step`,
  `commands`, `_failed`, `note`, `factory.frontmatter`.
- `plugins/factory/scripts/landing.py` (round 1's review): `land_signals()` adds a `held` signal
  kind (`SIGNAL_KINDS`) for each `held:` line autopilot's `hold()` wrote in the change's
  `runs/autopilot.md` (`autopilot_holds()`), so a handed-back change never reads `clear` and its
  landing's WAIT always asks.
- `tests/test_autopilot.py`: four tests on the existing `Steps` stand-in, with `stage` run for
  real through `factory.cmd_stage`.
- `plugins/factory/README.md`: one sentence under *What it holds*.

## Work order

1. The hold's move: a held READY change ends at `stage: test` and `factory.ready()` (what
   `land-check` reads) lists it; a held change stopped before its decision stays at `build`.
2. The landing's signal: `land-check` gives the handed-back change a `held` signal, `clear`
   false.
3. The end-of-run pass: a hold whose move was refused is moved as the run ends, and noted.

## Tests

- `test_a_held_ready_change_is_handed_back_at_stage_test`: Outcome 1 and 3; still held, never
  landed (Outcome 2); `land-check` gives it a `held` signal and `clear` false.
- `test_a_held_escalate_is_handed_back_at_stage_test`: D1, a held ESCALATE moves too.
- `test_every_signal_has_a_kind` (extended): the `held` kind is reached.
- `test_a_held_change_whose_run_is_not_done_stays_at_build`: the Approach's "isn't done stays".
- `test_the_run_s_end_hands_back_a_held_change_it_missed`: Outcome 1's run's-end pass.

## Rollback

Nothing outside git: the move writes only the change's own `intent.md` `stage:` line, in its
worktree. A revert restores the old behaviour; a change already moved is moved back by
`factory.py stage <NNN> build`.
