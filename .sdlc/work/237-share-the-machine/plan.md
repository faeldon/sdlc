---
id: 237
slug: share-the-machine
kind: plan
created: 2026-12-02
updated: 2026-12-02
---

# 237 — Host commands share the machine's cores, and gates wait out memory pressure · plan

> Written by the builder after reading `factory.py`'s gate block (`gate_slot()`, `_run_check()`,
> `cmd_gate()`, `cmd_check()`, `_gate_busy()`, `agent_env()`, `_claude()`), `sdlc.py`'s hand gate
> (`_hand_slot()`, `_gate_jobs_at()`, `cmd_gate()`) and the tests that pin them.

## Files to change

- `plugins/factory/scripts/factory.py`: `SDLC_CPUS`, `cpu_share()`; `MEMORY_POLL`, `MEMORY_PSI`,
  `MEMORY_FREE`, `MEMORY_LOAD`, `pressure_of()`, `memory_pressure()`; `MemoryWaitExpired`; the
  memory wait inside `gate_slot()`; `_run_check()` gains `jobs` and passes `env=`; `cmd_gate()`
  picks `MEMORY_BUSY` for a memory expiry; `agent_env(root)` adds the share, `_claude()` passes
  `cwd`.
- `scripts/sdlc.py`: copies of `SDLC_CPUS`, `cpu_share()`, the four memory constants,
  `pressure_of()`, `memory_pressure()`; `MemoryTimeout(SlotTimeout)`; the memory wait inside
  `_hand_slot()`; `cmd_gate()` passes `env=` and refuses a memory timeout in its own words. The
  gate-slot comment lists the new copies.
- `check.sh`: `pytest -q -n "${SDLC_CPUS:-auto}"`.
- `tests/test_factory_gate.py`: R1, R2, R6, R7 tests.
- `tests/test_factory_park.py`: R8, R9 tests.
- `tests/test_autopilot.py`: R3 test; the marker test calls `agent_env(root)`.
- `tests/test_hand_gate.py`: R4, R5, R10, R11, R13 tests.
- `docs/REFERENCE.md`, `plugins/factory/README.md`, `docs/CONTRIBUTING.md`: R14; `AGENTS.md`'s
  one-line summary of `check.sh` too, which said `pytest -n auto`.
- `tests/conftest.py` (built, not planned): an autouse fixture standing in "no reading" for every
  loaded copy of the scripts' `memory_pressure()`, unless a test is marked `real_memory`
  (registered in `pyproject.toml`). Without it every in-process test gate reads this machine's
  memory, and a suite run under pressure stalls its own gates for up to `SLOT_WAIT`.
- `tests/factory_helpers.py` (built, not planned): R6's sample table, `PRESSURE_SAMPLES`, read by
  both the factory's test and the hand gate's pinning test.
- `.sdlc/work/237-share-the-machine/checks.md`: R14's acceptance check.
- `spec.md` and `runs/spec-draft.md`: the Design's one-line `cores = ...` snippet wrapped as
  `ruff format` wraps it, both copies alike, because `ruff format --check .` reads a `python` block
  in Markdown and the gate failed on it. No requirement changed.

Reused, not re-derived: `_gate_jobs()`/`load_config()` (factory) and `_gate_jobs_at()` (sdlc) for
the jobs; `_gate_busy()` for the park and the landing's `problem`; `_wait_text()` for the hand
gate's wording.

## Work order

1. **The share in the factory** (R1, R2): `cpu_share()`, `_run_check(jobs)` with `env=`;
   `cmd_gate()` and `cmd_check()` pass `cfg["gate_jobs"]`. Tests for the arithmetic and for
   `gate`, `check` and `gate --land --build` seeing `$SDLC_CPUS`.
2. **Agents** (R3): `agent_env(root)`, `_claude()` passes `cwd`; the marker test updated.
3. **The hand gate's share** (R4, R5): sdlc's copies, `env=` in `cmd_gate()`; the pinning test.
4. **The reading** (R6, R12): `pressure_of()`, `memory_pressure()` in the factory; the sample
   table test.
5. **The factory's wait** (R7, R8, R9): `gate_slot()` reads memory when a slot is free;
   `MemoryWaitExpired`, `MEMORY_BUSY` in `cmd_gate()`, `check`'s wording.
6. **The hand gate's wait** (R10, R11): sdlc's copies, `_hand_slot()`, `MemoryTimeout`, its
   refusal; the pinning test.
7. **`check.sh`** (R13) and its test.
8. **Docs** (R14) and `checks.md`.

Built as planned, plus `_short_of_memory()` in both scripts: `gate_slot()` and `_hand_slot()` read
memory through it, so a stand-in that raises (R7) still counts as no pressure.

## Tests

- R1 `test_the_share_divides_the_cores` (portable; cores stood in through `os` attributes).
- R2 `test_the_gate_gives_its_check_the_share`, parametrized over `gate`, `check`,
  `gate --land --build`.
- R3 `test_an_agent_session_gets_the_share`; `test_take_markers_moves_both_markers_out_of_the_env`
  still passes with a root.
- R4 `test_the_hand_gate_gives_its_check_the_share`, factory on (`gate_jobs = 2`) and off.
- R5 `test_the_share_copies_are_the_factorys` (portable).
- R6 `test_pressure_is_read_from_each_platforms_text` (portable), plus
  `test_a_failed_reading_is_none` for `memory_pressure()`'s error path.
- R7 `test_no_memory_reading_never_waits` (portable), None and raising.
- R8 `test_a_gate_waits_while_memory_is_short`.
- R9 `test_a_memory_wait_past_its_bound_parks_on_memory` (gate parks, check exits 1),
  `test_a_landing_gate_past_its_memory_wait_names_memory`.
- R10 `test_a_hand_gate_waits_while_memory_is_short`, `test_a_hand_gate_past_its_memory_wait_refuses`;
  `test_without_the_factory_the_hand_gate_takes_no_slot` unchanged.
- R11 `test_the_memory_copies_are_the_factorys` (portable).
- R12 `tests/test_windows.py` unchanged.
- R13 `test_check_sh_takes_the_share` (portable).
- R14 docs: `checks.md`, *The docs name the share and the memory wait*.
- The conftest stand-in: `test_a_test_never_reads_this_machines_memory` (portable).

## Rollback

`git revert` undoes all of it. Nothing is written outside the repo but what already was: the gate
slots' lock files and a park in `runs/parked.md` that may now name `memory`, which `park --clear`
or the next attempt removes as it does any park.
