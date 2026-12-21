VERDICT: PASS

Every requirement, R1–R19, has a test or an acceptance check that depends on the change. I found no test that can't fail, and the named tests I ran passed.

- **R1–R7:**
  - The handover key's default, its kept list and each bad value are pinned.
  - `waiting` versus `stopped` and `done` is covered, including the timeout and a deploy that can't start.
  - The person's command is read only from a handover's kept tail.
  - A real close shows the record, the refusal of the next close, `deployed`, and that the command is never run.
  - A change can't turn on its own handover.
  - `deploy_line()` and `status` have the `waiting` rows.
- **R8–R10:** the card and drawer run under node. The train stops and autopilot ends its run at a waiting deploy. The train's words are pinned to `deploy_line()`'s. The existing deploy tests are only added to.
- **R11–R16:**
  - The patch rows are read over each record state.
  - The ask patterns are pinned against `read_patch_ask()`.
  - The live step is checked for each record state.
  - The `P` cells, the `patching ·` line and the ids-only builds line run under node.
  - The next step has two `PRECEDENCE` rows, checked against every overlapping state. No `BOTH` entry is needed, because the patching text simply wins over each lower state.
- **The conflict resolution:** dropping `test_rounds_are_labelled_b_and_landings_l`, which the base had already deleted, loses no coverage. `test_a_patching_card_says_patching_now` asserts the labels `B1, P1, P2, L1`.

## Notes
- NIT: tests/test_board.py:300: R15 names long words for both D6 and R1, but the fixture's ledger gives words to D6 only, so nothing shows a direction's words stay off the card {tests S low}
- **Landing gate record:** there is no `build/land-1.gate.md` in the change folder. `runs/land-times.jsonl` shows a 434 s `gate` step for land round 1, but I couldn't read its result or test count. The only record there is `build/round-1.gate.md`: `GATE: PASS`, `./check.sh --round`, exit 0.
- **`checks.md`:** I ran neither check. `build/land-accept.md` records both passing in the latest attempt, by the train, on build `5e1324c6`.
  - *The docs name the handover* should fail if the words are removed from the docs.
  - *The supervisor reads a handover as the person's* should fail if the `orienting.md` line moves or is reverted.
- **Tests I ran:**
  - A `-k` filtered run over `test_board.py`, `test_deploy.py`, `test_config_resolution.py`, `test_status.py`, `test_modules.py`, `test_train.py` and `test_autopilot.py`: 175 passed, 19 skipped.
  - Thirteen of the change's new tests, named one by one: 22 passed.
  - `tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step`: 264 passed, 87 skipped. The skips are state pairs that can't overlap.
