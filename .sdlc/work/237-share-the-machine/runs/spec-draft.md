---
id: 237
slug: share-the-machine
kind: spec
created: 2026-12-02
updated: 2026-12-02
---

# 237 — Host commands share the machine's cores, and gates wait out memory pressure · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.

## Requirements

Nits taken in: none

Assumptions checked in the code. Both scripts declare `requires-python = ">=3.11"`, so
`os.process_cpu_count()` (3.13+) is not always there. The factory's `gate_jobs` is read from the
base branch by `_gate_jobs()` through `load_config()`. The hand gate reads it with its own copy,
`_gate_jobs_at()`, and only while the factory is enabled. `_run_check()` (factory) and
`cmd_gate()`'s one `subprocess.run` (sdlc) are the only places a host's check or build runs.
`_claude()` is the only caller of `agent_env()`. `gate_slot()` serves both `cmd_gate()` and
`cmd_check()`. A slot wait past `SLOT_WAIT` raises `SlotWaitExpired`, which a build round's gate
turns into a park on `SLOT_BUSY` and a landing's gate into a `problem`. `RESOURCE:` in
`runs/parked.md` accepts any text, in `factory.py` and in `factory_records.py` alike.

1. **R1. The share.** `factory.py`'s `cpu_share(jobs)` returns the usable cores divided by `jobs`,
   rounded down and never below 1. Usable cores are `os.process_cpu_count()` where Python has it,
   else `len(os.sched_getaffinity(0))` where the platform has that, else `os.cpu_count()`, else 1.
   `test_the_share_divides_the_cores` fails unless each of these, with the core count stood in,
   gives the result shown: 18 cores and `jobs = 2` → 9, 18 and 1 → 18, 3 and 4 → 1, and an unknown
   count → 1.
2. **R2. The check and the build get it.** `_run_check()` runs its command with an environment of
   `os.environ` plus `SDLC_CPUS=<cpu_share(gate_jobs)>`, so `gate`, `gate --land`,
   `gate --land --build` and `check` all have it. Any `SDLC_CPUS` already in the environment is
   overwritten. `test_the_gate_gives_its_check_the_share` (a check that writes `$SDLC_CPUS` to a
   file, with `gate_jobs = 2` and the core count stood in) fails unless the file says the share,
   and so does the same test for `check` and for `gate --land --build`.
3. **R3. Agents get it.** `agent_env(root)` returns what it returns today (the loops' markers still
   left out) plus `SDLC_CPUS=<cpu_share(gate_jobs)>`, with `gate_jobs` from the base branch.
   `_claude()` passes its `cwd`. `test_an_agent_session_gets_the_share` fails if the variable is
   missing or wrong, and the existing marker test (`tests/test_autopilot.py`) still passes when
   called with a root.
4. **R4. The hand gate gets it.** `sdlc.py gate` runs the check with `SDLC_CPUS` set from its copy
   of `cpu_share()`. While the factory is enabled the share uses `gate_jobs` as `_gate_jobs_at()`
   reads it. Without the factory it uses 1, so the share is every usable core.
   `test_the_hand_gate_gives_its_check_the_share` covers both cases.
5. **R5. The copies stay the factory's.** `test_the_share_copies_are_the_factorys` fails unless,
   for the same stood-in core counts and jobs, `sdlc.cpu_share()` equals `factory.cpu_share()`,
   and `SDLC_CPUS` (the variable's name) is the same constant in both scripts.
6. **R6. The memory reading.** `memory_pressure()` returns True, False, or None for "no reading".
   It reads each platform as follows:
   - **macOS:** `sysctl -n kern.memorystatus_vm_pressure_level`. Pressure is a level of 2 (warn)
     or more.
   - **Linux:** `/proc/pressure/memory`. Pressure is a `some avg10=` of `MEMORY_PSI` (10.0) or
     more. Where PSI is missing, `/proc/meminfo` is read instead, and pressure is `MemAvailable`
     below `MEMORY_FREE` (10%) of `MemTotal`.
   - **Windows:** `GlobalMemoryStatusEx` through `ctypes`, imported inside the function. Pressure
     is a `dwMemoryLoad` of `MEMORY_LOAD` (90) or more.
   - **Anywhere else:** None.

   Any error, missing file, bad parse or non-zero exit is None. Parsing is pure:
   `pressure_of(system, text)` takes each platform's raw text (Windows' load as text).
   `test_pressure_is_read_from_each_platforms_text` fails unless a table of samples (normal, warn,
   critical, PSI present and absent, garbage, empty) gives the expected True/False/None.
