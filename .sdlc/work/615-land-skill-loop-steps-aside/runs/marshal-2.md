The red test isn't either change's fault, so I'm not naming one, and the train should bisect.

- **What failed:** one test, `test_every_captured_run_leaves_one_stage_line[bash]` in `tests/test_machine.py`. It runs `set -e; echo a | false` and expects `echo`'s recorded exit to be 0. This time it was 141.
- **Why that looks like chance:** 141 is the exit code a command gets when it writes into a pipe that has already closed. Here `false` exited before reading anything, so whether `echo` got 0 or 141 depends on which process ran first. That is a race in the test, not a fault in the code it checks.
- **Neither change touches this code:**
  - 615 edits `plugins/factory/skills/land/SKILL.md`, a new `steps.md`, `tests/test_retro.py` and `tests/test_skills.py`.
  - 620 edits `factory.py`, `build/SKILL.md` and `tests/test_git_reads.py`. Its change to `factory.py` is about hiding git's error output, not this pipe-timing code. No line of the red output names a path that only 620 edits.
- **No line qualifies as evidence:** no line of the red output was seen in an earlier red gate of either change's folder, or names a path only one of them edits. A FAULT would have no valid evidence.
- **Worth a look by you:** the test should also accept exit 141 for `echo`. If the bisect comes back green, that flaky test is the likely reason.

RULING: CONTINUE
WHY: The one failure is `echo` exiting 141 in `echo a | false`, a pipe-timing race in a test neither 615 nor 620 touches, and no line of the red output can be pinned on either change, so bisect.
