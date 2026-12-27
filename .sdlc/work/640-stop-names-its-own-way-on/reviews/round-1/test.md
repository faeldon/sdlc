VERDICT: PASS

The change has the tests it needs. Both new tests are sharp: each fails against today's code, because nothing in today's refusals names the `git -C <worktree> reset --keep <sha>` undo.

I checked each requirement in the intent against the test that proves it:

- **Eject, left edits:** `test_left_edits_that_cannot_apply_refuse_naming_them` asserts the eject refusal names `train --eject <NNN> again` and the worktree path. It also asserts the stop's undo is absent from that refusal.
- **Stop, left edits:** the same test asserts the stop problem carries the `reset --keep <pre-train sha>` undo, which `_back_of` reads from the train's state. It asserts the problem never names `train --eject`.
- **Eject, patch rounds:** `test_a_put_back_that_cannot_carry_them_refuses` asserts the refusal has the undo, the stacked commit's sha, `train --eject <NNN> again`, and `/sdlc-factory:build <NNN>`.
- **Stop, patch rounds:** the same test asserts the stop problem has the undo and the stacked commit's sha, and no `train --eject`.
- **Nothing moves:** both tests still assert HEAD is unchanged after the eject and after the stop. The left-edits test also asserts the edited file is unchanged.
- **Other messages unchanged:** no other refusal or message is edited.

**Gate:** attempt 1 failed with "1 failed, 1576 passed, 1 skipped". Attempt 2 passed. The record is `build/round-1.gate.md`.

I ran the two named tests in the foreground: 2 passed. There is no `checks.md` in this change, so no acceptance checks to judge.

## Notes
- NIT: plugins/factory/scripts/train.py:669: `_round_diffs` gives `caller` and `head` defaults (`"eject"` and `""`), so a caller that forgets them silently gets the eject wording with an empty sha. `_put_back` is the only caller, so make both required {robustness S low}
