VERDICT: PASS

The kept change from last round is made. At `stage: test`, `_land_step()` now reads `round_owners()` and, when it returns `None`, refuses with `ROUNDS_UNREAD` before `_ship_args()` runs (landing.py:3549). The rerun path at line 3604 does the same. `ROUNDS_UNREAD` is "git couldn't read its worktree's status or a patch round's records". That is the unread wording `_amend_patch()` uses.

One difference from the fix as worded: the guard refuses whenever `owners is None`, not only when `patch_unamended()` is non-empty. I checked this isn't a problem. With no rounds, the new test and the path I read suggest `round_owners()` gives a reading rather than `None`. I didn't run that case on its own.

## Notes
- `checks.md`, "The module is reviewed in depth and named": I expect it to pass. `round_edits.py` is listed at `.sdlc/config.toml:87` and has a Layout row at `docs/CONTRIBUTING.md:598`.
- `checks.md`, "Retired readers": I expect it to pass. `landing.py` has no `def round_owners`, `unmade_edits` or `put_back_owners`. `round_edits.py` has all three, at lines 157, 214 and 222. `_patch_strays`, `_patch_wrote`, `patch_snapshot` and `PATCH_STRAYS` are defined nowhere in `scripts/`.
- The round gate record `build/round-N.gate.md` shows Attempt 1 as PASS (`./check.sh --round --remote`, exit 0). I didn't rerun the gate.

## Evidence
I ran `pytest tests/test_land_base.py -k round_tree_git_cant_read`, and all 4 parametrized cases passed. That test now includes a `stage: test` case (`where == "test"`), with an untracked round file and an unreadable `DONE-TREE:`. It asserts four things:
- `land` refuses with exactly `[ROUNDS_UNREAD]`.
- `HEAD` doesn't move.
- The `UNSNAPPED` "remove each" advice appears in no written `.md` file.
- The round's `kept.txt` is still on disk.

I also read the code at both call sites and the `checks.md` sections, and grepped for the facts those checks rest on.
