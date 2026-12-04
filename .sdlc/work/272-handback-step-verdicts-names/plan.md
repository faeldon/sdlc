# 272 — Plan

> How the hand-back becomes a step `verdicts` names: the files it touches, the order it is built
> in, and the tests that prove it.

## Files to change

- `plugins/factory/scripts/run_state.py`, `loop_state()`: the `elif decision:` branch names
  `handback` while `stage == "build"` (the stage it already reads from `intent.md`), else `done`.
  Nothing new is read: the stage is the change's own file, and `verdicts` still writes no stage.
- `plugins/factory/scripts/factory.py`, `STEPS`: add `handback`, so the README's table test
  (`tests/test_factory_park.py`) holds it to a row.
- `plugins/factory/README.md`, *The loop's states*: a `handback` row (stage `build`, moved on by
  `factory.py stage <NNN> test`, bounded by the supervisor's next step), and `done`'s stage `test`.
- `plugins/factory/skills/build/SKILL.md`, Step 3: a `handback` bullet that runs `stage <NNN> test`
  and then asks `verdicts` again, which says `done`; `done` goes to Step 4 (report). The old
  numbered "3. Hand it back." item goes, since the loop names it now.
- `plugins/factory/scripts/autopilot.py`: `handback` is taken as `done` is (`finish()`, which holds
  or answers and runs `stage test`), and is kept out of the "named twice" guard as `done` is.
- `scripts/board.py`: a step record saying `handback` sits past the track, as `done` does.

Reused: `factory.change_tier()`/`frontmatter()` reading already in `loop_state()`; `finish()` in
autopilot; `cmd_stage` for the move.

## Work order

1. `loop_state()` + `STEPS` + README row, with the two readings tested (build → `handback`,
   test → `done`).
2. Build skill's step, with `test_skills.py` pinning the `handback` bullet and its `stage` command
   (and the existing split on "3. **Hand it back.**" moved to the new anchor).
3. Autopilot takes `handback` (test in `tests/test_autopilot.py` that a `handback` reading runs
   `finish`).
4. Board reads a `handback` step as finished (test in `tests/test_board.py`).

## Tests

- `test_factory_loop.py`: a decision at `stage: build` reads `handback`; after `cmd_stage(... "test")`
  it reads `done`. (Outcome 1, 3)
- `test_skills.py`: the build skill names `handback` and runs `stage <NNN> test` under it. (Outcome 2)
- `test_autopilot.py`: a `handback` reading is finished like `done`. (Outcome: autopilot reader)
- `test_board.py`: a `handback` step fills the track. (Outcome: board reader)

## Rollback

Nothing outside git: `git revert` undoes it. A change left at `stage: build` by an older run reads
`handback` after this lands, which is the point.
