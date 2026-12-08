VERDICT: PASS

## Notes

This landing round brings in nothing new to review for security. The rebase onto `ae1d52d6` had conflicts only in `tests/test_land.py` and `tests/test_train.py`. Each side had added its own tests at the end of the file, and the resolution kept both sides in full. The diff removes no line under `tests/` (I counted 0 removed lines). The code in `landing.py` and `skills/land/SKILL.md` is what round 3 passed.

Trust boundaries in the whole change, checked again:
- **Reviewer output becomes a fix request.** The CHANGE lines a landing reviewer kept come from a model, and `kept_at_landing()` offers them as the words for the builder's fix. `land_signals()` adds them as a `kept` signal, so a batch holding one can't approve itself. The person sees the offer and can accept it or edit it before `yes, with a change` sends it. A kept change gets one fix: once a fix has followed a kept round, `_fix_tried()` excludes the change from the batch, so the review and fix can't loop.
- **Commit message rewrites.** `_say_fixed()` and `_relanded_by_person()` send the new message to git on stdin (`-F -`), never as an argument, so the text can't inject anything. `_relanded_by_person()` uses `--only` and changes `by=` to `person` only when the person began the train and the change was committed by an earlier one. A file staged before close stays out of the commit, and the round-3 stray test covers that.
- **Who landed it.** An `auto` or `autopilot` train never gets the `by=person` rewrite. The round-3 test covers both guards.

What I checked and ran:
- `build/land-1.gate.md`: `GATE: PASS`, `./check.sh` exited 0.
- Read the whole diff from `ae1d52d6` for `landing.py`, the land skill and the tests, and read `build/land-1.md` for how the conflicts were resolved.
- Ran the 311 tests in `test_land.py` and `test_train.py` (`-k "kept or relanded or fix_tried or say_fixed"`): 12 passed.

- NIT: plugins/factory/scripts/landing.py:2263: `_relanded_by_person()` and `_say_fixed()` both make the same stdin amend call; a shared `_amend_message(root, text)` would put the error handling in one place {refactor S low}
