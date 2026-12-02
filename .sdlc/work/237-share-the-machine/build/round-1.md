I built all 14 requirements of 237. The tests for them pass: 426 across the six affected test files, including the 56 new or changed ones. The change is left uncommitted for `/sdlc:ship`.

**The full suite has no recorded result from me.** My one complete run of the slot-taking `check` failed on two lines over 100 characters, which I then fixed. The rerun was killed at its time limit before it ended, so it has no exit code and I'm not claiming a result from it. The script's own gate runs the whole suite next.

### What was built

1. **The core share** (R1, R2): `cpu_share()` divides the usable cores by `gate_jobs`, never below 1. `_run_check()` takes `jobs` and sets `SDLC_CPUS` over any value already set, so `gate`, `check` and `gate --land --build` all get it.
2. **Agents** (R3): `agent_env(root)` adds the share from the base branch's `gate_jobs`, and `_claude()` passes its `cwd`.
3. **The hand gate's share** (R4, R5): `sdlc.py` has copies of `SDLC_CPUS` and `cpu_share()`, pinned to the factory's. With the factory it uses `gate_jobs`; without it, every core.
4. **The memory reading** (R6, R12): `pressure_of()` parses each platform's raw text and `memory_pressure()` reads the machine. `ctypes` and the `/proc` reads stay inside the function, and `sysctl` is called as a list with `encoding="utf-8"`.
5. **The factory gate's wait** (R7–R9): `gate_slot()` reads memory only when a slot is free. Under pressure it lets the slot go, says so once, and reads again every `MEMORY_POLL`, on the same `SLOT_WAIT` clock as the slot wait. Past the limit it raises `MemoryWaitExpired`, a kind of `SlotWaitExpired`:
   - a build round's gate parks on `memory`, held by `other processes`;
   - a landing's gate gives a `problem` naming memory;
   - `check` exits 1 with `no memory came free in …`.
6. **The hand gate's wait** (R10, R11): `_hand_slot()` waits the same way, through copies pinned to the factory's. Past the limit it raises `MemoryTimeout(SlotTimeout)`, and `cmd_gate()` refuses with "the machine stayed short of memory for …", leaving the record untouched.
7. **`check.sh`** (R13): it runs `pytest -q -n "${SDLC_CPUS:-auto}"`.
8. **Docs** (R14):
   - `docs/REFERENCE.md` has a new section, *The machine's share: `SDLC_CPUS`*, the memory wait in the hand-gate paragraph, and a corrected sentence on the retro's `wait` figure.
   - `plugins/factory/README.md` gets the same in its *One gate at a time* bullet, plus a note on its `gate_jobs` config line.
   - `docs/CONTRIBUTING.md` and `AGENTS.md`'s summary of `check.sh` say it takes the share.

### Tests added

| Requirement | Test |
|---|---|
| R1 | `test_the_share_divides_the_cores`, `test_the_share_falls_back_to_the_affinity_then_the_count` |
| R2 | `test_the_gate_gives_its_check_the_share` [gate, check, gate --land --build] |
| R3 | `test_an_agent_session_gets_the_share`; the existing marker test now passes a root |
| R4 | `test_the_hand_gate_gives_its_check_the_share` [factory, no-factory] |
| R5 | `test_the_share_copies_are_the_factorys` |
| R6 | `test_pressure_is_read_from_each_platforms_text` (28 samples), `test_a_failed_reading_is_none`, `test_this_machine_reads_without_an_error` |
| R7 | `test_no_memory_reading_never_waits` [none, raises] |
| R8 | `test_a_gate_waits_while_memory_is_short` |
| R9 | `test_a_memory_wait_past_its_bound_parks_on_memory`, `test_a_landing_gate_past_its_memory_wait_names_memory` |
| R10 | `test_a_hand_gate_waits_while_memory_is_short` [factory, no-factory], `test_a_hand_gate_past_its_memory_wait_refuses` |
| R11 | `test_the_memory_copies_are_the_factorys` |
| R13 | `test_check_sh_takes_the_share` |
| R14 | Acceptance check in `checks.md`, *The docs name the share and the memory wait* |

I saw each new test fail before writing its code, except R7's, which pins today's behaviour.

### Changes beyond the plan

- **`tests/conftest.py`**: without a stand-in, every in-process test gate would read this machine's real memory, so a suite running under pressure would stall its own gates. An autouse fixture now gives every loaded copy of the scripts a reading of "none". A test marked `real_memory` (registered in `pyproject.toml`) reads the real machine instead. `test_a_test_never_reads_this_machines_memory` pins this.
- **`tests/factory_helpers.py`**: holds R6's sample table, which both the factory's test and the hand gate's pinning test use.
- **`spec.md` and `runs/spec-draft.md`**: the gate's `ruff format --check .` also formats Python blocks inside Markdown, and the spec's one-line `cores = …` example would have failed it. I applied the formatter to both copies, which are still identical byte for byte. No requirement changed.
- **`_short_of_memory()`** in both scripts: the slot helpers read memory through it, so a reading that raises counts as no pressure.

`plan.md` records all of these. `notes.md` has nothing in it.

### Decisions

On my last turn this machine read memory level 2 (warn) seven times while the suite ran. It reads 1 (normal) now with nothing running, and swap is still 4.6 of 6 GB used. So the warn readings came from the suite's own load, not this machine's normal state.

- DECISION: [default] Keep the spec's Design snippet wrapped as `ruff format` wraps it, in `spec.md` and `runs/spec-draft.md` alike? Going ahead with the wrapped form unless told otherwise.
  - OPTION: wrapped — the gate's format check passes; only an example's line breaks changed in the approved spec
  - OPTION: change the fence from `python` to `text` — the snippet stays as written, but the formatter no longer checks it
  - WHY: the gate failed on that line, and wrapping changes no requirement
- DECISION: [default] Keep the macOS pressure threshold at level 2 (warn), as R6 says? This machine reads 1 at rest but read 2 while its own suite ran. Going ahead with 2 unless told otherwise.
  - OPTION: level 2 (warn) — matches the spec, and no gate starts into a machine already under pressure; a gate queued behind a heavy suite waits for it to clear
  - OPTION: level 4 (critical) — gates wait only when the machine is close to failing; two gates would still have started together on 2026-11-22
  - WHY: the spec's *Ask first* leaves the thresholds to you, and the readings show warn is a busy-machine state here, not the resting state

- UNTESTABLE: none

## Evidence

$ uv run --quiet --group dev pytest -q -n 4 tests/test_hand_gate.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_autopilot.py tests/test_windows.py tests/test_modules.py
426 passed in 29.03s
exit: 0

$ uv run --quiet --group dev pytest -q -k "share or memory or pressure or reading or check_sh or take_markers" tests/test_hand_gate.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_autopilot.py
56 passed, 206 deselected in 6.46s
exit: 0

$ uv run --quiet --group dev ruff check .
All checks passed!
exit: 0

$ uv run --quiet --group dev ruff format --check .
354 files already formatted
exit: 0

$ sh -c "$(awk '/^```sh/{f=1;next}/^```/{f=0}f' .sdlc/work/237-share-the-machine/checks.md)"
exit: 0

$ cmp .sdlc/work/237-share-the-machine/spec.md .sdlc/work/237-share-the-machine/runs/spec-draft.md
exit: 0

$ sysctl -n kern.memorystatus_vm_pressure_level
1
exit: 0

$ sysctl vm.swapusage
vm.swapusage: total = 6144.00M  used = 4610.94M  free = 1533.06M  (encrypted)
exit: 0
