VERDICT: PASS

I judged both kept changes and the nit as done.

- C1 is fixed. `round_owners()` has no floor now. A stopped round's edit is taken in only while it is still uncommitted (`_tree_paths(root, commit, now)`), so a rerun after a cut-short amend reads the same owners. The amend's untracked-strays check skips paths a round owns. This covers the failure scenario: round 3 owns `x.py`, and after round 2 is amended `x.py` is still uncommitted and still owned by round 3. `test_an_amend_cut_short_takes_in_the_same_edits_on_its_rerun` and `test_a_stopped_rounds_edit_an_amend_took_in_is_taken_in_once` cover it, and the builder reports both red before the fix.
- C6 is fixed. `cmd_patch` and the train's round opening now return `unmade_said` beside `unmade`, built by `landing.unmade_said()`. `patch-round.md` shows those lines, and says a path a round changed that changed after it ended is put back, never removed. The R4 test now opens round 2 and checks the words.
- The nit is fixed. `put_back_owners()` reads the owners once and hands that reading to each reader. `test_land_check_reads_a_changes_round_owners_once` checks it.

## Notes
- The gate record `build/round-2.gate.md` is green (Exit 0, `Scope: round`).
- I ran the C1, R4, R5 and single-read tests by name: 8 passed.
- `patch-round.md` changed, which makes the skills' cases owed. That follows R4 over the spec's "No skill changes" note, as the builder says.
- I read the builder's evidence record against its report and found no contradiction.
- `checks.md` was not run, per the rules. The builder says its check still exits 0.
