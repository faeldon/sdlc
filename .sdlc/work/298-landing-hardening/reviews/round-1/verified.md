- KEPT: code: C1: plugins/factory/scripts/evidence.py:204-215: `_note_unrecorded()` reads an unvouched `runs/unrecorded` and vouches its rewrite, so after another reply's recorded run a hand-deleted line reads as no failed write (breaks R4); keep an unvouched note a stop and test it
- KEPT: test: C2: tests/test_land.py: R3's "a list that can't be vouched is never written" has code in `land-fix --ask` but no test; make `_vouch` raise, then check no list is written and `--commit` refuses the strays
- KEPT: test: C3: tests/test_train.py: R12's "a failed read refuses" has no test; make `_status_entries` return None in `resolve --continue`, then check the refusal and that nothing was staged or continued
- KEPT: test: C4: tests/test_train.py: R8's "outside a train its words are unchanged" has no test; check the plain marker line with no train names `sdlc.py resolve <n> --continue` and `--abort`, not eject
- KEPT: behaviour: C5: plugins/factory/scripts/evidence.py:213: the same defect as C1, fixed once: an edited note must not become vouched by a later rewrite, and the stop must survive another reply's recorded run

## Notes
- I only read: `spec.md`, the code, the tests and `git status`/`git diff`. I ran no tests, and I didn't rerun C1's reproduction, since lines 204-215 show the path directly.
- **Fix for C1 and C5:** C5's wording taken literally (never vouch a rewrite of an unvouched note) would likely break `test_a_failed_record_files_the_reply_and_is_named`. There the failed vouch leaves an unvouched note, which the same reply's next recorded run has to clear. C1's exception covers that case.
- **Gap left by C1's exception:** if a hand edit removes another reply's line and leaves only this reply's lines, this reply's next run would still vouch the result. The builder should consider whether that is acceptable or can be told apart from a failed vouch.
- **C2 to C4:** the code already behaves as the spec says in all three. They are kept only because those clauses have no test. I searched `tests/` and found none that covers them.
