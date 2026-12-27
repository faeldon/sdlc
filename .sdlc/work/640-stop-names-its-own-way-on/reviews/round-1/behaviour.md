VERDICT: PASS

I ran the 81 put-back, eject and stop tests in `tests/test_train.py`, and they all passed. The spec's end-to-end path is a refused put-back, which the tests drive through `cmd_train(eject=…)` and `cmd_train(stop=True)`.

- FINDING: In the patch-round refusal for `--eject`, the way on says to reset the branch by hand and then run `train --eject <NNN> again`. Resetting by hand puts the change back, so the eject has little left to do afterwards. The intent's text asks for the same `eject again` ending, so I'm not raising it as a CHANGE.

## Notes
- This change has no `checks.md`, so there was nothing to read or expect.
- The gate record `build/round-1.gate.md` is `GATE: PASS`. Attempt 1 failed, and attempt 2 passed. I did not rerun the gate.
- The changes sit uncommitted in the worktree. I reviewed them with `git diff HEAD`.

## Evidence
I read the diff of `train.py`, `test_train.py`, the factory README and `land/resume.md`.

- **Caller argument:** `_put_back()` now takes `caller`, `"eject"` or `"stop"`. `_train_eject()` and `_train_stop()` pass it, and it reaches `_round_diffs()`.
- **Left edits, eject:** the refusal ends `discard or change them in <tree>, then run train --eject <NNN> again`.
- **Left edits, stop:** the refusal ends `set them aside or discard them in <tree>, then put the branch back with git -C <tree> reset --keep <back sha>`. It never names `train --eject`.
- **Patch rounds:** both callers get the by-hand reset and the head sha that holds the rounds' code. Eject also gets `train --eject <NNN> again` and `/sdlc-factory:build <NNN>`. Stop gets neither, so it never names an eject.
- **Other messages and behaviour:** nothing else changed. The edits only add text after the refusal, and the tests assert that HEAD is unchanged after each refusal.
- **Tests:** the updated `test_a_put_back_that_cannot_carry_them_refuses` and `test_left_edits_that_cannot_apply_refuse_naming_them` assert each caller's wording and that `--stop` never says `train --eject`.
- **Docs:** the README and `land/resume.md` follow the new wording.

I did not check by running the old code that the new assertions fail against it.
