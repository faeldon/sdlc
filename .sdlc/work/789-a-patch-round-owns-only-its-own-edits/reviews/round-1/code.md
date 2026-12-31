VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/patch_round.py:472: [correctness] R4 lists the opening of a patch round (`patch`'s and `open_train_round()`'s `unmade`, also at :960) among the places that must name a path changed after its round "with the round's number and its end tree", and says the plain words never tell the person to remove it. The opening still returns only bare paths in `unmade`, as the builder's report says. `plugins/factory/skills/build/patch-round.md:32` then words each one as an edit "no patch round made … which the landing refuses until it is removed". So for exactly the R4 case (a file round 1 changed, edited again after round 1 ended), opening round 2 tells the person to remove it, which would throw away round 1's own edit. `test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree` checks only `land-check` and `land`, so nothing catches this. The fix: give the opening's reading the words `unmade_said()` already builds (for example an `unmade_said` list beside `unmade`, built from the same `round_owners()` reading), and have `patch-round.md` show those words instead of its own "until it is removed" line. Extend the R4 test to open a later round with `cmd_patch` and check that the round and tree are named and "remove" isn't. Changing the side file makes the skills' cases owed, against the spec's "No skill changes". R4 is the requirement and the spec's line is only a verification note, so R4 wins.

## Notes

- NIT: plugins/factory/scripts/landing.py:2015: `land_signals()` runs `round_owners()` up to three times for one change: in `patch_unreviewed()`, in `unmade_edits()`, and again in `unmade_said()` when there is a path to name. Each run writes the worktree's tree with `add -A` and runs several `diff-tree` calls. Read it once and pass it to all three, as `_amend_patch()` already does. The builder already left this as an unticked line in `notes.md`. {refactor S med}
- NIT: plugins/factory/scripts/landing.py:3965: `owners = owners or round_owners(...)` only works because the empty reading `{"owned": {}, …}` is a non-empty, truthy dict. `if owners is None` says what is meant and won't break if that shape ever changes. {robustness S low}
- What's done well:
  - `round_owners()` is the single reader the spec asked for. `_patch_item()`, `patch_unreviewed()`, `_patch_plan()` and `_amend_patch()` all take the same reading, so "its paths are the very list the amend stages" stays true.
  - `_amend_patch()` reads ownership once, before anything is staged.
  - The tests check that HEAD, the index and the worktree are unchanged on every refusal.
  - R11 is tested through a real train eject.
  - The R9 test has a clear-batch case alongside it, so it measures the signal itself.
- What I checked by reading:
  - The R8 path for a round with no end tree keeps 780's reading.
  - When two rounds both changed a path, it goes to the later one, and `after` names the newest round, as R4 asks.
  - `patch_unreviewed()` is only reached for a shipped change, since `_unreviewed_at_test()` sends `stage: test` to `land_unreviewed()`. The narrower paths `_patch_plan()` lists at `stage: test` therefore leave nothing unnamed.
  - The D1 default (take in only stops after the newest amended round) is sound.
- What I ran, by name in the foreground with `-n 1`, never the gate: the 789 tests in `tests/test_land_base.py` plus 780's rm/mv test (28 passed), and `test_every_done_patch_round_records_its_tree`, `test_a_stopped_round_records_its_tree_when_git_can_write_it` and `test_a_round_after_a_put_back_takes_in_the_stopped_train_rounds_edits` (4 passed). I read the gate record (`round-1.gate.md`, PASS, `Scope: round`) and the `checks.md` section, and ran neither.
