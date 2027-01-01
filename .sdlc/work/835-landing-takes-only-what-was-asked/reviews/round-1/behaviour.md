VERDICT: PASS

## Notes
- `checks.md` doesn't exist, so there was nothing to read or predict.
- This is a Tier 1 change, so the Approach stands in for a spec. It names no person-run command beyond `train --begin --by person`. I used the change's own tests as the closest path.
- I didn't build a scratch repo and run the train by hand.
- Nothing went unrun.
- The round gate record, `build/round-1.gate.md`, is `GATE: PASS` (`Scope: round`). I didn't rerun it.

## Evidence
I read the diff against the base commit.
- **The refusal.** In `train.py`, `_train_begin()` now calls `asked_refusal()` for `--by person`. It runs after `way_refusal()` and before the base pull and any state write.
- **Naming the changes.** `asked_refusal()` names each change the last question's batch doesn't cover. It tells the person to ask again with `/sdlc-factory:land`.
- **No record, or one that won't read.** `read_shown()` returns `None`, so every change counts as uncovered and the begin refuses.
- **Subsets.** A subset of the batch still begins, because each named change only has to appear in the batch.
- **Other `--by` values.** `--by auto` and `--by autopilot` are untouched.
- **One helper.** `uncovered()` is shared with `way_refusal()`. That is the single reading of the batch the Approach asked for.
- **The rewrite.** In `landing.py`, `_relanded_by_person()` now also matches `by=person`. It returns `None` when the rewritten text equals the old text. That makes a second run a no-op. The `joined` rule is unchanged.
- **Tests.** I ran `uv run --group dev pytest -q tests/test_train.py -k "begin_by_person or relanded or outside or subset or unreadable"`. It gave 16 passed and 65 deselected.
- **Docs.** The diff touches `README.md`, `land/SKILL.md` and `REFERENCE.md`, as the Approach lists.
