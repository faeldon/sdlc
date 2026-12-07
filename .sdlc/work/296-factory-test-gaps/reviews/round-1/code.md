I've read the diff and the six new or changed tests pass in a named run, so I'm writing up the review now.

VERDICT: PASS

No Critical or Required findings. All five gaps in the intent have a test, and no code outside `tests/` changed.

## Notes

- NIT: tests/test_train.py:1265: `_failed()` reads and parses the train's state the same way the new `_train_entry()` does, so it could return `_train_entry(root, name)["failed"]` {refactor S low}

**Done well**
- The two ejection tests cover both paths: the real `train --eject`, and the guard in `_train_cleared()` that the real commands can't reach. `plan.md` says why the second one edits the state by hand.
- The `_met_lock()` test checks the predicate directly and also checks that the loop tries a red gate only once.
- The answered-round test gives the answered round a narrower reviewer list than the run's, so reading the wrong list changes who is told.
- Dropping `decision.md` from the handback test leaves the step record as the only thing filling the track.

**Checked**
- I ran these six tests by name, and all passed:
  - `test_person_steps_start_at_the_upgrade_round`
  - `test_an_answered_round_tells_the_mismatch_to_its_own_reviewers`
  - `test_a_handback_step_fills_the_track`
  - `test_an_ejected_change_stays_ejected_after_resolve_continue`
  - `test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry`
  - `test_only_a_landing_commands_own_words_meet_gits_lock`
- I compared the tests with `person_steps()`, `_met_lock()`, `_train_cleared()` and the reviewer choice in the review prompt.
- The gate record's second attempt is PASS. The first failed on a duplicate `_entry` helper name, which was renamed to `_train_entry`.
- I didn't repeat the builder's by-hand reverts, since this review changes no files. That each test fails without its guarded code rests on the builder's report and my reading of the code.
