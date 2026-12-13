---
id: 360
slug: measure-step-cores
kind: spec
created: 2026-12-13
updated: 2026-12-13
---

# 360 — Measure the cores and memory each heavy factory step uses · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none.

Assumptions checked in the code, each stated in Design: every heavy step that has a change folder goes through `machine_slots()` in `plugins/factory/scripts/factory.py`. That covers `cmd_check()` (`step="check"`), `_gate_step()` (`step="gate"`, both a round's gate and a landing's gate and build), `cmd_accept()` (`step="accept"`), `landing.cmd_precheck()` (`step="precheck"`) and `agent_hold()` (`step="agent"`, `agent` or `ui-agent`). Each of them runs its work as child processes of the factory's own process while it holds the block. Core reads a run's files only through `scripts/factory_records.py`. `parse_trailers()` reads only whole numbers back as numbers.

1. **R1. Each step that has a change folder writes one use row.** This covers a gate, a build, a `check`, a `precheck`, an `accept` and an agent session. While the step holds its block, `machine_slots()` adds one row to the change's `runs/machine-use.jsonl` (`MACHINE_USE`), and only when it is given a `record`. The row holds:
   - `step` and `kind`;
   - `level` (`land` or `normal`);
   - `since` and `until` (UTC stamps);
   - `wall`, the seconds the block ran;
   - `cpu`, the user plus system seconds of the children that ended during the block;
   - `peak_kb`;
   - `share`, the step's `SDLC_CPUS` from `machine_share()`;
   - `weight`, the slots this step took;
   - `nested`, the weight its caller already held;
   - `pool`, the pool's `slots`.

   `tests/test_machine.py::test_each_step_kind_writes_one_use_row` runs `check`, `gate`, `gate --land`, `gate --land --build`, `accept`, `precheck` and an `agent` session on fake commands that burn CPU. It fails if any of them writes no row, writes two, or writes a row with `cpu` of 0 or `wall` of 0.
2. **R2. `cpu` and `peak_kb` come from the operating system's accounting of the step's children.** The source is `resource.getrusage(RUSAGE_CHILDREN)`: `cpu` is the difference in `ru_utime + ru_stime` across the block. `peak_kb` is `ru_maxrss` in KiB: on macOS the value is in bytes and is divided by 1024, while Linux already gives kilobytes. `peak_kb` is null when `ru_maxrss` didn't rise during the block, because then the peak belongs to an earlier step in the same process, never this one. `test_use_row_reads_rusage_across_the_block` uses a stand-in for `getrusage` and checks the difference, the unit on each platform and the null case.
3. **R3. A step that fails, times out or returns early inside its block is still measured.** The row is written on every way out of the `with` block that entered it. `test_a_failed_or_timed_out_step_is_measured` uses a check that exits 1, one that runs past a patched `GATE_TIMEOUT`, and `cmd_check()`'s early `return 1`. It fails if any of them leaves no row.
4. **R4. A step that never held its block writes no use row.** This is a step that took `SlotWaitExpired` or `MemoryWaitExpired`; it keeps only its wait row. `test_a_wait_that_runs_out_writes_no_use_row` checks this.
5. **R5. Where the platform has no accounting, nothing is recorded and nothing fails.** `resource` is imported only inside the measuring function, never at the top of a script. When that import or `getrusage` fails, measuring returns None: no row is written and the step's exit and output are unchanged. `test_no_accounting_writes_no_row_and_the_step_runs` is marked `portable`. Its stand-in makes the import raise `ImportError`, so the test passes the same way on CI's Windows job. The existing `tests/test_windows.py` import check fails on a top-level `import resource`.
6. **R6. Measuring never stops a step, never makes it wait and never changes what it decides.**
   - An `OSError` from writing the row is dropped, as `_append_wait()` drops one.
   - Any exception from reading the accounting is dropped.
   - No lock, ticket or wait is added.
   - `step_weight()`, `take_plan()` and the share a step is given are unchanged.

   `test_measuring_never_changes_a_step` makes `runs/` unwritable and makes the reader raise. It fails if the step's exit code, its gate record or its slots change. The existing `step_weight()` tests in `tests/test_machine.py` still pass unchanged.