7. **R7. No reading never waits.** With `memory_pressure()` stood in to return None, or to raise,
   `gate_slot()` takes a free slot at once, prints nothing about memory, and yields `waited` 0.0
   (`test_no_memory_reading_never_waits`).
8. **R8. The factory's gate waits out pressure before it takes a slot.** In `gate_slot()`, when a
   slot is free, the memory reading is taken before the slot is kept. Under pressure the slot is
   released at once, and `<change>: waiting for memory (the machine reports memory pressure)` is
   printed once on stderr. The memory is read again every `MEMORY_POLL` (5 s) while slots stay
   free. The slot wait and the memory wait share one clock from the gate's start, bounded by
   `SLOT_WAIT`, and `waited` counts both. `test_a_gate_waits_while_memory_is_short` (a reading
   stood in as True, then False) fails unless the line is printed exactly once, the check runs
   only after the reading clears, and `waited` covers the wait.
9. **R9. A memory wait past its bound names memory.** In the factory, a memory wait still under
   pressure at `SLOT_WAIT` raises `MemoryWaitExpired`, a subclass of `SlotWaitExpired`, so every
   existing `except` still catches it. What each command then does:
   - **A build round's gate** parks on `MEMORY_BUSY` (`resource: memory`,
     `holder: other processes`), not `gate slot`.
   - **A landing's gate** gives a `problem` naming `memory`.
   - **`check`** prints `no memory came free in …, so the check didn't run` and exits 1.

   `test_a_memory_wait_past_its_bound_parks_on_memory` and
   `test_a_landing_gate_past_its_memory_wait_names_memory` (each with `SLOT_WAIT` shrunk) fail
   otherwise. The slot-wait tests in `tests/test_factory_park.py` still pass unchanged.
10. **R10. The hand gate waits the same way.** `_hand_slot()` reads memory the same way, through
    sdlc's copies of `memory_pressure()`, `pressure_of()`, `MEMORY_POLL` and the thresholds. It
    prints `<change>: waiting for memory (the machine reports memory pressure), up to 30 minutes`
    once, and shares its `SLOT_WAIT` clock with the slot wait. Past the bound it raises
    `MemoryTimeout(SlotTimeout)`, and `cmd_gate()` refuses with
    `the machine stayed short of memory for 30 minutes: nothing was judged, run it again`, exit 1,
    record untouched. Without the factory the hand gate takes no slot and reads no memory, as
    today: `test_without_the_factory_the_hand_gate_takes_no_slot` still passes.
    `test_a_hand_gate_waits_while_memory_is_short` and `test_a_hand_gate_past_its_memory_wait_refuses`
    fail otherwise.
11. **R11. The memory copies stay the factory's.** `test_the_memory_copies_are_the_factorys` fails
    unless sdlc's `pressure_of()` agrees with the factory's on R6's whole sample table, and
    `MEMORY_POLL`, `MEMORY_PSI`, `MEMORY_FREE` and `MEMORY_LOAD` are equal.
12. **R12. The scripts still run on Windows.** `ctypes` and the `/proc` reads stay inside the
    function that needs them. The `sysctl` call is a list argv with `encoding="utf-8"` and
    `errors="replace"`, never `shell=True`. R1, R6, R7, R11 and the share tests are marked
    `portable`. `tests/test_windows.py` passes unchanged.
