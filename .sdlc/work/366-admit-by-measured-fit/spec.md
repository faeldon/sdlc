---
id: 366
slug: admit-by-measured-fit
kind: spec
created: 2026-12-13
updated: 2026-12-13
---

# 366 — Admit heavy factory steps by measured fit instead of fixed weights · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none.

What this design takes as given. I checked each point in the code on the base branch:

- 360 has landed. `_use_end()` in `plugins/factory/scripts/factory.py` writes one row per held block to the change's `runs/machine-use.jsonl`. Each row has `step`, `kind`, `level`, `wall` and `cpu` (the children's CPU seconds from `getrusage(RUSAGE_CHILDREN)`), plus `share`, `weight`, `nested` and `pool`. It writes nothing on Windows or into a change with no `runs/`. `factory_records.machine_use()` parses the rows, and close sums them into `Sdlc-Use`.
- `machine_slots()` is the one place a factory step takes slots. It works in this order:
  1. Weight is `step_weight(kind, …)` less `held`.
  2. It takes a ticket.
  3. `take_plan()` decides the slots in `queue_order()`'s order.
  4. It reads memory through `_read_memory()` once its slots are free, or once it could take some.
  5. It takes a hold (`HOLD_NAME`) while it runs.

  `SDLC_CPUS` is `machine_share(weight, slots)`, set by each caller from the same weight.