7. **R7. A landing's build is named `build`, not `gate`.** `_gate_step()` passes `step="build"` for `--build`, so its use row and its wait row both say `build`. `retro.WAIT_STEPS` lists `build` after `gate`. `test_a_landing_build_is_its_own_step` checks this.
8. **R8. `MACHINE_USE` is in `RESOLVE_RECORDS`.** A resolver's session during a rebase writes a use row, and the `resolve --continue` step stages it, as it already stages `MACHINE_WAITS`. `test_resolve_records_hold_machine_use` checks this.
9. **R9. `scripts/factory_records.py` keeps a copy of `MACHINE_USE` and reads the rows itself.** The reader is `machine_use(text) -> list[dict]`:
   - It keeps rows in order and never raises.
   - It drops a row that lacks both times, has its times out of order, or has a negative or non-number `wall` or `cpu`.
   - It reads `peak_kb`, `share`, `weight` and `nested` as None when missing.

   `MACHINE_USE` joins the `machine` set pinned in `tests/test_modules.py`. `tests/test_metrics.py::test_machine_use_reads_every_row_shape` covers good rows, malformed rows and rows from an older shape.
10. **R10. One sum by step, `factory_records.use_by_step(rows) -> dict`, is the only sum close and the retrospective build on.** For each step it gives:
    - `runs`;
    - `wall` and `cpu`, summed;
    - `share_s`, the sum of `share × wall`, which is core-seconds given;
    - `slots_s`, the sum of `weight × wall`, which is slot-seconds held;
    - `peak_kb`, the largest known value, or None.

    `test_use_by_step_sums_each_step_apart` checks that no step is added into another, including a nested `check` (`nested > 0`) and the agent session around it.
11. **R11. `metrics.use_trailers(by_step) -> [line]` writes one line per step, in `WAIT_STEPS` order.** The line is `Sdlc-Use: <step> runs=<n> wall=<s> cpu=<s> share=<core-s> slots=<slot-s> peak_mb=<n>`, in whole numbers only. `peak_mb` is left out when it is unknown, never written as 0. `parse_trailers()` reads the lines back as `use: {step: {field: int}}`. The module docstring's contract gains both functions; nothing in it is redefined. `test_use_trailers_round_trip` and `test_use_trailer_leaves_unknown_peak_out` check this.
12. **R12. Close writes the `Sdlc-Use` lines on a factory change's `Close` commit.** They are read from `runs/machine-use.jsonl` on the branch in `measure_change()`'s `finish()`. A change with no rows, a change built by hand and a dropped change get none. A failure drops only these lines and adds ` use=failed` to `Sdlc-Coverage`. `tests/test_metrics.py::test_close_writes_use_lines_or_says_it_failed` checks this, including that a reader that raises still leaves every other trailer as it was.
13. **R13. The retrospective's `pipeline` gains `use`, built from the records each factory change committed.** The source is `pipeline_counts()`' new `machine_use` field, summed by `use_by_step()`. For each step it reports:
    - `runs`;
    - `cores` (cpu over wall);
    - `share` (`share_s` over wall);
    - `slots` (`slots_s` over wall);
    - `ratio` (cores over share);
    - `peak_mb`, the largest;
    - `changes`;
    - `n`, the factory changes in the window.

    Every quotient is null when there is nothing to divide by. A change with no rows is unmeasured, never a use of 0. Per change, the figures are printed only with `--metrics`. `tests/test_retro.py::test_pipeline_use_per_step` checks this.
14. **R14. The docs say what is recorded and where.**
    - `docs/REFERENCE.md` describes `runs/machine-use.jsonl` (in the `pipeline` record list and *Metrics*) and `Sdlc-Use`.
    - `plugins/factory/README.md` describes the row beside `runs/machine-waits.jsonl`'s paragraph.

    `tests/test_metrics.py::test_docs_name_the_use_record` fails if either doc doesn't name `runs/machine-use.jsonl`, or if REFERENCE.md doesn't name `Sdlc-Use`.

## Design