13. **R13. This repo's check uses the share.** `check.sh` runs `uv run --quiet --group dev pytest -q
    -n "${SDLC_CPUS:-auto}"`. `test_check_sh_takes_the_share` (reads `check.sh`) fails if the line
    loses the fallback or the variable. With `SDLC_CPUS` unset, `./check.sh` behaves as today.
14. **R14. The docs say it.** `docs/REFERENCE.md` gets these edits:
    - Under `[commands]`, or beside *A host resource the check waits on*: `SDLC_CPUS`, what it
      holds (cores ÷ the base branch's `gate_jobs`, at least 1, every core without the factory),
      that a check may ignore it, and examples (`pytest -n "${SDLC_CPUS:-auto}"`,
      `make -j"$SDLC_CPUS"`, `--jobs`).
    - In the hand-gate paragraph: the memory wait and its refusal.
    - Where the retro's gate `wait` figure is described: that it now counts a memory wait too.

    `plugins/factory/README.md`'s *One gate at a time* bullet gets the same, plus the agents' share
    and the park on `memory`, and its `gate_jobs` line in the config sample says it also sets the
    share. `docs/CONTRIBUTING.md`, *The gate*, says `check.sh` takes `SDLC_CPUS` when a gate gives
    it.

## Design

**One share, two copies.** `cpu_share(jobs: int) -> int` and the constant `SDLC_CPUS =
"SDLC_CPUS"` go in `factory.py` beside `gate_slot()`. Their copies go in `sdlc.py` in the
gate-slot block (the comment listing the copies gains their names). Both scripts pick the core
count the same way, never by version check:

```python
count = getattr(os, "process_cpu_count", None)
cores = (
    (count() if count else None)
    or (len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None)
    or os.cpu_count()
    or 1
)
```

The plan splits that line to fit the formatter.

**Where it's given.**
- `_run_check(root, command, capture, jobs)` gains `jobs`. Its two `subprocess.run` calls pass
  `env={**os.environ, SDLC_CPUS: str(cpu_share(jobs))}`. `cmd_gate()` and `cmd_check()` pass
  `cfg["gate_jobs"]`, already loaded.
- `agent_env(root)` adds the same key, with `load_config(root)[0]["gate_jobs"]`. `_claude(argv,
  cwd)` calls `agent_env(cwd)`. `cwd` is the change's worktree or the main checkout, both in the
  same repo, so `_base_factory()` reads the same base branch either way.
- `sdlc.py`'s `cmd_gate()` computes `share = cpu_share(jobs or 1)` and passes the same `env=` to
  its one `subprocess.run`. Nothing else in `sdlc.py` gains the variable.

The overwrite is deliberate: the share is the script's to set, not a person's (config for it is
out of scope).

**The memory reading.** `memory_pressure() -> bool | None` dispatches on `sys.platform`. It gets
the raw text (the `sysctl` output, `/proc/pressure/memory` falling back to `/proc/meminfo`, or the
Windows load as a number turned to text) and returns `pressure_of(system, text)`. The whole body
sits in a `try` that turns any exception into None. `pressure_of` is pure, which is what lets the
two copies be pinned by behaviour on one sample table. Stand-ins in the tests patch
`memory_pressure` on the module.

**The wait, inside the slot helper.** `gate_slot()` and `_hand_slot()` keep their shape. When the
poll finds a free slot `k`:

```
if memory_pressure() is True:
    _unlock(fds[k]); say "waiting for memory" once; if elapsed >= SLOT_WAIT: raise MemoryWaitExpired
    sleep(MEMORY_POLL); continue