- `slot_range()` keeps agents to the top `slots - gate_weight + 1` slots, where `gate_weight` is the *fixed* gate weight. That guarantees a `check` run inside an agent's session always finds room.
- `memory_pressure()` runs a subprocess only on macOS (`sysctl`). Linux reads files, and Windows uses `ctypes`.
- Core reads holds through `factory_records.read_hold()`, which keeps only the fields it names, so a new field doesn't break an older reader. Core reads tickets through `factory_records.read_ticket()`, which turns a `cause` outside `TICKET_CAUSES` into None (`unknown`). `sdlc.py status` shows the gate queue and no holds. The board's strip shows holds by kind (`machine_use()`).
- The hand gate (`sdlc.py`'s `_hand_slot()`) takes the fixed gate weight and writes no hold.

R1. **What a step's kind has measured.** `measured_cores(rows, step, level)` is a pure function in `factory.py`. From history rows of that `step` and `level` whose `wall` is above 0, it takes the last `HISTORY_ROWS` (20). Each row's cores are `cpu / wall`, and the function returns their 90th percentile by nearest rank. It returns None when fewer than `HISTORY_MIN` (5) rows qualify. Rows that won't parse are skipped. Checks: `test_measured_cores_is_the_ninetieth_percentile_of_recent_rows` and `test_too_little_history_measures_nothing` (`tests/test_machine.py`).

R2. **A fit weight never exceeds the fixed weight.** `fit_weight(cores, slots, fixed)` is `ceil(cores * slots / usable_cores())`, clamped between 1 and `fixed` (`step_weight()`'s). Check: `test_a_fit_weight_never_exceeds_the_fixed_weight`, parametrized over cores of 0, one slot's worth, and more than the pool.

R3. **CPU is read live, with no subprocess.** `cpu_reading()` returns `{"load": float, "stalled": bool}`, or None.
   - `load` is `os.getloadavg()[0]`, reached through `getattr`, where the platform has it.
   - `stalled` is True on Linux when `/proc/pressure/cpu` reads and its `some avg10` is `CPU_PSI` (50.0) or more. Otherwise it is False. A pure `cpu_of(text)` parses the PSI text.
   - The reading is None in four cases: on a platform with no `getloadavg` (Windows), on any exception, while `SDLC_NO_CPU_READING` is `1`, or when the load is not a finite number.

   Checks: `test_cpu_of_reads_psi`, `test_cpu_reading_is_none_where_it_fails` (parametrized), and `test_cpu_reading_runs_no_subprocess`, which fails if `subprocess.run` or `Popen` is called.

R4. **Measured blocks feed a shared history.** Each time `_use_end()` reads the accounting at both ends, it appends `{"step", "level", "cores", "at"}` to `MACHINE_HISTORY` (`sdlc-factory-machine-history.jsonl` in the git common dir). It appends with or without a change `record`. When the file passes `HISTORY_BYTES` (256 KiB), the appender rewrites it atomically, keeping the last `HISTORY_ROWS` rows per `(step, level)`. A failed write writes nothing and never raises, and the change's own `runs/machine-use.jsonl` row is written exactly as before. Checks: `test_a_measured_block_adds_to_the_machine_history`, `test_history_trim_keeps_recent_rows_per_step`, `test_a_history_that_cannot_be_written_never_stops_a_step`, and every existing 360 test in `tests/test_machine.py` unchanged.

R5. **Fixed weight is the fallback, exactly as today.** `machine_slots()` decides a step's mode once, as it enters. The mode is `fit` only when `measured_cores()` gives a figure for the step's `(step, level)` *and* `cpu_reading()` is not None. Otherwise the mode is `weight`, and the step behaves exactly as it does today: the same weight, ticket, slots, memory wait and output, with no CPU read. Check: `test_without_a_measure_or_a_reading_a_step_admits_by_fixed_weight`, parametrized over four cases: no history, too little history, a None reading, and a reading that raises.

R6. **Admission by fit.** In `fit` mode:
   - The step's ticket and need are `fit_weight()` less `held`, and it takes that many slots through the unchanged `take_plan()`/`slot_pick()`.
   - Once those slots are free, the step starts only if the reading is not `stalled` and `max(load, Σ live holds' cores) + cores ≤ usable_cores()`.
   - Otherwise it lets the slots go, as a memory wait does. It writes `cause: cpu` into its ticket, prints `NNN-slug: waiting for cores (<in use> of <target> in use, this step needs <cores>)` once, and reads again every `CPU_POLL` (`MEMORY_POLL`, 5 s).

   Memory is read as today, and pressure still waits. Checks: `test_a_step_waits_while_its_cores_dont_fit` and `test_a_step_starts_when_its_cores_fit`, each with a stand-in `cpu_reading()` and history.

R7. **A lone step never waits on CPU.** While no other live hold exists in the pool, a `fit` step whose slots are free starts whatever the reading says. Load from outside the factory can't hold it back, and any CPU wait ends when the holds it waits behind end. Check: `test_a_lone_step_never_waits_on_cpu`, with a stand-in reading of 10× the cores.

R8. **A reading that fails mid-wait falls back.** In `fit` mode, a poll whose `cpu_reading()` is None switches the step to `weight` mode for the rest of its wait: its ticket's `weight` is rewritten to the fixed need, and it never switches back. Check: `test_a_reading_that_fails_mid_wait_falls_back_to_the_fixed_weight`, which asserts the ticket's new weight and that the step takes its fixed weight.

R9. **The queue's order holds.** A CPU wait happens after `take_plan()`, as a memory wait does.
   - A step behind the head that could take free slots of its own reads CPU too.
   - The head's claim is never given to a step behind it.
   - `queue_order()` and `take_plan()` are unchanged, and so are their pinned copies.

   Checks: `test_a_cpu_wait_keeps_the_queue_order`, plus every test in `tests/test_gate_queue.py` and `tests/test_machine.py` unchanged.

R10. **A step is told the same share.** In either mode, `SDLC_CPUS` is `machine_share(step_weight(kind, …), slots)`, the fixed weight's share. Check: `test_a_step_admitted_by_fit_is_told_its_fixed_share`, which asserts the env an agent and a gate get.

R11. **One wait clock.** A CPU wait runs on the same `SLOT_WAIT` clock as the slot and memory waits. Past it, the step raises `SlotWaitExpired`, so a round's gate parks on `gate slot` and a landing stops the train as today. The wait row (`runs/machine-waits.jsonl`) counts the CPU seconds under `pool`. Check: `test_a_cpu_wait_past_its_limit_is_a_slot_wait`.

R12. **Each hold, and each use row, says how it was admitted.**
   - A hold's JSON gains `admitted` (`fit` or `weight`) and `cores`: the measured figure under `fit`, else the step's share.
   - The `runs/machine-use.jsonl` row gains `admitted`.
   - `factory.py` gains `read_hold()` for its own Σ of live holds' cores. A hold an older writer left, with no `cores`, counts as `usable_cores() * weight / slots` and `admitted: weight`.
   - `factory_records.read_hold()` passes both fields through and is pinned to `factory.py`'s copy.

   Checks: `test_a_hold_says_how_it_was_admitted` (`tests/test_machine.py`), and the `read_hold` pin in `tests/test_modules.py`.

R13. **`status` and the board say it.**
   - `sdlc.py`'s `machine_use()` gains `by_admission`: slots held by `fit` and by `weight`.
   - While any hold is live, `status` prints `■ Machine: <used> of <slots> slots in use (<kind> <n>, …); by measured fit <n>, by fixed weight <n>`, and prints nothing otherwise.
   - The board's `machineLine()` adds the same split.
   - `TICKET_CAUSES` gains `cpu` in `factory.py` and in its pinned copy in `factory_records.py`. `CAUSE_WORDS` gains `cpu: "cores busy"` in `sdlc.py` and in `board.html`.

   Checks (`tests/test_gate_queue.py`): `test_status_says_how_each_held_step_was_admitted`, `test_status_prints_no_machine_line_with_nothing_held`, `test_the_board_counts_holds_by_admission`, `test_status_names_a_cpu_wait`, and `test_the_boards_cause_words_are_statuss`, which reads `board.html`'s `CAUSE_WORDS` keys against `sdlc.CAUSE_WORDS`.

R14. **The hand gate is unchanged.** `sdlc.py gate` takes the fixed gate weight and reads neither CPU nor history. Check: `test_the_hand_gate_admits_by_fixed_weight_alone` (`tests/test_hand_gate.py`), plus every existing hand-gate pin.

R15. **The suite never reads this machine's CPU, and the code runs on Windows' terms.**
   - `tests/conftest.py` sets `SDLC_NO_CPU_READING=1` for every test not marked `real_cpu`, as it does for memory.
   - `pyproject.toml` declares the `real_cpu` marker.
   - Nothing new is imported at the top of a script.
   - Every write passes `newline="\n"`.

   Checks: `test_the_suite_reads_no_cpu` (`tests/test_machine.py`) and `tests/test_windows.py` staying green.

R16. **The docs say what the code does.** Each of these names measured-fit admission, its fallback and `sdlc-factory-machine-history.jsonl`:
   - `plugins/factory/README.md`'s *One machine budget* and *The gate queue*
   - `docs/REFERENCE.md`'s *The machine's share: `SDLC_CPUS`*
   - `AGENTS.md`'s factory paragraph, at "holds its plugin-defined weight … (`step_weight()`, `machine_slots()`)"
   - the docstrings of `step_weight()` and `machine_slots()`

   Check: `test_the_docs_name_admission_by_fit` (`tests/test_machine.py`) asserts that the README and REFERENCE.md name the history file and "measured fit".

## Design

**What is measured.** For each `(step, level)`, the figure is the 90th percentile of cores used (`cpu / wall`) over its last 20 runs, counted once 5 runs exist (R1). Step and level are keyed together because a round's gate (`round_check`) and a landing's gate (`check` in full) share `step: gate` but differ several-fold, and `level` (`land` or `normal`) separates them. The percentile is high on purpose: 360's CPU figure is a lower bound (orphans aren't counted), so a median would under-admit cores half the time.

**Where history lives: `MACHINE_HISTORY` in the git common dir** (R4). It sits beside the slot locks and holds, is shared by every worktree, and outlives a change's close, which removes that change's `runs/`. `_use_end()` already has the row's numbers, so it appends a four-field line there before its existing `runs/` write, and does so even with no `record`. That means a `check` on a change built by hand still teaches the history without creating a `runs/`. The file is read once per `machine_slots()` entry, never per poll. It is trimmed by an atomic rewrite when it grows. A race between a trim and a concurrent append can drop one row. That loss is accepted, because history is a measure and never a verdict.

**The live reading** (R3). `cpu_reading()` sits beside `memory_pressure()` and follows its shape, with a pure parser (`cpu_of()`), a switch for the test suite, and None on any failure. The 1-minute load average stands for the cores in use, because that is the one figure every POSIX platform gives without a subprocess. Linux's CPU PSI measures stall time, not cores, so it can't stand alone as "cores in use". Where it reads, it acts as a veto (`stalled`). Because the load average lags by up to a minute, admission adds what the live holds declare (`Σ hold.cores`) and takes the larger of the two figures. A step just admitted counts at once, and a step just ended stops counting at once in the holds' sum. Its lingering load only delays the next admission, and never past the lone-step rule.

**Admission in `machine_slots()`.**
1. **Entering.** It computes `fixed = step_weight(kind, slots, jobs)`, reads history, and takes one CPU reading. That decides `mode` (R5).
2. **In `fit` mode,** `need = max(0, fit_weight(cores, slots, fixed) - held)`, and the ticket carries that need. In `weight` mode, `need` is today's.
3. **The poll loop** is today's, with one more check after the memory check. It applies when the mode is `fit` and `taken is not None or mine`:
   - It reads CPU. A None reading switches the mode to `weight`: the ticket's weight is rewritten, as `_note_cause()` rewrites `cause`, and the loop goes round again (R8).
   - If other live holds exist and the step doesn't fit, it lets the slots go and charges the time to `cpu` (counted under `pool` in the wait row, R11). It prints its line once and sleeps `CPU_POLL`.
4. **The hold** written on admission carries `admitted` and `cores` (R12).
5. **`SDLC_CPUS`** stays computed from `fixed` by every caller (R10).

**Why the fit weight is capped at the fixed weight** (R2). `slot_range()` reserves room for a check run inside an agent's session by the *fixed* gate weight. A heavier fit weight would break that, and the cap keeps the pool no tighter than today. So `[machine] slots` remains the upper bound: a step under fit can only take fewer slots than today, never more. The cores test is the new limit.

**Why the share isn't lowered with the weight** (R10). A check given fewer cores uses fewer cores. The next measurement would then come out lower, the weight after it lower again, and the share would spiral down to 1. So the share stays the fixed weight's, and the cores test stops the steps admitted alongside it from oversubscribing.

**Core.** `machine_use()` sums slots by `admitted` from each live hold. A hold with no field counts as `weight`. `status` calls it only to print the `■ Machine:` line. It already has the config, and the call opens hold locks read-only, as the board's does. The board's strip and `CAUSE_WORDS` take the `cpu` cause. Core never reads `MACHINE_HISTORY`.

**Edge cases.**
- **No git repo:** no pool, unlimited, as today.
- **A need of 0** (a check inside an agent whose fit weight is 1): no wait, no CPU read, as today.
- **Windows:** no `getloadavg`, so no reading and `weight` mode always. No accounting, so no history either.
- **An older `factory.py` in the same pool** writes holds and tickets without the new fields. The new code estimates its cores from its weight (R12), and an older core shows a `cpu` cause as `unknown`.
- **363 (agent-command-slots)** gives per-command holds `step: command`, `kind: agent`. They get a history key of their own and need nothing else from this change. Whichever change lands second runs the other's tests.

## Contracts touched

- **Core reads the factory's machine files through pinned copies** (`tests/test_modules.py`). The design adds `factory.py`'s `read_hold()` with `factory_records.read_hold()` as its pinned copy, and adds `cpu` to both `TICKET_CAUSES`. No core file names `MACHINE_HISTORY`.
- **The gate queue's order.** `queue_order()`, `take_plan()`, `slot_pick()`, `slot_range()` and their copies are untouched (R9). The CPU wait sits where the memory wait sits.
- **`[machine]` is read from the base branch only, and the weights are the plugin's.** No key is added. The target is `usable_cores()`, and every constant is the plugin's. `slots` keeps its meaning as the pool and the upper bound.
- **Measuring never stops a step, and no wait comes from a missing record** (360 R6). A missing history or a failed reading means `weight` mode, never "no room" (R5, R8). A write to the history is dropped on failure (R4). The one new way a step waits is behind other live holds, which always end (R7).
- **The scripts run on Windows.** No top-level platform import. `/proc` is read only on Linux, and `getloadavg` is reached through `getattr` (R15).
- **No subprocess per admission check beyond `memory_pressure()`'s.** The CPU reading is a file read and a syscall, the history is one file read per entry, and the holds are file reads (R3).
- **Metrics' trailer contract.** `Sdlc-Use`'s `slots=` stays "slot-seconds held", which under fit is the fit weight actually held. No trailer key is added or redefined. The use row gains a field (`admitted`) that no trailer reads.
- **A run's verdicts are vouched; measures are not.** `MACHINE_HISTORY` is a measure, like `runs/machine-use.jsonl`. An agent with a shell could forge it to make its kind look light. The cap at the fixed weight (R2) bounds what that buys: it can't take more slots than today, only start alongside more.
- **Policy text that changes:** AGENTS.md's factory paragraph says every heavy step "holds its plugin-defined weight" of `[machine] slots`. It changes to say a step holds its measured fit weight, capped by the plugin's weight, and falls back to that weight. This describes the new mechanism and relaxes no invariant (R16).

## Alternatives rejected

- **History from `Sdlc-Use` trailers on the base branch.** Reading them is a `git log` subprocess per admission, which the intent's constraint refuses. They hold per-change sums, so no percentile can be taken, and only landed changes count.
- **History from each open change's `runs/machine-use.jsonl`.** Finding them needs the worktree list (a git subprocess), and a change's history disappears at its close, just when it has the most runs.
- **A median.** 360's CPU is a lower bound, so a median would admit too much about half the time.
- **The peak.** One outlier (a cold cache, a stuck orphan) would pin a kind heavy for 20 runs.
- **Dropping `[machine] slots` and admitting on cores alone.** That removes the bound that holds when a reading or the history is missing, and the agents' room that guarantees a nested check room.
- **Letting a fit weight exceed the fixed weight.** It would break `slot_range()`'s guarantee for a check inside an agent.
- **Lowering `SDLC_CPUS` with the fit weight.** It feeds back into the measurement and spirals down (see Design).
- **PSI as the cores figure.** It measures stall time, not cores in use. It serves as a veto only.
- **A `[machine]` target or weights key.** Weights are the plugin's by policy. A target key is left as an open question for the person.
- **Fit for the hand gate.** It would need core copies of the CPU reading and the history reader, pinned. A hand gate is rare, takes the fixed gate weight from the same pool, and its load is seen by the load average.
- **A `cpu` wait cause in `Sdlc-Lead`** (`wait_cpu`). That redefines what `wait_pool` sums and reaches into close and the retrospective. The ticket says `cpu` live, and the wait row counts it under `pool`. A split can follow once its effect is measured.

## Verification

Run unattended, by the gate:

- `./check.sh`: ruff, the format check, the whole suite and `claude plugin validate --strict` all pass.
- `uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_modules.py tests/test_windows.py tests/test_metrics.py`: every test R1–R16 names passes, and every test already in these files passes unchanged.

The person's (a real factory run on a real machine, which is paid and reads live load):

1. **Seed the history.** On a machine with `[machine] slots` unset, run at least five builds through the factory. Healthy: `sdlc-factory-machine-history.jsonl` exists in the git common dir, with rows by `gate`/`normal`, `gate`/`land` and `agent`.
2. **Then run a batch of several builds and a landing.** Watch `sdlc.py status` and the board. Healthy:
   - The `■ Machine:` line shows steps `by measured fit`.
   - Gates sometimes run two at once where they used to queue.
   - A step waiting with `cores busy` does so only while another step runs.
   - `uptime`'s 1-minute load stays near the core count, nowhere near the intent's 82 on 10.
3. **Compare the waits.** Healthy: in the run's `runs/machine-waits.jsonl`, the `gate` rows' `pool` seconds are lower than in an equal run before the change, and the round gates' wall time hasn't grown by more than that.
4. **Check the fallback.** Delete `sdlc-factory-machine-history.jsonl` and run one build. Healthy: every hold says `by fixed weight`, and the build runs as it did before this change.

