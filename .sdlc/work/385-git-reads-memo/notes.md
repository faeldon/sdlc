# Notes

## Measurements

What R12 asks for, measured by the person at landing (2026-12-15) as the intent's baseline was:
the same 10-core machine, `uv run --group dev pytest -q -n auto -p no:cacheprovider`, "before" on
`main` at `7ebe025b` and "after" on this change's worktree. Git processes are counted by a pytest
plugin wrapping `subprocess.Popen` in every xdist worker (the test process's own spawns; a child
`sdlc.py`'s are not counted), the same way both times, so the pair is like-for-like. (The
builder's earlier "after", 240,755, came from a `PATH` shim that counts children too, so it
doesn't compare with this "before".)

- git processes: before 274,170, after 231,968 (−15.4%; 6,302 tests against 6,287)
- wall: before 695 s, after 647 s (pytest's own figure, −7%; summed test time 6,055 s → 5,133 s,
  −15%; user CPU 1,583 s → 1,346 s, system 3,010 s → 2,479 s)
- test_the_step_memos_change_no_step: before 14.2 s, after 11.9 s (alone, this machine; the
  builder measured 16.8 s → 12.0 s)

By verb: `worktree list` −39% and `rev-parse` −29%, from `_change_trees()` (12,049 → 30, and its
`worktrees()` 6,393 → 0), `_slot_dir()` (14,494 → 5,302) and `_all_checkouts()` (25,966 →
14,630). `_base()` (14,906 → 14,498) and `_base_factory()`'s `show` (9,087 → 8,898) barely moved:
most tests call a `cmd_*` directly, never through `main()`, so the command-long memo doesn't reach
them there. Test setup's own git (`init`, `add`, `commit`, about 18k) is unchanged, which 386 takes
up.

The landing train's own figures (in-process steps and `sdlc.py` calls counted):

| Train of two, `test ! -f bb.txt`, to `done` | before | after |
|---|---|---|
| driven by `drive_train()` (R11's shape) | 593 | 535 |
| taken by `train --run` | 648 | 569 |

Where the rest goes: the driver calls each step's `cmd_*` by itself, so `main()`'s memo never
reaches it; under `train --run` each of the 15 steps is a process of its own, and even a memo that
nothing ever emptied would save only 91 more reads within those steps (569 → 478). Half the base's
count, R11's bar, is out of reach for any memo: see the decision raised in this build's report.

## Left for later

- [x] `closing.py`'s `_lock_path()` and `board.py` read `--git-common-dir` themselves rather than → nit: 2026-12-15-13
  through `sdlc.git_common_dir()`; R9 named `sdlc.py` alone. Cheap to route through it.
- [x] `test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`'s first and third → dropped: already in the register as nits 2026-12-15-2 and 2026-12-15-4
  cases read `BASH_DEFAULT_TIMEOUT_MS`/`BASH_MAX_TIMEOUT_MS` from the environment they run in, so
  they fail inside a factory agent session, which has both raised. They pass with both unset.
  The test should clear them itself.
- [x] `STEP_GIT_BOUND` (175) left as it was: the driver's steps don't reach `main()`, so this change → dropped: the spec left lowering it to the builder, so there is no work owed
  barely moves that figure.

- [x] pre-existing: tests/test_machine.py:2413: `test_a_sessions_bash_timeouts_make_room_for_the_wait` reads `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` from the surrounding environment, so it fails inside an agent session that has raised them. It should clear both itself. → dropped: already in the register as nits 2026-12-15-2 and 2026-12-15-4
