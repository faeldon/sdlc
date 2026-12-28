VERDICT: PASS

- FINDING: The intent assumed the three named tests were still flaky, but the builder traced each red to a fix that had already landed (622, 607 and 593). This change therefore edits none of the three tests. It adds the named causes and the 200-run loops, plus the `train.py` quoting fix. Bug 2026-12-28-5 can retire through `fixes:`.
- FINDING: The 619 red was `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses`, a fourth flaky test. It is outside this change's scope and needs its own seed. The build left it as an unticked line in `notes.md`.

## Notes

- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The spec names no end-to-end command beyond the printed way-on text. I ran the closest path, the change's own new test.
- I didn't re-run the 200-run loops, because they take 332 to 944 s each and the build report holds their results. I'm taking those counts from the report, not from my own run.
- The gate record `build/round-1.gate.md` shows PASS for `./check.sh --round --remote`, and I didn't run the gate again.

## Evidence

- I read `intent.md`, `build/round-1.md` and `build/round-1.gate.md`. The gate record is PASS, with exit 0.
- The diff against the base touches only `plugins/factory/scripts/train.py` (+5/−4) and `tests/test_train.py` (+26). In `train.py`, `_left_way_on()`, `_rounds_way_on()` and the `undo` string in `_bring_up_behind()` now use `shlex.quote(str(tree))`. The wording is otherwise unchanged, and `shlex` was already imported at line 70.
- `grep 'git -C {'` over `train.py` shows only these three quoted sites, so no printed git command with an unquoted tree remains. The bare `{tree}` in the "set them aside or discard them in {tree}" prose isn't a pasteable command.
- I ran `uv run --group dev pytest -q tests/test_train.py::test_a_printed_reset_quotes_a_tree_holding_a_space`. It gave 1 passed in 0.15 s. The report says the test failed before the fix and on each of three reverts, so it can fail.
- The causes for the three tests are named in the report with their evidence:
  - The 616 red was the stage key `792438d9fa810dc2`, the old `echo a | false` pipeline that 622 replaced.
  - The 607 red was the order of zsh `set -x` trace lines, which 607 fixed by sorting stderr's lines.
  - The 593 red was a wrong expected version in a test that skips on macOS.

I didn't check these causes against the records myself.
