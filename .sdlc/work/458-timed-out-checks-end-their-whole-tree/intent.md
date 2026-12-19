---
id: 458
slug: timed-out-checks-end-their-whole-tree
tier: 1
impact: patch
stage: shipped
created: 2026-12-19
opened: 2026-12-19T07:23Z
updated: 2026-12-19
shipped: 2026-12-19
idea: [2026-12-19-15, 2026-12-19-16]
depends_on: [456]
serves: [O3]
origin: self
fixes: [2026-12-19-15, 2026-12-19-16]
---

# 458 — A timed-out check ends its whole process tree, and no test waits on real memory

## Problem

Two bugs turned 456's first landing into a 30-minute stall and then kept the machine short of
memory afterwards.

**A check that times out leaves its children running (2026-12-19-15).** `_run_check()` in
`plugins/factory/scripts/factory.py` runs the base branch's `[commands] check` with
`subprocess.run(_sh(command), timeout=GATE_TIMEOUT)`. On a timeout Python kills only the `sh -c` it
started: `uv`, pytest and every xdist worker live on, reparented to launchd, holding their memory
and CPU. After 456's landing gate timed out at 1800 s, 8 pytest processes (~2.6 GB) were still
running 46 minutes later, and stopping them took the macOS memory-pressure level from 2 to 1. The
leak compounds: a leaked run's memory is the pressure that makes the next gate wait. `sdlc.py`'s
`cmd_accept()` (acceptance checks, `CHECK_TIMEOUT`) and `cmd_gate()` (the hand gate,
`GATE_TIMEOUT`), and the factory's `_run_setup()`, run a host's command the same way. The fix
already exists twice: `sdlc.py`'s `_kill_group()` ends a timed-out skills' cases scope (325), and
`landing.py`'s pinned copy ends a timed-out probe (365), each started in its own process group
(`start_new_session`, or `CREATE_NEW_PROCESS_GROUP` on Windows).

**A test waits on the machine's real memory (2026-12-19-16).**
`tests/test_machine.py::test_measuring_never_changes_a_step` calls `monkeypatch.undo()` halfway
through. That also undoes conftest's autouse `no_memory_reading` stub, so its second half (the
`check` step) reads real memory and, under pressure, sleeps in `machine_slots()`'s memory wait for
up to `SLOT_WAIT`, longer than the gate's timeout. 456's landing gate stopped at 99% with this test
in `time.sleep(MEMORY_POLL)` while the other 7,143 tests had passed. It only hangs when the
machine is short of memory, so it reads as a flaky gate.

## Outcome

- A host command the scripts run under a timeout (the factory's gate and `check` through
  `_run_check()`, its `_run_setup()`, and `sdlc.py`'s `accept` and hand `gate`) runs in its own
  process group, and on a timeout the whole group is ended, as a timed-out cases scope or probe is
  now. A test starts a check that spawns a long-lived grandchild, times it out, and proves no
  process of the group is left.
- The timeout still records what it records today (`Exit: timeout`, the output's tail), and the
  slots it held are let go.
- `test_measuring_never_changes_a_step` never reads the machine's memory in either half, and a
  test proves the memory stub is still in place after its `undo()` (or that no test in the module
  undoes it), so a machine under pressure can't stall the suite through it.

## Adds or removes

Adds nothing new: it moves four existing call sites onto the process-group start and the
`_kill_group()` the cases scope and the probe already use, sharing one copy per script rather than
writing a fifth. Removing the timeouts instead would let a hung check hold its slots forever.

## Affected

- **Area:** the factory's host-command runner and `sdlc.py`'s acceptance checks and hand gate;
  the machine tests.
- **Files & components:** `plugins/factory/scripts/factory.py` (`_run_check()`, `_run_setup()`, a
  copy of `_kill_group()` pinned to `sdlc.py`'s), `scripts/sdlc.py` (`cmd_accept()`,
  `cmd_gate()`), `tests/test_machine.py`, and the tests that pin the copies
  (`tests/test_modules.py`, `tests/test_windows.py`, `tests/test_git_reads.py`).
- **Downstream:** every gate, landing gate, hand gate and acceptance check, in this repo and in a
  host; only what happens after a timeout changes.
- **Contracts:** the scripts run on Windows (`tests/test_windows.py`: `os.killpg` and `signal`'s
  POSIX names only inside the function that needs them, `taskkill /T` on Windows); `_sh()` stays
  the one way a host's command runs; a copy of a function across scripts is pinned by a test.

## Constraints

- A check that finishes in time behaves exactly as now: same exit, output, record and env.
- `child_env()` and `SDLC_CPUS` still reach the command; a new process group doesn't drop them.
- Ctrl-C on a person's own gate still stops it (a new session no longer gets the terminal's
  SIGINT, so the parent ends the group on KeyboardInterrupt too).

## Open questions

- Should the agent's own per-command wrapper (`command-run`, the `CLAUDE_CODE_SHELL_PREFIX`
  wrapper) get the same group kill, or does the Bash tool's own timeout already end its tree?

## Approach

Give `factory.py` a copy of `sdlc.py`'s `_kill_group()` (pinned by `tests/test_modules.py`, as
`landing.py`'s is), and run `_run_check()` and `_run_setup()` through `Popen` with the
process-group start `landing.py`'s probe uses: `communicate(timeout=GATE_TIMEOUT)`, and on
`TimeoutExpired` (or `KeyboardInterrupt`) `_kill_group(proc)` before re-raising, so callers that
catch `subprocess.TimeoutExpired` today keep working. Do the same in `sdlc.py`'s `cmd_accept()` and
`cmd_gate()` with its own `_kill_group()`. Add a portable-where-possible test that times out a
command whose grandchild sleeps, and asserts the grandchild is gone. In
`test_measuring_never_changes_a_step`, scope the first half's patches with `monkeypatch.context()`
(or set `memory_pressure` back to `lambda: None` after the `undo()`), and add a guard test that
fails when a test in `tests/test_machine.py` calls `monkeypatch.undo()` without re-stubbing memory.
