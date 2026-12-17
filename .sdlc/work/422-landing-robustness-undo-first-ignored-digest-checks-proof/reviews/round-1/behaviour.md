VERDICT: PASS

## Notes
- **End-to-end path:** the Approach names no single command, so I ran the change's own five new tests, which drive the real paths in scratch repos. All five passed:
  - A `train --begin` killed right after a far-behind branch moves leaves `moved.from` and `moved.undo` in the train state. `--stop` shows the undo, and running it restores the original commit with the work still there.
  - A change that already had a landing commit is moved by the next begin, and `--stop` puts it back at its commit from before the move.
  - A gate that writes only base-ignored output passes and the file stays. A gate that writes an unignored file still fails with `changed: gate.log`.
  - A base-ignored file written after the build leaves `accept_build()`'s digest unchanged. An unignored file changes it.
  - The arbiter's brief carries the same `checks.md` clause as the code reviewer's and the approver's.
- **Ejection** goes through the same `_put_back()` and `_back_to()` as stop. I read that and didn't run a separate far-behind ejection.
- **A far-behind change with no landing commit before its move** isn't reset to its pre-move commit. `--stop` shows `moved_undo` instead. This differs from the Outcome's plain wording, but it's already recorded as open default D1 in `decisions.md`, so I don't raise it again.
- **checks.md:** the change folder has none, so there is no acceptance check to predict.
- **Suite:** `build/round-1.gate.md` records `./check.sh` passing on this build. I didn't run it again.
- **Commands that didn't run:** two read-only `grep`/`sed` commands exited 75 because the machine's slots stayed short. I read the same code another way, and the verdict doesn't rest on either.

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_gate.py::test_a_gate_leaves_out_what_the_base_ignores tests/test_skills.py::test_the_arbiter_counts_a_checks_md_proof tests/test_land.py::test_the_accept_digest_leaves_out_what_the_base_ignores tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move
```
