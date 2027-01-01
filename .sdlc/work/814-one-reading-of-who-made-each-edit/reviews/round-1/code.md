VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/landing.py:3546: [correctness] At `stage: test`, when `round_owners()` can't be read (`None`, say a round tree git can't read), `_ship_args(root, folder, None)` counts no round's path as made. An untracked file a done patch round wrote is then refused as "untracked outside the change's folder, not in the build's snapshot: <path>". That refusal comes with `UNSNAPPED`'s plain line, "remove each, or stage it with git add", which tells the person to delete the round's own work. Before this change, `_ship_args()` read the round's snapshot on its own, so it let the file through, and `_patch_plan()` then refused with the unread words ("git couldn't read patch round k's trees or the worktree's"). So an unread reading is still refused, but now with the wrong cause and advice that loses data. The fix: in `_land_step()`, right after `owners = factory.round_edits.round_owners(root, folder)`, refuse while `owners is None` and `patch_unamended()` is non-empty. Use the unread words `_amend_patch()` uses ("git couldn't read its worktree's status or a patch round's records"), with no stray plain line, before `_ship_args()` runs. Do the same on the rerun path at line 3602. Add a `stage: test` case to `test_a_round_tree_git_cant_read_is_never_clean` (it covers only the put-back now): an untracked round file and an unreadable `DONE-TREE:` should give the unread refusal, not the stray one.

- DECISION: [default: spec] D2 applies R6's "there before it opened" rule to rounds that ended unfinished as well. The spec's words cover done rounds only. I'd keep D2's reading.
  - OPTION: every round, as built — one rule, and no file that was there before a round opened can pass through a later round unnamed
  - OPTION: done rounds only, as R6 literally says — a stopped round's change to such a file would land with the next round, named only as unreviewed
  - WHY: the intent says where two rules disagree, never to pick the answer that lets an edit through unnamed

## Notes

- NIT: tests/test_modules.py:1: `_factory_beside()`'s docstring says "all eight others", but there are twelve modules now (the builder flagged this in `notes.md`; it was wrong before this change too) {docs S low}
- NIT: plugins/factory/scripts/round_edits.py:153: `earlier |= mine` also counts a stopped round's paths that no done round took in. So R6's exemption covers a file a stopped round made that was then edited by hand before round k opened and changed by k. R6's "made by R5" arguably means only what was handed on. It's worth a line in `_rounds_made()`'s docstring saying which reading was meant {robustness S low}
- NIT: plugins/factory/scripts/round_edits.py:125: the rule that a path two rounds made belongs to the later one now applies to rounds with no end tree too (the old code applied it only to rounds with `ends`). The spec's R3 supports this, but case list A–G doesn't name it. A line in the spec's case list or the docstring would keep the change visible {docs S low}

Done well:
- The module is small, reads in the order of its docstring, and moves every reader onto one reading with no second copy left behind.
- The R4 test runs every kind of round ending at both landings, and fails both when the answers differ and when the landing takes a file in on one and refuses it on the other. That is the right shape for a change meant to merge two rules into one.
- The R13 guard is compared both ways, and the scratch-module test shows it finds a new reader.

What I ran: the new tests of R4–R9 and R11, the existing 752/780/789 cases they name, and the `tests/test_modules.py` round_edits and guard tests. I ran them by name, in the foreground, with `-n 1`: 54 passed. I read `build/round-1.gate.md` (PASS, `Scope: round`) and did not run the gate or `checks.md` myself. I found the finding above by reading the old `_land_step()`/`_ship_args()`/`patch_snapshot()` at 29c46cf against the new code. I did not run it.
