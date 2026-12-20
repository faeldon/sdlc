VERDICT: PASS

The change is a faithful move. I found no Critical or Required problems.

## Notes
- I checked the move mechanically. I compared every top-level def and assignment in `train.py` and `patch_round.py` with its definition at HEAD, after stripping the `factory.`, `landing.`, `train.` and `patch_round.` prefixes, whitespace and parentheses.
  - All but four are identical after that normalisation: `_worktree_print`, `_train_begin`, `patch_question` and `_record_patch_end`.
  - I read those four diffs. They only add `factory.landing.` or `factory.` prefixes, reflow lines, and drop two `# fmt: skip` comments that are no longer needed.
  - No logic changed. This matches D4 in `decisions.md`.
- The gate record `build/round-1.gate.md` is PASS (`./check.sh --round`, exit 0). I did not run the gate or any `checks.md` section.
- Sizes meet R16. `landing.py` is 3,477 lines (below 4,000) and `train.py` is 2,344 (above 1,500). `patch_round.py` is 579.
- The diff keeps the commit in `landing.py` as R8 requires. The train calls `factory.landing._amend_record()`, `_git_run()` and `_status_entries()` through the binding, and `landing.py` reaches the new modules as `factory.train.*` and `factory.patch_round.*`.
- The open defaults D1 to D4 are reasonable as written. Each says why it departs from the Design table or the spec.

- NIT: `.sdlc/function-heat.py`: `TOP` is lowered from 10 to 8, which leaves ~19 KB of the 20,000-byte limit. That is very little headroom, so the next module added to `FILES` will probably break `test_function_heat.py` again. {robustness S low}
