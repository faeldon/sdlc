I can't name the change at fault from what the rules accept as evidence, so this goes to the bisect.

The red almost certainly comes from 760, not 771. The failing test is `tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself`. It records `D1 (code round 1, default): Page at 50? → decided: 100`, which is a default answered the other way. It then expects a builder report saying `- BUILT: D1: …` to clear that signal. 760 changes exactly this rule. In its worktree, `scripts/run_records.py` `unbuilt()` now says a default answered the other way is cleared "by no `BUILT` line alone (760)". Line 1590 adds that "a `BUILT` line may say the default was built, not the answer (760)". So the old expectation fails, and 760 didn't update the test. 771 only edits closing, landing, the GitHub register, retro, the docs and the bug tests, none of which this test touches.

What I can't do is prove it from the red output:
- The only path in the red is `tests/test_land.py`, and neither change edits it.
- No line in the red names `factory.py` or `run_records.py`, the paths only 760 edits.
- 760's own gate record (`build/round-1.gate.md`) holds no red with this failure.

A `FAULT 760` ruling would therefore fail the script's check. With two changes in the train, a bisect is one cheap step and should land on 760.

RULING: CONTINUE
WHY: the failing test expects a `BUILT` line to clear an answer that changed a default, and 760's `unbuilt()` in `run_records.py` now refuses that; but no whole line of the red names a path only 760 edits and 760's folder has no red gate with it, so a FAULT ruling would have no admissible evidence and the bisect should find 760 in one step
