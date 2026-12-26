VERDICT: PASS

## Notes
- `checks.md` doesn't exist. This is a Tier 1 change, so there are no acceptance checks to read.
- The spec names no command a person would run. The closest end-to-end path is the two new tests, which drive `dep_states()` and `start`'s `released` reading through the same `_waits()` helper the other hold tests use.
- I didn't run the full suite. `build/round-1.gate.md` records `./check.sh --round --remote` as PASS, with Scope: round and exit 0.
- The README adds the hold paragraph the Approach asks for.
- The Open question (a second `cmd_start()` guard) was settled as no, and the change adds none.
- `unknown` is unchanged for ids that name nothing. The second test shows a train member that has been ejected goes back to `unknown`.
- `dep_states()` and `_being_landed()` only read, so holds stay read-only.

## Evidence
- I ran `pytest tests/test_holding.py -k "mid_rebase or no_branch_out"` on the change as built. Both new tests passed (2 passed).
  - `test_a_dependency_mid_rebase_still_waits` leaves a real worktree stopped mid-rebase on a conflict, with HEAD detached. It asserts `dep_states()` returns `("288","waits","288-open-one")`. It also asserts `start`'s `released.why` is only the still-waits line and that no `RELEASED:` is written to `held.md`.
  - `test_a_train_member_with_no_branch_out_still_waits` writes a train state with the dependency live and its worktree detached. It asserts `waits`, then asserts `unknown` once the member is ejected.
- I temporarily swapped in the original `holding.py` from HEAD and reran the same two tests. Both failed, so they fail on the old code as the Outcome requires. I then restored the changed file. `git diff --stat` shows it back at 28 insertions and 6 deletions.
- I read the diff of `holding.py`. `_change_trees()` now includes detached checkouts through `factory._all_checkouts()` and `factory.current_branch()`, which reads `rebase-merge/head-name` or `rebase-apply/head-name`. The new `_being_landed()` reads the train through `read_train()` and `run_records.member_state()`, keeping members in the `live` or `proposed` state. `dep_states()` checks `closed` first, then the train, then the worktrees, so a `Close` commit still wins. It matches the spec and leaves `factory.worktrees()` untouched.