held = k
```

Pressure is read only when a slot is free. That keeps the `sysctl` calls to one per `MEMORY_POLL`
rather than four a second. It also means a gate that waited out a full slot reads memory at the
moment it would start, which is the moment that matters. The two "waiting" lines are separate, so
a gate that waits first for a slot and then for memory says both, once each. The slot holds no
lock while it waits for memory, so other gates' slot waits are unchanged.

**Past the bound.** `MemoryWaitExpired(SlotWaitExpired)` takes the same `waited` argument with
the message `no memory came free in …`. In `cmd_gate()` the `except SlotWaitExpired as e:` branch
picks `busy = dict(MEMORY_BUSY if isinstance(e, MemoryWaitExpired) else SLOT_BUSY)`. From there
`_gate_busy()` parks or gives a landing `problem` as it does today, with the resource `memory`.
`verdicts`, `park --wait`, autopilot's park handling and the train's stop read the park
generically, so none of them changes. `cmd_check()` already prints `str(e)`. The hand gate's
`except SlotTimeout as e:` refuses with the memory wording when `isinstance(e, MemoryTimeout)`.

**Edge cases.** These have a single answer in the code:
- Outside a git repo, `gate_slot()` yields at once: no slots, so no memory wait.
- `gate_jobs = 1` gives a share of every core: the additive constraint.
- A reading that flips between polls is just read again.
- `cpu_count()` returning None gives a share of 1.

**Tests' homes.**
- Share and reading (R1, R6, R7): `tests/test_factory_gate.py`.
- Factory waits and parks (R8, R9): `tests/test_factory_park.py`.
- Agent env (R3): `tests/test_autopilot.py`, beside the marker test.
- Hand gate and copies (R4, R5, R10, R11): `tests/test_hand_gate.py`.
- `check.sh` (R13): `tests/test_hand_gate.py`, or the docs test that already reads repo files.

## Contracts touched

- **`_run_check()` and `factory.py agent` are the only places the factory runs a host's command
  or `claude`** (AGENTS.md, *The factory*). Both stay the only places. The environment is built
  inside each, and no new `subprocess.run` of a host's command appears. The `sysctl` call is the
  OS's, not a host's.
- **The hand gate's copies are pinned by `tests/test_hand_gate.py`.** Every new copy
  (`cpu_share`, `SDLC_CPUS`, `pressure_of`, the four memory constants) gets a pinning test (R5,
  R11). The comment at `sdlc.py`'s gate-slot block lists them, as it does `SLOT_NAME` and the rest.
- **The scripts run on Windows** (`tests/test_windows.py`). Platform modules (`ctypes`'s
  `windll`) are imported in the function only. The one subprocess is text-mode with
  `encoding="utf-8"`. No `shell=True` is added (R12).
- **`gate_jobs` is read from the base branch.** The share reads the value the slots already use
  (`load_config()` in the factory, `_gate_jobs_at()` in sdlc), so a change can't give its own
  check or agents more cores.
- **`factory.py` never imports `sdlc.py`, and core's copies of a run's records live in
  `factory_records.py`.** No record shape changes: `RESOURCE: memory` is a value the existing
  `RESOURCE_RE` reads in both. `Waited:` keeps its format and now counts the memory wait. The
  REFERENCE.md sentence on the retro's `wait` figure is updated rather than left false.
- **Writes before a WAIT.** Nothing here writes outside the gate's own record and park, which
  already exist.
- **Out of scope.** The intent rules out memory waits outside the gate, slots for agents, config
  for the share, and ship's and retro's commands. `accept`, `retro.evidence` and ship's behaviour
  check get no variable.

No invariant needs to change.

## Alternatives rejected

- **Holding the slot while waiting for memory.** This would stop two gates from starting together
  when pressure clears. But it blocks other gates' slot waits behind a reading they could have
  passed, and the intent says the wait comes before taking a slot. With `gate_jobs = 1` the two
  are the same.
- **A memory wait before the slot loop only.** A gate that waits an hour for a slot would start
  without a second look at memory, which is exactly when the machine was busiest.
- **Reading memory on every 0.25 s slot poll.** That's four `sysctl` processes a second per
  waiting gate. `MEMORY_POLL` keeps it to one every 5 s.
- **A `--resource` of its own with its own bound.** One clock keeps a gate's total wait within
  what autopilot and the train already plan for (`SLOT_WAIT`). A separate bound would stretch it
  without anyone deciding to.
- **Honouring an `SDLC_CPUS` already in the environment.** A builder session would hand its share
  to the gate it starts, and an unrelated value in a person's shell would quietly cap the gate.
  Config for the share is out of scope.
- **Dividing by the number of running agents and gates.** No count of live agents exists, slots
  for agents are out of scope, and a share that changes from moment to moment can't be pinned by
  a test.
- **`psutil`.** It's a new dependency in two PEP 723 blocks and `pyproject.toml`, compiled on some
  platforms, for three small reads the standard library already gives.
- **macOS `vm.memory_pressure`.** It's a different counter from the kernel's pressure level. The
  memorystatus level is the one Activity Monitor's pressure graph follows: 1 normal, 2 warn,
  4 critical.

## Verification

```bash
uv run --group dev pytest -q tests/test_hand_gate.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_autopilot.py
uv run --group dev pytest -q -m portable
./check.sh
SDLC_CPUS=2 ./check.sh
sysctl -n kern.memorystatus_vm_pressure_level        # on macOS: prints 1, 2 or 4
```

What healthy output looks like:
- **The named tests:** all pass, including every new R-test above.
- **`-m portable`:** passes. CI's Windows job runs the same tests.
- **`./check.sh`:** green, with pytest's header showing as many workers as cores (`-n auto`).
- **`SDLC_CPUS=2 ./check.sh`:** green, with pytest-xdist reporting 2 workers.
- **`sysctl`:** if it prints an error or nothing instead, R6's macOS source has to be checked
  before the build goes on, and the reading reports None there.

A factory gate's record on this repo shows `Waited: 0.0` on an idle machine, as today. Under
pressure, stderr shows the memory line once.

## Boundaries

- **Always:** give `SDLC_CPUS` to every host check and build the scripts run, and to every agent
  session. Count a missing or failed reading as no pressure. Say once why a gate waits. Keep the
  hand gate's copies pinned.
- **Ask first:** changing the thresholds (`MEMORY_PSI`, `MEMORY_FREE`, `MEMORY_LOAD`, the macOS
  level) from the values here. Making the hand gate without the factory wait on memory.
- **Never:** read a host's config for the share, wait on memory outside a gate slot, give
  `accept`, ship or retro commands the variable, add a dependency, or name a machine or host repo.

