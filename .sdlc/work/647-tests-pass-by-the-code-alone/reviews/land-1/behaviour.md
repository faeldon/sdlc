VERDICT: PASS

The remaining `reset --keep` strings in `train.py` don't name a worktree path. They are docstrings, or they run inside the tree and print no `-C`. So the quoting is complete.

## Notes

- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The spec names no end-to-end command. The closest path is the new test, which exercises the printed way-on and `undo` commands.
- I didn't re-run the 200-run loops. They are the builder's evidence in `build/round-1.md`, which also says none of the three named tests is still flaky, so the change edits none of them. That finding matches the intent's open question. The gate record `build/land-1.gate.md` is PASS, from `./check.sh --remote`, exit 0.
- The 619 red is a fourth test, `test_autopilot_run_lands_a_seed_through_real_subprocesses`. It is out of this change's scope and is recorded as a seed in `notes.md`.

## Evidence

I ran two tests with `uv run --group dev pytest`: `tests/test_train.py::test_a_printed_reset_quotes_a_tree_holding_a_space` and `tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo`. Both passed (2 passed in 1.75 s).

The new test checks that each printed `git -C <tree> reset --keep` command quotes a path holding a space. It covers the `stop` and `eject` way-on texts. For the recorded `undo`, it checks that `shlex.split` returns the original path. The diff touches `plugins/factory/scripts/train.py`, in `_left_way_on`, `_rounds_way_on` and `_bring_up_behind`, and adds `tests/test_train.py`. The change to the printed wording is only the quoting of the tree path.
