VERDICT: PASS

I found no Critical or Required findings. The gate record `build/round-1.gate.md` is green. I ran no tests myself.

Each Outcome has code and a test that would fail without it:
- **Build step:** `cmd_gate()` records `build` when `--build` is set and `gate` otherwise. `build` is added to `LAND_STEPS` in `factory.py` and in the pinned copy in `factory_records.py`. `test_gate_build_records_its_own_landing_step` checks the step, its fresh `SINCE:` and the separate `gate` row in `land-times.jsonl`.
- **Board label and position:** the board puts `build` at the gate's position (`LAND_AT` 2) and labels it `slow gate`. `build` is also in `LAND_TIMES_STEPS`, so its typical time comes from its own rows. The parametrised `LANDS` and `LABELS` tables in `tests/test_board.py` cover both.
- **Changes below the tip:** `landing.train_gating()` writes the step, with its own `TRAIN: k of n`, onto each live, stacked change before the gated one. `test_a_trains_lower_changes_show_its_gate_and_build` shows `gate` and then `build` on all three changes of a train.
- **Bisect prefix:** the prefix is `live[:index]`, so changes after the gated one are untouched. `test_a_bisected_gate_marks_only_its_prefix` pins this.
- **Pinned copies:** `train_gating` joins `LANDING_NAMES` in `tests/test_modules.py`. The `LAND_STEPS` copies stay in step. The existing pin tests cover them.

## Notes
- **Skipped changes:** `train_gating` leaves alone any change whose record is `stop` or `eject`, whose worktree is gone, or that isn't stacked. That matches the Outcome's "closed, ejected or not yet stacked is left as it is".
- **Constraints kept:** `train_gating` is called only from the `land` branch of `_gate_step`. `RUN_STEPS` is unchanged. `land-step.md` stays unvouched.
- **Done well:** the plan records why `_record_land()` is written from the gating `root` (the `STEP_GIT_BOUND` limit). The docstring explains why that is safe.
- **Docs:** `docs/REFERENCE.md` names the slow gate and the lower changes.
- **Tests:** I read them but ran none.
- NIT: plugins/factory/scripts/landing.py:3706: `train_gating` reads `land-step.md` and checks `is_dir()` after the read. Checking `mine.is_dir()` first would be clearer. {style S low}
