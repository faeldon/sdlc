# 349-train-tests-in-process — entries

## [2026-12-13-1] [idea] Fewer git calls per train step, if the test-time target is missed

Left undone by 349-train-tests-in-process, carried forward when it landed: A train test's remaining time is git: profiled alone, `test_a_green_train_of_three_gates_once` made about 1,150 `git` calls (≈10s of its ≈11s), after this change took `uv`'s launches out. The Verification's "at most half" may need fewer git calls per step, which R10 keeps out of this change: a seed for the factory's scripts, if the person's measurement falls short.
See .sdlc/work/349-train-tests-in-process/notes.md in its commit.
Raised 2026-12-13.
