VERDICT: PASS

## Notes

**Trust boundaries in this change.** The change only rewords text. `_put_back()` gets a `caller` value (`"eject"` or `"stop"`), and `_train_eject()` and `_train_stop()` pass it as a literal, so no input reaches it from outside. The new endings of `_left_way_on()` and `_rounds_way_on()` are put together from:
- the change's worktree path;
- its folder number;
- two shas from `git rev-parse` and the train's state (`_back_to(mine)`, the `head` read in `_put_back()`).

The text goes only into a JSON problem or refusal for a person to read. Nothing runs it or passes it to a shell, and no git call is added. The one value from outside, git's stderr (`said`), was already in these refusals and is still capped at 300 characters. I found nothing under STRIDE:
- No new place where code runs.
- No secret or personal data in the output: only a path in the person's own repo and commit ids.
- No new dependency.
- No change to authorization.
- No git call names the base branch.

**Destructive operations.** What the put-back does is unchanged; only its wording differs. Both put-back paths still return before anything is written or reset. The command the message suggests, `git -C <worktree> reset --keep <pre-train sha>`, is one git refuses when local changes would be lost. For the patch rounds, the message also gives the stacked commit (`head[:12]`) that still holds the rounds' code, so what the reset leaves behind can be got back. The printed undo matches the pre-train sha the train already records (`_back_to(mine)`), as the intent's Contracts require.

**Info (correctness, not security, for the reviewer's pass):** after an eject's suggested reset by hand, `head == back`, so `_put_back()` returns early (`if not back or head == back`). The re-run eject then carries nothing back from the stacked commit, and that includes the landing records `_amend_record()` would otherwise keep. The message does say that the rounds' code is kept only in `head[:12]`. It may be worth checking that the person also knows the records are kept only there.

- NIT: plugins/factory/scripts/train.py:729: the printed `git -C {tree} reset --keep …` doesn't quote the worktree path. If the repo root contains spaces or shell metacharacters, a pasted command breaks or does something unexpected. `shlex.quote(str(tree))` (POSIX) would fix it. The risk is low because the path is the person's own clone plus a slug that sdlc generates {robustness S low}

**What's done well:** the change adds no new commands. Every command the message names can run in that state (D1's reasoning holds). The stop's way on no longer names `train --eject`, which a stopped train can't use.

**What I checked:**
- Read the intent, `decisions.md` (D1 is an open default, which I didn't touch), the build report and the full diff of `train.py`, the README, `resume.md` and `tests/test_train.py`.
- Followed how `head`, `back` and `caller` get from `_put_back()` to `_round_diffs()`, and confirmed both callers pass a literal.
- The gate record reads `GATE: PASS`: attempt 1 failed on `test_a_killed_round_resumes_from_its_records`, which the builder judged a flaky remote runner, and a later full check passed. I didn't run the gate.
