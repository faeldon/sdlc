VERDICT: PASS

## Notes
- The spec names no command a person would run, so I ran the closest path: the change's own tests for the landing and the patch round.
- Check *A round's ownership in the README* has seven greps. I expect it to pass: I ran the same patterns against `plugins/factory/README.md`, and each matched. The two `-qF` lines are the `done` row of the patch-steps table and `with \`STOP-TREE:\``. The other five are the `-qzE` patterns.
- All twelve tests the spec names exist, in the files the spec gives for them.
- I did not run the whole suite. The gate record `build/round-1.gate.md` shows PASS for this round.

## Evidence
I read the gate record, `intent.md`, `spec.md` and `checks.md`. The gate (`./check.sh --round --remote`, Scope: round) passed with exit 0.

I ran the named tests myself with `uv run --group dev pytest -q -x` over `tests/test_patch_round.py`, `tests/test_land_base.py` and `tests/test_train_patch.py`, filtered with `-k` on the spec's test names and keywords. 47 passed and 159 were deselected, in 72 seconds. That covers:
- R1 and R2: the done and stop records hold their trees.
- R3 and R4: an edit after a round is named, and refused when it is not that round's.
- R5: a path two rounds changed lands with the later one.
- R6 and R7: taking in a stopped round's edits, and refusing them when they can't be taken in.
- R8: a round recorded before this change, and a tree git can't read, are never clean.
- R9: no batch clears itself over such an edit.
- R10: converted line endings are not an edit.
- R11: a round after a put-back takes in the stopped train round's edits.
