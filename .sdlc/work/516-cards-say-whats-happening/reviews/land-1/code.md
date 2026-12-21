VERDICT: PASS

The only conflict was in `tests/test_board.py`, and it is resolved correctly. 514 had deleted `test_rounds_are_labelled_b_and_landings_l`, and the deletion was kept. The one assertion this change had added to it (the `P<k>` label) is still covered by `test_a_patching_card_says_patching_now`, which runs `roundRows` under node and asserts the labels `B1, P1, P2, L1`.

I found nothing Critical or Required in the diff from `36e715d5`:

- **Requirements:** R1–R16 each have code and a test. R17 and R18 are `checks.md` sections, recorded as passing in `build/land-accept.md`. I did not run them. R19's `setup.json` entry is in the diff.
- **Deploy handover:** the exit code alone decides `waiting`. The handover list comes only from the base config read before the merge, and the person's command is read only from the kept tails and never run.
- **Patch rows:** `entry["patching"]` sits beside `progress`, so `column()`, `land_stop` and `status` read what they read before.
- **Earlier nits:** F1–F7 were already disposed `minor`, so I don't raise them again.

## Notes

- Done well: `waiting` is its own state, so a reader that only checks for "not done" still stops on it. The five ask-record patterns moved to `run_records.py` instead of being copied, and a test compares the two readers on the same fixtures.
- There is no `build/land-1.gate.md` in the change folder, so I have no full-suite result for the rebased commit. `build/round-1.gate.md` is PASS, but it predates the rebase. My verdict rests on that record, `land-accept.md` and the named tests below.
- Ran, in the foreground, on one worker (all passed):
  - `uv run --group dev pytest -q -n 1 tests/test_board.py tests/test_deploy.py tests/test_modules.py tests/test_config_resolution.py tests/test_status.py -k "patch or waiting or handover or deploy or ask_record or records or PRECEDENCE or next_action or page_labels or setup"`: 149 passed, 19 skipped.
  - `uv run --group dev pytest -q -n 1 tests/test_train.py tests/test_autopilot.py tests/test_defaults.py -k "waiting or deploy_said or setup_record or architecture"`: 14 passed.
  - `uv run --group dev pytest -q -rs -n 1 tests/test_board.py -k "patch or waiting or handover or deploy"`: 52 passed, 19 skipped. The skip reasons shown are state pairs that set different stages.
  - `uv run --group dev pytest -q -n 1 tests/test_modules.py`: 180 passed.
