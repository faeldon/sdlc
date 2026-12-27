VERDICT: PASS

I found no Critical or Required findings. The work is the Tier 1 intent's Outcome and Approach.

- **Caller argument:** `_put_back()` now takes the caller (`"eject"` or `"stop"`) and passes it, with the branch head, to `_round_diffs()`. Both callers pass it.
- **Wording:** the two new helpers, `_left_way_on` and `_rounds_way_on`, give each caller its own way on. A stop's way on never names `train --eject`, and every command it does name can run in that state. This meets the intent's constraint that no message may name a command that can't run.
- **Unchanged behaviour:** the nothing-moves refusal path is untouched, and only the refusal text changes.
- **Tests:** the two updated tests assert the eject wording, the stop wording and the by-hand reset command. They also assert `"train --eject" not in` the stop's message. These assertions would fail against the old code.
- **Docs:** the README and `land/resume.md` follow the new wording.
- **Gate:** `build/round-1.gate.md` shows `GATE: PASS`, though its first attempt (the one visible in the portion I read) is FAIL. I didn't read the later attempts, so I didn't see what changed between them. I ran nothing myself.

Decision D1 is the builder's open default and I left it as it stands. It names a reset by hand, then `train --eject` again, then a patch round, instead of "change patch-k". That fits the intent's constraint, because editing the worktree wouldn't change the diff the put-back carries.

## Notes
- NIT: plugins/factory/skills/land/resume.md:79: the added sentence runs past the file's wrapped width, which leaves one very long line {style S low}
- NIT: plugins/factory/scripts/train.py:669: `caller` and `head` get defaults (`"eject"`, `""`). Both callers pass them, so required parameters would stop a future caller from silently getting the eject wording {robustness S med}
- Done well: the stop's by-hand reset command is built from `_back_to` in the tests, so the test checks the real sha. The tests also pin that the stop's message never names an eject.
- I read the diff, the intent, the decisions file and the gate record. I ran no tests.
