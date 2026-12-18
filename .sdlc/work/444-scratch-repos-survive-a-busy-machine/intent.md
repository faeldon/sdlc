---
id: 444
slug: scratch-repos-survive-a-busy-machine
tier: 1
impact: none
stage: shipped
created: 2026-12-18
opened: 2026-12-18T09:39Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-18-14
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-18-14]
---

# 444 — Scratch repos in tests survive a busy machine

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Scratch-repo git calls in tests still fail intermittently with exit 128 ("error: unable to create
temporary file: No such file or directory", "failed to insert into database"), even after
420-scratch-repos-never-gc-and-git-failures-say-why turned off git's automatic gc and maintenance
in every scratch repo (`tests/conftest.py`). Round gates went red on it in 403, 414 (twice) and
421: three times `tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo`,
which writes 200 files into a `tmp_path` repo, and once
`tests/test_factory_seed.py::test_offered_nits_are_the_open_unclaimed_ones`. Each passed on its
next attempt with no code change. Each red costs a builder fix cycle and a full regate (about 7½
minutes), and at a landing gate the same flake is bisected and can eject a change that did nothing
wrong. A gate should never fail for a reason in the machine rather than the code (2026-12-18-14).

The message says a directory git was writing into vanished under it, not that git itself broke.
The factory runs several `./check.sh` gates at once from different worktrees, each a pytest
session of its own under the same `pytest-of-<user>` base. Pytest removes older numbered session
directories as each new session starts, so one gate's start may delete another's live `tmp_path`.
That is the leading suspect, not a finding: the build confirms or rules it out first.

## Outcome

- The cause is named in the change's notes, with the evidence that shows it: a reproduction, or
  the pytest or git behaviour that explains the vanished directory.
- A test reproduces the failure's conditions (two sessions sharing the temp base, or whatever the
  cause turns out to be) and fails before the fix and passes after it.
- No gate shares its temporary directories with another running at the same time, so one gate's
  housekeeping never removes another's scratch repos.
- `./check.sh` passes, and the 420 guarantees (no automatic gc or maintenance, git's message in a
  failing test's report) still hold, their tests unchanged.
- **Moves O3:** a gate goes red only for a fault in the change, never because another gate ran
  beside it.

## Adds or removes

It fixes how the test runs are isolated, most likely by giving each gate its own temporary base
(pytest's `--basetemp`, or a per-run `TMPDIR`) rather than adding a retry. A retry would only hide
the fault and slow every red gate, so it is not the fix. If the cause is something other than
shared temp directories, the fix removes that cause instead and says why.

## Affected

- **Area:** the test harness and the gate command.
- **Files & components:** `tests/conftest.py`, `check.sh`, `tests/test_git_harness.py`, possibly
  `pyproject.toml`'s `[tool.pytest.ini_options]`.
- **Downstream:** every gate this repo runs: build rounds, landing gates, the hand gate, and a
  person's own `./check.sh`. CI runs the same suite.
- **Contracts:** the Windows rules in AGENTS.md (a temp path built portably, `newline="\n"` on
  any write) and `check.sh` staying the one gate command.

## Constraints

- No retry of failed tests or git calls: the fix removes the cause.
- `./check.sh` stays runnable by hand with no arguments, and many copies can run at once.
- Temporary directories are still cleaned up, so a busy day doesn't fill the disk.
- The portable tests still pass on Windows (CI's Windows job).

## Open questions

- Is pytest's cleanup of older numbered session directories really what removes the live
  directory, or is it something else (another tool's temp cleanup, the machine's)? The builder
  finds out before fixing.

## Approach

First confirm the cause: read how pytest 9 numbers and removes its session directories under
`pytest-of-<user>`, and reproduce two sessions running at once where one's start removes the
other's `tmp_path`. Then isolate each gate: have `check.sh` (or `conftest.py`) give every pytest
session its own base temp directory, removed when the session ends, so no other session's start
can reach it. Add a test that proves two sessions can no longer touch each other's temp base,
and record the cause and the evidence in `notes.md`. If the cause turns out to be different,
fix that cause instead and say why in the report.
