VERDICT: PASS

The kept finding is fixed. `view()` now routes every `retired` and `moved` mark through `_marked()`. That helper refuses any comment whose `association` isn't in `TRUSTED`, and the refusal is recorded as a problem that names the issue and the author. Both branches use it: the seed-holder branch and the stopped-retirement branch for an issue whose seed label is already off. Because untrusted marks no longer enter `view()["retired"]`, the `_retire()` rerun path (line 732) can't be steered at a stranger's issue.

The rerun-retire nit is fixed by the same change.

## Notes
- The new test `test_a_strangers_retired_mark_steers_no_retirement` covers the case from the finding. A stranger's retired mark sits on the lower-numbered idea issue. The retirement stops, then is rerun. Only the bug's own issue is closed, and the idea stays open and labelled. A new `strangers-retired-mark` case in `test_a_hostile_comment_changes_no_neighbour` checks that the entries read the same and that a problem is reported.
- Done well: the trust check is held in one helper, `_marked()`, so the two call sites can't drift apart.
- I ran the `-k "stranger or hostile"` subset of `tests/test_register_github.py`: 8 passed. I didn't run the gate or the whole suite.
- NIT: scripts/sdlc.py:11230: the `_Unreadable` refusal is still held in two places, the register backend and `_tracker()`. The round-1 nit asked for one place, or a test that fails if either is removed, and it is still true. {tests S low}