**Where it measures.** The measuring goes inside `machine_slots()`, so every caller gets it with no change of its own (R7's `step="build"` aside). A small pure helper reads the accounting:

```
_children_usage() -> tuple[float, int] | None
```

- It returns cpu seconds and `ru_maxrss` in KiB.
- It does `import resource` inside a `try`, so Windows gets None (R5).
- It catches every exception and returns None.
- It normalises macOS's bytes by `sys.platform == "darwin"`.

**How the row is written.** In both of `machine_slots()`'s `yield` paths that hold a block (the pooled one, and the need-of-0 one inside a git repo), the code wraps the `yield` in a `try/finally`:

1. Before the yield it takes `before = _children_usage()`, `t0 = time.monotonic()` and `since = _utc_now()`.
2. In the `finally` it takes `after`.
3. When `record` is given and both readings exist, `_append_use(record, row)` writes one JSON line to `record / MACHINE_USE` through `_record_write(..., append=True)` under `suppress(OSError)`. This is the shape `_append_wait()` already uses (R6).

**What the row holds.**

| Field | Where it comes from |
| --- | --- |
| `step` | `step or kind` |
| `kind` | the kind after `ui-agent` becomes `agent`. The pool's weight tells the two apart: `ui-agent` holds 2. |
| `level` | the `level` passed in |
| `weight` | the `need` it took |
| `nested` | `held` |
| `pool` | `slots` |
| `share` | `machine_share(step_weight(original_kind, slots, jobs), slots)`, the same share each caller passes to its child (`cmd_check()`, `_gate_step()`, `accept_share()`, `_claude()`'s `AGENT_HOLD` weight) |

Because the yield happens after the slots are taken and the `finally` runs before they are let go, R3's early returns, timeouts and `return 1` paths all pass through the `finally`. A `SlotWaitExpired` is raised before the yield, so it writes no row (R4). Outside a git repo `machine_slots()` yields with no pool. There `record` is still honoured, and the row's `weight` is 0, but no factory step runs there with a change folder.

**What `RUSAGE_CHILDREN` counts.** It counts every descendant that ended and was waited for during the block. For a gate that means the shell, the host's check and its pytest workers. For an agent session it means `claude` and every command it ran and waited for, which is the intent's "the session and the commands it ran". It also counts the few git calls the block makes (`_tree_hashes()`), which are noise next to a check.

Its limits are stated in the README, not hidden:
- A process that was orphaned (a timeout kills the shell and not its workers) or left in the background is not counted, so `cpu` is a lower bound.
- `ru_maxrss` is the largest single process's peak, never the sum across workers.

`ru_maxrss` is a high-water mark for the factory process's whole life. That is why `peak_kb` is null unless this block raised it (R2). Most factory steps are one per process (`train --run` and autopilot run each as a subprocess), so in practice it is usually known.

**Nested steps.** A builder's `factory.py check` is a separate process, a grandchild of the agent's `factory.py agent`. Its use is recorded once as `check` (`nested` = the agent's weight) and is also inside the agent session's own row. The rows are kept per step and are never added across steps (R10, R13). That is why the retrospective reports each kind apart and never gives a total.

**Records that are never written.** Autopilot's and a seed's agent sessions are held with no `record` (`agent_hold(main, ..., f"autopilot-{task}")`, `f"seed-{seed}"`), so they write no row. There is no change folder to hold one.

**Resolve (R8).** A resolver session runs mid-rebase and writes its row into the change's folder. `RESOLVE_RECORDS` gains `MACHINE_USE`, so `--continue` stages it, as it already stages `MACHINE_WAITS`.

**Core's side.** `scripts/factory_records.py` gains:
- `MACHINE_USE`, beside `MACHINE_WAITS`;
- `machine_use(text)`, built on the existing `_json_rows()`, `_run_time()` and `_seconds_of()`;
- `use_by_step(rows)`;
- `pipeline_counts()`' `machine_use` field.

`metrics.py` (pure) gains `use_trailers(by_step)`, using the existing `_pairs()` and `_word()`, and a `use` branch in `parse_trailers()`. Seconds are rounded to whole numbers for the trailer, and `peak_mb` is `peak_kb // 1024`.

`closing.measure_change()`'s `finish()` does the following when `way == "factory"` and the change isn't dropped:
1. Reads `runs/machine-use.jsonl` from the branch, as `_ready_split()` reads `MACHINE_WAITS`.
2. Calls `use_by_step()` and `use_trailers()`.
3. Appends the lines to `tail`, inside its own `try` that adds ` use=failed`.

`retro._pipeline()` gains `use` from `use_by_step()` over every change's `machine_use`, through a `_machine_use(found)` beside `_machine_waits()`. Its report gains a short table by step.

**Answers to the intent's open questions.**
- **A new file.** A field on the wait rows would mean every step writes a row. Worse, `factory_records.machine_waits()` reads any row that has `since` and `until` but no `pool` or `memory` as a wait whose whole span is `unknown`. A use row in that file would then show up as a wait, in close's `wait_*` and `idle_*` splits and in the retrospective's `machine.seconds`.
- **Peak memory.** It is recorded, but only as the largest single process's peak, and CPU is the main measure.
- **Agent sessions.** They are left unsplit. `RUSAGE_CHILDREN` can't separate `claude`'s own time from its commands' time.

## Contracts touched

- **The metrics trailer format, which is extended and never redefined.** `Sdlc-Use` is a new name-led line, read back under a new `use` key. No existing line or field changes, and the module docstring states the new functions and the line. A `Close` commit without the line was closed before use was recorded, or has no rows: unmeasured, never a use of 0.
- **Core reads a run's files only through `factory_records.py`, with its copies pinned by `tests/test_modules.py`.** `MACHINE_USE` is copied there and added to the pinned `machine` set. `closing.py` and `retro.py` reach it as `sdlc.factory_records`, and no other core file names the path.
- **`metrics.py` and `factory_records.py` are pure.** Neither module runs a subprocess or imports `sdlc.py`. The new functions parse text and do sums.
- **Scripts run on Windows.** `resource` is imported only inside `_children_usage()`, and its absence is no row (R5, a `portable` test). The rows are written with `newline="\n"` through `_record_write()`.
- **Measuring never refuses.** Every failure drops only the row or the lines, and close says ` use=failed` (R6, R12), as `Sdlc-Coverage: none: <reason>` already does.
- **A record is read as a verdict only while the ledger vouches for it.** A use row is a measure: it isn't vouched, and nothing reads it as a verdict. `verdicts`, `needs_of()`, `column()`, the hold and every landing step never read it, so it decides nothing. This is the same standing as `runs/machine-waits.jsonl`.
- **The board, `status` and the retrospective stay read-only.** The board and `status` are untouched. The retrospective only reads history.
- **The factory's host-command boundary is unchanged.** `_run_check()` and `_claude()` are not changed, `child_env()` is the same, and nothing new runs.
- **The plugin owns the step weights, and admission is unchanged.** No weight, share, queue order or wait changes. Using these measures for admission is 2026-12-13-21's job.

## Alternatives rejected

- **Putting use fields on `runs/machine-waits.jsonl` rows.** Today's `machine_waits()` would read a use row as an `unknown` wait (see Design), which skews close's splits and the retrospective's figures. Every step would also have to write a row only to carry its use.
- **Sampling with `psutil`, `ps` or `/proc`.** Sampling needs a new dependency in both the PEP 723 block and `pyproject.toml`, and a poller thread beside every step. That is more work and more failure while the step runs, which the constraint "measuring adds no wait" rules out. Sampling also misses short-lived workers between samples. `getrusage` is free, exact for what it counts and already in the standard library.
- **Measuring only inside `_run_check()` and `_claude()`.** `accept` and `precheck` run through `sdlc.py accept` (`_sdlc()`), and a UI reviewer's screenshots run beside its session. Measuring at the `machine_slots()` block covers every holder in one place, and matches what the step actually held its slots for.
- **Splitting an agent session into `claude`'s own time and its commands' time.** `RUSAGE_CHILDREN` sums them, and splitting them needs per-command accounting. That is the idea to charge slots per command (2026-12-13-20), not this change.
- **Having the retrospective read the `Sdlc-Use` trailers instead of the records.** It already reads the machine's waits from each change's committed records (`pipeline_counts()`). Reading use the same way, through the same `use_by_step()` that builds the trailer, keeps one sum and the per-row detail. The trailer stays as the change's own count on its `Close` commit.
- **Summing `ru_maxrss` across workers, or presenting it as the step's memory.** The kernel keeps only a maximum, so a sum is not knowable this way. The figure is named `peak` and described as the largest single process's peak.
- **Measuring the hand gate (`sdlc.py gate`).** It is not one of the factory's heavy steps, and the intent doesn't name it. Core's hand gate keeps its own records.
- **Vouching the rows.** They are measures that decide nothing. Vouching would add ledger writes to every step for a record no verdict reads.

## Verification

Commands the gate runs, unattended:

```bash
./check.sh
uv run --group dev pytest -q tests/test_machine.py tests/test_metrics.py tests/test_retro.py tests/test_modules.py
uv run --group dev pytest -q -m portable
```

What a healthy result looks like:
- `./check.sh` is green: ruff clean, formatting clean, every test passing, and `claude plugin validate --strict` OK.
- The named suites pass, including each requirement's test listed above.
- The `portable` run passes R5's test.

The person's check, after landing: run a real factory build and landing on a machine that has the accounting (macOS or Linux). Then confirm:
1. The change's `runs/machine-use.jsonl` holds one row for each gate, each `check` and each agent session, with plausible `cpu`/`wall` (for example, a gate using several cores and an agent session under one).
2. Its `Close` commit carries `Sdlc-Use` lines.
3. `/sdlc:retro` shows `pipeline.use` by step.

This check is a paid run, so it is the person's and not a requirement's.

## Boundaries

- **Always:** record a use row for every heavy step that has a change folder and ran on a platform with the accounting. Keep the kinds apart. State that `cpu` is a lower bound and `peak` is the largest single process's.
- **Ask first:** any change to a weight, the share, the queue's order or admission, which is 2026-12-13-21's. Any per-command split of an agent session, which is 2026-12-13-20's. Measuring the hand gate.
- **Never:** add a wait, a lock or a dependency to a step. Refuse or fail a step because measuring failed. Read a use row as a verdict. Write from the board, `status` or the retrospective. Change an existing `Sdlc-*` line.

