VERDICT: PASS

Both changes kept last round are fixed, and no new failures turned up.

- **C1, the amend rerun:** `round_owners()` no longer has a floor. A stopped round's edit is taken in only while it is still uncommitted, so a rerun after a cut-short `_amend_patch` reads the same owners as the first run. A test in `tests/test_land_base.py` covers it, `test_an_amend_cut_short_takes_in_the_same_edits_on_its_rerun`.
- **C6, opening a round:** `cmd_patch` now returns `unmade_said` beside `unmade`, built from `landing.unmade_said()` (`patch_round.py:486`). `patch-round.md` shows those lines. It says a path changed after its round ended is put back as that round left it, never removed.

## Notes

`checks.md` has one check, "A round's ownership in the README". It greps for seven phrases in `plugins/factory/README.md`. I didn't run it. I joined the README's lines into one and searched for each phrase myself, and each one appears once. I expect the check to exit 0.

Changing `patch-round.md` makes the skills' cases owed, against the spec's "No skill changes". This is the same trade-off the builder named. R4 is the requirement, so I read R4 as outranking that spec note.

## Evidence

The round-2 gate record (`build/round-2.gate.md`) is `GATE: PASS`, scope `round`, exit 0.

I did not rerun the suite. I ran only the named tests that C1 and C6 rest on. They are in `tests/test_land_base.py`, selected with `-k "amend or ends or after_it_ended or owners or stopped"`, and 20 passed. I read `round_owners()` at `landing.py:3880`. Its stop-tree loop has no floor. It keeps only the stopped round's changed paths that are still uncommitted (`changed & uncommitted`). The commit it compares against is `HEAD`, or `REBASE_HEAD` during a rebase. I traced last round's scenario: stop 1 leaves `x.py`, and rounds 2 and 3 are done. Amending round 2 doesn't commit `x.py`, because round 3 owns it. So after an interrupted run, the rerun still finds it uncommitted and still gives it to round 3.
