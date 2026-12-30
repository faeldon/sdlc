VERDICT: PASS

I found no Critical or Required findings in the landing round's diff. Its one conflict resolution is correct, and the rest of the change was already reviewed in round 1.

- **Conflict resolution:** `build/land-1.md` says `tests/test_land.py` took the train's split file whole, and 747's three test edits moved into `tests/test_land_base.py`. Neither file has conflict markers. I ran the three edited tests, `no_verdict`, `bare_changes` and `unrun_pass`. All 3 pass.
- **The red gate record is not this change's:** `build/land-1.gate.md` is `GATE: FAIL`, but its only attempt is `Scope: bisect` and bisects 752's gate attempt. It records exactly those three tests failing, because they expected prompts without the new `before` part. The resolution fixed them, and I ran them green above.
- **Contract:** the diff touches no `sdlc.py` invariant. The new `## before` prompt part is sent only to roles that may not edit and have a shell, as R7 and R8 require.

## Notes
- NIT: plugins/factory/scripts/factory.py:6580: `moved_paths()` and `_undo_lines()` each call `_tree_moves()` on the same trees, so `git diff-tree` runs twice per move. Passing the first result through would save the second call. {refactor S low}
- NIT: plugins/factory/scripts/factory.py:3358: `finished_marked()` reads the mark for every round of every `verdicts` call and doesn't skip a round that is already `complete`. {robustness S low}

**Done well:** the landing resolution kept the change small and didn't touch files it didn't need to. The `## before` prompt part gives reviewers a safe way to run the old code, and the check behind it stops the run without moving anything itself.

**Ran:** the 3 tests named above, with `pytest -k "no_verdict or bare_changes or unrun_pass"`, and a grep for conflict markers. I didn't run the gate or any `checks.md` section.
