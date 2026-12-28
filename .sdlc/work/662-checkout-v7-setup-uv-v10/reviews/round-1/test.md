VERDICT: PASS

The tests cover every outcome that belongs in the suite, and the two checks cover the rest.

- **Same commit across workflows (R3):**
  - `test_each_action_is_pinned_to_one_commit_across_the_workflows` reads the real `check.yml` and `gate.yml`. It would fail if either file still pinned an action to the old SHA, which is the exact gap #223 left.
  - `test_two_pins_of_one_action_are_refused` feeds `split_pins` a mixed set of pins and asserts it names only the split action. The set includes a local `./` action, which must be ignored. This proves the rule can fail.
- **`STEP_NAMES` fixture:** it now holds the new SHAs. The intent says nothing matches on them.
- **Pins and `prune-cache` (R1, R2):** these are acceptance checks in `checks.md`, not suite tests. Only a revert of the bump could fail them, so that is where they belong.
- **Gate:** `build/round-1.gate.md` records `GATE: PASS`, with `./check.sh` exiting 0 and the tree unchanged.

## Notes
- `tests/test_ci.py` run on its own: 5 passed. This was the only test command I ran.
- **Check "Every checkout and setup-uv pin is v7.0.1 and v10.4.2, and no old pin is left":** I expect it to pass.
  - The `grep -cF` counts are 2 in `check.yml` and 1 in `gate.yml`, which match the diff.
  - `grep -c …0` exits 1 on zero matches, but it feeds `grep -qx 0` in a pipe and `sh` has no pipefail. The exit comes from the last stage, so the check is sound.
  - Old SHAs now appear only in `tests/test_ci.py`, which the check doesn't grep. That file's fixtures are unrelated to the pins.
  - It would fail if anything were reverted.
- **Check "Each setup-uv step prunes its cache":** I expect it to pass (2 matches in `check.yml`, 1 in `gate.yml`).
- I did not run either check, per the rules.
