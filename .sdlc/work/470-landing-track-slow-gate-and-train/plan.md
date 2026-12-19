# Plan — 470 landing track: slow gate, and every change in a train

> Written after reading `factory.py`'s `_gate_step()`/`_record_land()`, `landing.py`'s train
> reading (`_train_gate()`, `_train_build()`, `_train_waits()`, `_stacked()`), `board.py`'s
> landing track and their tests.

## Files to change

- `plugins/factory/scripts/factory.py`: `_gate_step()` records `"build" if build else "gate"`,
  then, for a landing in a train, calls `landing.train_gating()`; `LAND_STEPS` gains `build`, its
  comment says so.
- `plugins/factory/scripts/landing.py`: `train_gating(root, folder, step)`, beside
  `_train_waits()`: for the live changes before the gated one in the train's live order (the
  gated prefix is always `live[:k]` with the gated change its last, `_train_gate()` and
  `_train_build()`), each stacked (`_stacked()`), with its checkout (the train state's
  `worktree`) and whose record isn't a stop, `factory._record_land(root, <its folder>, step)`.
  Reuses `train_names()`, `train_live()`, `_stacked()`, `_record_land()` (which already writes
  `TRAIN: k of n` and the replaced step's `land-times.jsonl` row).
  *As built:* the plan first had `_change_checkouts()` and a `_rebasing()` test per change, and
  `_record_land()` in each change's own checkout; that put a train of three's steps 3 git calls
  over `STEP_GIT_BOUND` (`test_a_green_train_of_three_gates_once`). The state's `worktree` needs
  no git; no change in the prefix is mid-rebase (the reading stops on a rebase before naming a
  gate); and `_record_land()` reads only the train state (git common dir) and the base branch's
  `[land]` from its `root`, the same from any checkout, so it is written from the gating `root`.
- `tests/test_modules.py`: `train_gating` joins `LANDING_NAMES`, the train's entries
  `factory.py` calls.
- `scripts/factory_records.py`: the pinned `LAND_STEPS` gains `build`.
- `scripts/board.py`: `LAND_AT["build"] = 2`, `LAND_LABEL["build"] = "slow gate"`, and `build`
  in `LAND_TIMES_STEPS`, so its typical time comes from its own `land-times.jsonl` rows, never the
  gate's records.
- `docs/REFERENCE.md`: the landing track's list names the slow gate, and that a train's changes
  below the tip show its gate.
- Tests: `tests/test_board.py`, `tests/test_train.py`.

## Work order

1. **The build step and its label.** `LAND_STEPS` (both copies), `LAND_AT`, `LAND_LABEL`,
   `LAND_TIMES_STEPS`; `_gate_step()` records `build`. Tests: the board's `LANDS`/`LABELS`
   tables gain `build` (the parametrised track test proves position and label); `gate --land
   --build`'s own test asserts its record says `build` and that a `gate` before it leaves a
   `gate` row in `land-times.jsonl`.
2. **The train below the tip.** `train_gating()` and its call. Test: a train of three driven to
   its tip's gate; after `gate --land` on the tip, changes 1 and 2 read `gate` with `TRAIN: 1 of 3`
   and `2 of 3`; then driven to the build, they read `build`.
3. **A bisect prefix.** Test: a check red only with change 3, driven to the bisected gate at
   prefix 2; after it, change 1 reads `gate` and change 3 does not.

## Tests

- Outcome 1 (build step, own `SINCE:`, in `LAND_STEPS` and the pinned copy):
  `test_gate_build_records_its_own_landing_step` (train), the existing pin tests
  (`test_the_landing_step_record_is_a_pinned_copy`, `test_factory_land_steps_match_the_boards_track`).
- Outcome 2 (board label `slow gate` at the gate's position, times apart):
  `test_a_landing_card_shows_its_landing_track[build]`, and the row in
  `test_gate_build_records_its_own_landing_step`.
- Outcome 3 (every live stacked change below the tip): `test_a_trains_lower_changes_show_its_gate_and_build`.
- Outcome 4 (bisect prefix only): `test_a_bisected_gate_marks_only_its_prefix`.

## Rollback

Nothing outside the repo: `git revert` undoes it. Records already written with `STEP: build` on a
change in flight would then read as no landing step for a board without `build`; none outlives
its change.
