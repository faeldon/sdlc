VERDICT: PASS

`--eject` and `--stop` each now end a refused put-back with their own way on. The three named tests pass, and the landing gate (`build/land-1.gate.md`) is `GATE: PASS`.

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The spec is Tier 1, so I used its Approach as the path. Its end-to-end path is `train --eject` and `train --stop` over a change whose carried edits or patch rounds won't apply. The closest runnable path is the change's own tests for exactly that.
- One difference from the Approach: the patch-rounds refusal says the branch stays at `<head>` (the stacked commit that holds the rounds' code). It then gives the reset by hand to the pre-train sha, and for an eject, `train --eject <NNN> again` and `/sdlc-factory:build <NNN>`. The Approach only said it would name the round to change or the build command. This is still a way on and stays within the Constraints. I'm raising no CHANGE for it.
- I read the README and `land/resume.md` edits. They match the new wording.

## Evidence
- I read `git diff 00aa57bd…HEAD` for `train.py`, `tests/test_train.py`, the README and `resume.md`.
  - `_put_back()` takes `caller`, passed as `"eject"` from `_train_eject()` and `"stop"` from `_train_stop()`.
  - `_round_diffs()` takes `caller` and `head`.
  - Two helpers, `_left_way_on()` and `_rounds_way_on()`, word the way on.
  - An eject on left edits ends "discard or change them in <tree>, then run train --eject <NNN> again", as before.
  - A stop on left edits ends "set them aside or discard them in <tree>, then put the branch back with git -C <tree> reset --keep <sha>".
  - A stop on patch rounds ends with the same reset by hand and never names `train --eject`.
- I read the gate record, the base branch's `check` via `./check.sh --remote`. It is `Verdict: PASS`, exit 0, with `Tree: unchanged`. I did not rerun the gate.
- I ran `pytest` on three tests: `test_a_put_back_that_cannot_carry_them_refuses`, `test_left_edits_that_cannot_apply_refuse_naming_them` and `test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop`. All three passed.
  - They assert the eject's way on, and the stop's reset by hand without `train --eject`, for both kinds of carry.
  - They also assert that HEAD doesn't move (nothing reset), and that edits and records stay as they were.
