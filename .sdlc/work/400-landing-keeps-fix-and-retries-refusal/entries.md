# 400-landing-keeps-fix-and-retries-refusal — entries

Retire 2026-12-13-3: taken in by 400-landing-keeps-fix-and-retries-refusal
Retire 2026-12-14-31: taken in by 400-landing-keeps-fix-and-retries-refusal

## [2026-12-16-14] [nit] test_a_sessions_bash_timeouts_make_room_for_the_wait should delenv the runner's BASH timeout vars

Left undone by 400-landing-keeps-fix-and-retries-refusal, filed as a nit when it landed: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the runner's own `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`: run from a Claude Code session that sets them, its `{}` and `x` cases fail. It should `monkeypatch.delenv` both before setting the host's. Not this change's.
See .sdlc/work/400-landing-keeps-fix-and-retries-refusal/notes.md in its commit.

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 400-landing-keeps-fix-and-retries-refusal

## [2026-12-16-15] [nit] R5 says `land-fix --commit` also removes the carried file on `FIX: ALREADY MADE`.

Raised by the test review of 400-landing-keeps-fix-and-retries-refusal, round 1: tests/test_train.py:3027: R5 says `land-fix --commit` also removes the carried file on `FIX: ALREADY MADE`. The end-to-end test only covers the case where the fix is made, and the existing already-made test (`test_a_train_fix_already_made_goes_on_to_the_gate`) has no carried file. Add a carried-then-already-made case that asserts the file is gone after the next record amend.

Theme: tests
Paths: tests/test_train.py
Cost: S
Value: med
Raised by: 400-landing-keeps-fix-and-retries-refusal (correctness)
