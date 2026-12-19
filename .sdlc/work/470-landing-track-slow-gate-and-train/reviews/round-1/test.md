VERDICT: PASS

Each outcome has a test that fails without it, and the gate record is green (`Exit: 0`, `./check.sh --round`). I read the gate record and ran only the named tests, in the foreground. I found no test that can't fail.

- **Build step, own `SINCE:` (R1):** `test_gate_build_records_its_own_landing_step` sets `SINCE` to a stale value, runs `gate --land --build`, and asserts the step is `build` with a new `SINCE`. It also asserts that the earlier plain gate left a `gate` row in `land-times.jsonl`, so the two times stay apart. The existing pin tests cover `LAND_STEPS` and its pinned copy in `factory_records.py`.
- **Board label and position (R2):** the `build` entries added to `LANDS` and `LABELS` feed the parametrised `test_a_landing_card_shows_its_landing_track`. They prove the card sits at the gate's position and reads `slow gate`.
- **Lower changes in a train (R3):** `test_a_trains_lower_changes_show_its_gate_and_build` drives a train of three to the tip's gate, then to its build. At each step it checks that all three changes record the step with `TRAIN: k of 3`.
- **Bisect prefix (R4):** `test_a_bisected_gate_marks_only_its_prefix` first resets change 1 and the tip to `wait`. It then gates prefix 2 and checks that change 1 reads `gate` and the tip is still `wait`.

## Notes
- NIT: tests/test_train.py:4253: no test checks that `build` is in `LAND_TIMES_STEPS`, which a typical-time lookup for `build` would depend on. A one-line assertion on a `build` row's typical time would pin it. {tests S low}
- NIT: plugins/factory/scripts/landing.py:3707: `train_gating` skips a change whose `land-step.md` is a stop or eject, and no test names that skip. It does the same for an unstacked or missing-checkout change. Only the bisect prefix case is tested. {tests S low}
- Tests I ran: the three new train tests plus the board landing-track tests. `uv run --group dev pytest -q -n 2 tests/test_train.py tests/test_board.py -k "own_landing_step or lower_changes_show or bisected_gate_marks or landing_track"` gave 19 passed.
- `checks.md` is absent, and nothing in this change needs one.
