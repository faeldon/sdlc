---
id: 673
slug: tidy-after-in-process-tests
tier: 1
impact: none
stage: shipped
created: 2026-12-29
opened: 2026-12-29T02:41Z
updated: 2026-12-29
shipped: 2026-12-29
idea: [2026-12-29-7, 2026-12-29-9]
depends_on:
serves: [O6]
origin: self
---

# 673 — What the in-process test change left undone

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Change 670 moved many tests in-process and left three things undone, each filed when it landed:

- **A real 3 s wait.** `tests/test_host_cases.py::test_a_timed_out_scope_takes_its_children_with_it`
  waits out a real 3 s limit, because `_host_scope()` in `scripts/sdlc.py` calls
  `proc.communicate()` itself, with its own copy of the timeout and Ctrl-C handling, where the
  acceptance checks, the gate and the worktree setup go through `_communicate_whole()`. A test
  can wrap that helper and shorten the one limit that must run out; it cannot wrap this call.
- **A guard with a gap.** The in-process mode's guard (`_Guarded` in `tests/in_process.py`)
  refuses a script process started outside the boundary set, but only when `sdlc.py`,
  `factory.py` or `uv --script` is the argv itself. A child started as `sh -c "… sdlc.py …"`
  passes unseen, so `test_open_seed_writes_the_approved_intent` and
  `test_spike_check_holds_the_pool_and_writes_no_record` would pass unmarked, and only
  `test_the_boundary_set_is_named` holds their mark.
- **Real launches left in one file.** `tests/test_factory_tune.py` still sends `REAL_SDLC` through
  a real launcher in the tests past `_no_core_run`, beyond the one test 670 keeps real.

## Outcome

- `_host_scope()` waits through `_communicate_whole()`, and the timed-out-scope test shortens only
  the hanging scope's limit, as the acceptance tests do. A scope that times out is still killed
  with everything it started, is still reported `timed out after <limit>s`, and a Ctrl-C still
  ends its group.
- The guard refuses a `sh -c` child whose command runs `sdlc.py` or `factory.py`, so each of the
  two tests fails when its `real_processes` mark is removed.
- The remaining `REAL_SDLC` calls in `tests/test_factory_tune.py` go through
  `in_process.sdlc_stand_in`, the one kept real staying real.
- No test is renamed, merged or deleted.

## Adds or removes

It removes a copy of the timeout handling in `_host_scope()` in favour of the helper beside it,
and removes real launches from one test file. It adds one refusal to a test-only guard. No rule,
check or config key is added to the plugin.

## Affected

- **Area:** the host cases scope's wait, and the tests' in-process harness.
- **Files & components:** `scripts/sdlc.py` (`_host_scope()` alone), `tests/in_process.py`,
  `tests/test_host_cases.py`, `tests/test_factory_tune.py`, and the seed and spike test files only
  if the guard's new refusal needs their marks restated.
- **Downstream:** a host with `[cases]`: its scope's timeout behaves as before.
- **Contracts:** a host's command is killed whole on a timeout (`_kill_group()`), never its `sh`
  alone; `_communicate_whole()` has a copy in `factory.py` pinned by a test, which this does not
  change; `REAL_PROCESS_TESTS` is the one boundary list, pinned by
  `test_the_boundary_set_is_named`; the Windows rules for any `subprocess` call.

## Constraints

- What `_host_scope()` returns is unchanged for every case: a scope that ran, one that failed, one
  that printed another shape, one that timed out.
- The guard's new refusal reads the command text of an `sh -c` argv only; a git argv is never
  refused, and a host's own command that names neither script still runs.
- The third of 670's three unmarked tests, `test_spike_runs_only_git_and_sdlc`, starts its child
  through its own `Popen`, which this guard cannot see: it stays held by the boundary list alone.

## Open questions

- Does the guard match `sh -c` by the scripts' file names in the command text, or by something
  narrower? A match on names is simple and could refuse a command that only mentions one.

## Approach

`_host_scope()` calls `_communicate_whole(proc, CASE_SCOPE_TIMEOUT)` and keeps its own
`TimeoutExpired` branch for the `unread` answer, dropping its duplicate kill and `BaseException`
branches, which the helper already has. `tests/test_host_cases.py`'s test wraps
`sdlc._communicate_whole` to hand the hanging scope a short limit, as `tests/test_acceptance.py`
does, and keeps its assertions. In `tests/in_process.py`, `_script_argv()` also answers true for an
`sh -c <command>` argv whose command names `sdlc.py` or `factory.py`, with a test in the file that
pins the boundary set showing each of the two tests refused when unmarked. In
`tests/test_factory_tune.py`, the launcher calls past `_no_core_run` go through the stand-in.

Nits taken in: 2026-12-29-8.
