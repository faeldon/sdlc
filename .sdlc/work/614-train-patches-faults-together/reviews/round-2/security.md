Round 2 needs no security changes. The rework adds no new trust boundary, so I'm writing a PASS.

VERDICT: PASS

## Notes

**What the rework touched and what it can reach**

- **`plugins/factory/scripts/train.py`, `_round_step()`'s `aside` branch (lines 1189–1204).** This is the only code change in the rework. A set-aside round now waits until the lower change's newest train round is amended in.
  - The lower change's name comes from `ask["paired_below"]`, read through `patch_asks()`, which requires the records ledger to vouch for the record. A builder or reviewer can't plant it.
  - The name is used only when it is a live change of the train (`lower in live`).
  - The worktree path comes from the train state in the git common dir, which the factory alone writes.
  - The branch only reads: `train_rounds()` and `patch_amended()`, both through vouched records. It runs no git call or command and writes nothing.
  - The worst a wrong reading can cause is a delay: the train waits for the lower round, and the tip's landing gate still runs before anything lands. Nothing is exposed and no privilege is gained.
- **The autopilot guard.** `_train_aside()` still refuses under autopilot and for any train that doesn't patch (line 1411). The new `test_a_set_aside_round_is_refused_unless_the_reading_named_it` now covers both that guard and the `mine["aside"] is None` guard. `NO_PATCH_AUTOPILOT` is now pinned on this path, where before either guard could be deleted unnoticed.
- **`tests/test_train.py` and `tests/test_patch_round.py`.** Test code only. They hold no secrets or credentials, patch `autopilot_running` the way the neighbouring tests do, and add no dependency.

**Still open from round 1 (Medium, not kept)**

- **Where:** `plugins/factory/scripts/train.py:1456`, `:1462`, `:1465` and `:1468`, the four git calls in `_set_aside()`. The rework didn't touch them.
- **The problem:** git still reads the round's paths as pathspecs. A path holding `*`, `?` or `[`, or starting with `:(`, can match other files in the change's own worktree. Without the flag, `--aside` can report success while set-aside code stays in place.
- **The fix:** add `--literal-pathspecs` to each call, as `landing._stage()` and `closing.py` already do.
- I'm not raising this as a CHANGE again.

**What I checked and ran**

- Read `build/round-2.md`, the gate record `build/round-2.gate.md` (`PASS`, `Scope: round`, exit 0), `reviews/round-1/verified.md`, `decisions.md` and my round-1 review.
- Compared `round-1.files` with `round-2.files`. Of the code, only `train.py` changed, plus the two test files.
- Read `_round_step()`, `_train_aside()` and `_set_aside()` as they stand now.
- Grepped for `--literal-pathspecs` in `train.py`: none.
- Ran no tests and not the gate.

**The four kept changes** were the test reviewer's, not mine. `build/round-2.md` says each is made: C1's refusal test, C2's cap, carry and stop cases, C3's matching `missing` roles, and C4's red tip that takes the marshal or bisect path. The test reviewer checks them this round.
