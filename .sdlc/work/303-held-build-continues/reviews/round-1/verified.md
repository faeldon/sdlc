- KEPT: code: C1: plugins/factory/scripts/factory.py `release_state()`: an overlap the yes already showed (the typed-only 290 in a mixed wait) is not in `HELD:`, so once 288 closes it is reported as "a new wait the yes didn't weigh" and the approved run doesn't start; record what was shown at the yes, still block waits that appear later (D3), and test the mixed case
- KEPT: code: C2: plugins/factory/scripts/factory.py `hold_wait()`: `intent.md` is read before the `record is None` check, so a change dropped and closed during the wait raises instead of returning (R7), and `_start_out()` would then run in a removed directory
- KEPT: test: C3: tests/test_factory.py `test_hold_refuses[autopilot-release]`: with no approving hold, the release is refused and writes nothing even without the autopilot guard; assert the autopilot refusal text or give it a hold that would otherwise start (R12)
- KEPT: test: C4: tests/test_factory.py: `_run_fields()` and the `sensitive` argument are never checked against what `start` shows, since expected digests come from `_run_fields()` itself with an empty list; only `rounds` is exercised on the base branch
- KEPT: test: C5: tests/test_factory.py: R5's sixth condition (stage left `HOLDS`, or restart, upgrade or reask) has no test, and `hold --release` reaches `release_state()` at any stage
- KEPT: test: C6: tests/test_factory.py: the "rerun changes no byte" check passes within one second even if the record is rewritten; advance `_clock` before the rerun (R3)
- KEPT: test: C7: tests/test_factory.py: `hold --wait` returning once the stage leaves `HOLDS` (R7) and at the `HOLD_WAIT` bound are both untested
- KEPT: test: C8: tests/test_land.py: the only approving hold reported has `starts` true and an empty `why`, so `released_by()` could hardcode both; add one that doesn't start (R8)
- KEPT: test: C9: tests/test_train.py: `_stubbed_loop` runs a single `--close`, so the union of `released` across closes is untested (R8)
- KEPT: test: C10: tests/test_board.py: nothing reads an approving `runs/held.md` through `status` or the board; the held records on disk there are plain and `held_step()` is tested with a hand-made dict (R9)
- KEPT: ux: C11: plugins/factory/skills/build/SKILL.md Step 3: the report after `hold.answer` says the run then starts, but not that this needs the session left open, or that otherwise `/sdlc-factory:build NNN` starts it with no question
- KEPT: ux: C12: plugins/factory/skills/build/SKILL.md Step 3: after a bounded `hold --wait` that still waits, "run Step 0 again" leads to `released.starts` false, which says to run `fresh` and ask the question, against "run `hold <NNN> --wait` again"

## Notes

- I ran only `git status`, `git diff`, greps and file reads. No tests were run, and I settled the test-gap claims (C3 to C10) by reading the tests and the code they cover.
- C1 sits next to open default D3. D3 is about blocking on overlaps that appear after the yes. C1 is about one the person was already shown, so fixing it doesn't reverse D3.
- C4 touches the open default D4 (which `factory.toml` the digest and the question are read from). The test should assert on a host where the checkout and base branch agree, so it holds whichever way D4 is answered.
- C11 is the lightest of these. I kept it because the question and report both promise a start that doesn't happen on its own once the session has closed.
