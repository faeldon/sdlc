All the runs are done and pass, so I'm writing up the review now.

VERDICT: PASS

The behaviour the spec describes held in every path I ran:

- The landing's writes empty an open memo (R1), and R1's test is in the `portable` selection.
- The four landing steps open one memo each, and a build round's gate opens none (R3).
- A host's check and a gate-slot wait both empty the memo (R4).
- A train of three that ejects prints the same readings and step results with and without the memos (R5).
- The step git count stays within `STEP_GIT_BOUND` (R6).
- Train paths for landing, ejecting, replaying a resolution, killed-and-resumed runs and `train --run` still pass.

## Notes

- **`checks.md`:** the change has none, so there were no acceptance checks to read. It has no `decisions.md` either.
- **Spec's Verification filter:** `-k "memo or git or step"` does not select `test_a_landing_gate_keeps_nothing_across_its_slot_wait`, one of R4's two tests, although the spec says the command runs R1–R6's tests. I ran that test by name and it passed. The wording is slightly wrong; the behaviour is not.
- **Git counts:** `notes.md` and the constant's comment give 395 without the memos and 149 with them, against a bound of 175. I confirmed the bound holds but did not re-measure either figure.
- **Existing tests:** the diff to `tests/test_train.py` is 257 lines added and none removed.
- **Suite:** I did not rerun it. The round's gate record, `build/round-1.gate.md`, is a PASS with `Scope: round`.
- **First test run:** my first `-k` run started from the change folder and collected no tests. I reran it from the worktree root, and that run is the one cited.

## Evidence

$ cd <path-to-clone>/.claude/worktrees/326-landing-step-memo && uv run --group dev pytest tests/test_train.py -q -n auto -k "memo or git or step"
$ uv run --group dev pytest tests/test_train.py::test_a_landing_gate_keeps_nothing_across_its_slot_wait tests/test_train.py::test_the_step_memos_change_no_step tests/test_train.py::test_a_driven_trains_steps_read_git_within_their_bound -v
$ uv run --group dev pytest -q -m portable tests/test_train.py
$ uv run --group dev pytest -m portable tests/test_train.py -k test_the_landings_git_writes_empty_the_memo -v
$ uv run --group dev pytest -q -n auto tests/test_train.py::test_a_train_of_three_lands_as_three_closes tests/test_train.py::test_a_red_tip_ejects_the_change_at_fault tests/test_train.py::test_train_run_records_each_step tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest tests/test_train.py::test_train_run_skips_the_resolver_on_a_replay tests/test_train.py::test_a_gate_ejected_resolution_is_replayed_on_the_next_stack tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes tests/test_train.py::test_a_train_resolution_is_reviewed_before_it_closes
$ git diff HEAD --numstat -- tests; git status --short
