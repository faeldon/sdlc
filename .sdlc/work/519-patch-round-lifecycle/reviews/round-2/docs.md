VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:1244: the new "as a running patch round is" sits inside a sentence that sends the change back to `/sdlc-factory:build NNN` so a patch round can build it, but a running round is something to wait for. A short separate sentence ("A running patch round gives the same signal and is waited for") would be clearer. {docs S low}

**The rework and the docs**

The rework makes a landing leave out an untracked patch-round file that the base's ignore rules cover. That file is now left out of the `unreviewed` signal, the `.amended` record and the amend's refusal, as well as the commit. No line in the four named docs becomes false. `plugins/factory/README.md` still holds where it says a put-back change's patch is amended into its landing commit (lines 257 and 809), and that unreviewed paths are signalled until that commit takes them in (around line 807). The exception for ignored files is a narrow edge case, explained in the `_patch_item()`, `_amend_patch()` and `_base_ignored()` docstrings, so it needs no doc line.

**Done well**

- The `_patch_item()` docstring now says the first landing commit, the amend and the landing's signal all read the same path list, and why an ignored file stays in the worktree.

**What I read**

- The diffs of `plugins/factory/scripts/landing.py`, `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `plugins/factory/README.md` and `plugins/factory/skills/land/SKILL.md`.
- The `_base_ignored()` function, the `out/` and ignore-related lines of the `tests/test_land.py` diff, `decisions.md`, and my round 1 review.
- Targeted searches of the four named docs and `plugins/factory/README.md` for text about patch amends, untracked files and ignored files. I didn't reread those docs end to end.
- Commands: `git status`, `git diff` and `grep`. I didn't run the gate or any tests.
