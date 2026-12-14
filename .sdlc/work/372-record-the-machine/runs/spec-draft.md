---
id: 372
slug: record-the-machine
kind: spec
created: 2026-12-14
updated: 2026-12-14
---

# 372 — Record the machine each change ran on, so the retrospective compares durations like with like · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions checked in the code, each a stated fact here:

- Each `Close` commit's trailers are read back through `metrics.parse_trailers()`, into each record's `rec["metrics"]` (`retro.py`, line 3820, and `sdlc.py`, lines 7645 and 7679). The retrospective's pipeline figures get their change through `c["rec"]` (`retro._pipeline()`). So a class on the `Close` commit reaches every figure that needs one without any new reader of history.
- The pipeline durations that depend on the machine are the round, landing and round-check gates' seconds (`_gate_spreads()`, compared with the last window), the waits for the machine (`_machine_waits()`), and each step's use (`_machine_use()`). The first two come from the change's committed factory records. Use comes from `runs/machine-use.jsonl`.
- A factory gate, build or accept record counts only while the records ledger in the git common dir vouches for it (`vouched()`, `RECORDS_LEDGER`). So the steps whose times the retrospective reads ran in the same clone that closes the change. This is why close's own machine stands for the change (see Design, D1).
- `metrics.py` is pure: no subprocess and no import of `sdlc.py`. Reading the machine goes in `sdlc.py`, beside `usable_cores()`. Only the formatting and the hash go in `metrics.py`.

R1. `metrics.machine_trailer(facts)` turns `{"cores", "mem_gb", "arch"}` into `Sdlc-Machine: cores=<n> mem_gb=<n> arch=<word> class=<8 hex>`, in that order. A fact that is None is left out, never written as 0. `class` is written only when all three facts are known. With none known it returns None. `tests/test_metrics.py::test_the_machine_line_names_only_what_was_read` checks each case. It fails if a missing fact is written as 0, or if a class is written over a missing fact.

R2. `metrics.machine_class(cores, mem_gb, arch)` returns the first 8 hex digits of the SHA-256 of `cores=<n> mem=<bucket> arch=<word>`. `<bucket>` is `mem_gb` rounded to the nearest power of two. So two readings of one machine that differ by a few hundred MB, such as Linux's `MemTotal` and the installed size, get one class. `tests/test_metrics.py::test_a_machine_class_is_stable_and_ignores_small_memory_differences` checks that 15 and 16 GB give one class, 16 and 32 give two, and the same facts always give the same class.

R3. The line holds numbers, one arch word and a hex hash: never a host name, user name, path, CPU model or serial. `arch` is `platform.machine()` lowercased, with `amd64` normalised to `x86_64` and `aarch64` to `arm64`. It is passed through `_word()` and cut at 16 characters. `tests/test_metrics.py::test_the_machine_line_matches_its_fixed_shape` checks the full shape regex. It feeds the function an arch holding a path and a space, and asserts that neither survives.

R4. `parse_trailers()` reads `Sdlc-Machine` back as `machine: {cores: int, mem_gb: int, arch: str, class: str}`, and keeps `class` as the text it was written as. Without this, an all-digit class such as `01234567` would become the int `1234567` and change class. `tests/test_metrics.py::test_a_machine_class_reads_back_as_written` checks this with a class of `01234567`.

R5. `sdlc.machine_facts()` returns this machine's `{"cores", "mem_gb", "arch"}`:
- `cores` is `os.cpu_count()`, the machine's logical cores. It is not `usable_cores()`, which changes with a process's affinity.
- `mem_gb` is the whole GiB of physical memory. On POSIX it comes from `os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES")`. On Windows it is `GlobalMemoryStatusEx`'s `ullTotalPhys`, with `ctypes` imported inside the function.
- `arch` is as in R3.

Each fact that can't be read is None. The function never raises and starts no subprocess. `tests/test_sdlc.py::test_machine_facts_never_raises` checks this with `sysconf`, `cpu_count` and `platform.machine` each raising or returning None in turn. It is marked `portable`, and `tests/test_windows.py`'s import rule still passes.

R6. Close writes the `Sdlc-Machine` line on every `Close` commit of a change that isn't dropped, built by the factory or by hand. It is the last trailer line, after any `Sdlc-Use` lines. It never goes on a `Drop` commit. `tests/test_archive.py::test_close_records_the_machine_on_every_landed_change` checks a hand-built change and a factory change, each landing with the line, and a dropped change's `Drop` commit landing without it.

R7. Reading the machine never fails close or changes another line:
- A partial reading writes the facts it has, and `Sdlc-Coverage` gains ` machine=partial`.
- No fact read means no line, and ` machine=none`.
- An exception means no line, and ` machine=failed`.

In every case each other trailer line is exactly as it would have been. `tests/test_archive.py::test_a_machine_reading_that_fails_leaves_every_other_line` checks this, with `sdlc.machine_facts` stubbed to return partial, empty and raising results in turn.

R8. The existing tests that pin trailer order or exact output still pass, unchanged except for the new line's place:
- `test_close_times_a_factory_change_from_its_run_files` finds `Sdlc-Runtime` and `Sdlc-Lead` by prefix, where it used to find them by index from the end.
- `close-output.json`'s `_normal()` replaces the `Sdlc-Machine` values with `<machine>`, as it does the plugin's version. So the golden copy doesn't depend on the machine running the suite.

`./check.sh` is green.

R9. The retrospective's pipeline lists the machine classes in its window as `pipeline.classes`: `{class: {cores, mem_gb, arch, changes}}`, plus `unknown`, the count of changes whose `Close` commit has no `class`. A `Close` commit from before the trailer, or one with a partial reading, is counted only in `unknown`. It is never guessed and never folded into a class. `tests/test_retro.py::test_a_change_without_a_machine_class_is_unknown_never_guessed` checks this with a window of three changes: two with classes and one from before the trailer.

R10. Each of the three duration figures gains `by_class`, which maps each class, and `unknown`, to the same figure computed over that group's changes alone:
- each gate kind's `seconds` and `wait` spreads (`_gate_spreads()`)
- each step's waits (`_machine_waits()`)
- each step's use (`_machine_use()`)

`by_class` appears only when the figure's rows span two or more groups, with `unknown` counting as a group. The pooled figure stays exactly as today. `tests/test_retro.py::test_durations_split_by_machine_class_only_when_mixed` checks a one-class window (no `by_class`, pooled figure unchanged) and a two-class window (a `by_class` whose groups' `n` add up to the pooled `n`).

R11. Each gate kind gains `core_seconds`, the spread of each attempt's seconds times its change's `cores`, over attempts whose change has known cores only. Each use step's figures gain `cpu_per_run`, its CPU seconds over its runs. So a per-core figure sits beside wall time: CPU seconds where they were recorded, wall times cores for the gates, which record no CPU (D3). `tests/test_retro.py::test_per_core_figures_leave_out_unknown_machines` checks that a gate of 100 s on 8 cores and one of 50 s on 16 cores both give 800. An attempt on an unknown machine adds to `seconds` but not to `core_seconds`.

R12. When a gate kind's pooled median seconds moved by at least `MIX_MOVE` (20%) between this window and the last, and either window spans two or more groups, `pipeline.gates.mix` gains one note for that kind:
- Each class present in both windows, with its own median's move.
- If no such class moved by `MIX_MOVE` in the pooled direction, the note says the move comes from the machine mix, and gives each class's share of attempts in each window.

There is no note when there is no last window, the move is under `MIX_MOVE`, or both windows hold one group. `tests/test_retro.py::test_a_trend_from_the_machine_mix_is_named` covers four cases:
- (a) pooled 40% slower, both classes flat, shares shifted toward the slower class: a "machine mix" note.
- (b) pooled slower, one class 60% slower and the other flat: a note naming the slower class.
- (c) a 10% move: no note.
- (d) no last window: no note.

R13. The report's Speed pipeline part says all of this in text:
- a `Machines:` line listing each class as `class <hash> (<cores> cores, <mem_gb> GB, <arch>)` with its changes, and the unknown count
- under each gate, wait and use line, a sub-line per group when `by_class` is present
- the core-seconds spread beside each gate's seconds
- each mix note as its own line

`tests/test_retro.py::test_the_speed_text_names_classes_and_the_mix` checks this against a two-class window with a mix note.

R14. `docs/FEATURES.md` has an `Sdlc-Machine` bullet. `tests/test_feature_map.py` fails without one, because the trailer key appears in the code it scans.

R15. The new line's contract is documented:
- `scripts/metrics.py`'s docstring gains a paragraph on `Sdlc-Machine`: its fields, its class rule, `machine=partial|none|failed`, close's machine standing for the change, and "a `Close` commit without it is machine unknown, never a class".
- `docs/REFERENCE.md`'s *Metrics* says the same.
- `docs/REFERENCE.md`'s *Retrospectives* names `by_class`, `core_seconds`, `cpu_per_run`, `classes` and the mix note.

This is checked by the `checks.md` section `## The machine line is documented`, which greps each of the three places for `Sdlc-Machine` (and for `by_class` and `mix` in *Retrospectives*).

## Design

**Reading the machine (`sdlc.py`).** `machine_facts()` sits beside `usable_cores()` and the memory-pressure readers, and follows their pattern: each platform's means is imported or opened inside the function, each fact is in its own `try`, and any failure gives None for that fact. It runs no subprocess, unlike `memory_pressure()` on macOS: `sysconf`'s physical pages give total memory on both macOS and Linux. `closing.py` calls it as `sdlc.machine_facts()`, so a test's stand-in reaches it through the live binding (AGENTS.md, *Modules loaded by path*).

**Formatting (`metrics.py`, pure).** `machine_class()` hashes with `hashlib`, which is not a subprocess and not `sdlc.py`, so the module stays pure. `machine_trailer()` builds the line with `_pairs()` and `_word()`, as `use_trailers()` and `runtime_trailer()` do. `parse_trailers()` gains one branch, `key == "machine"`, that builds the fields as today and then puts the raw `class=` word back as text.

**Writing it (`closing.py`).** A new `_machine_line(main, branch, folder, summary)` sits beside `_use_lines()`. It returns `[]` for a dropped change (read from the branch's intent, as `_use_lines()` does). Otherwise it calls `sdlc.machine_facts()` and `sdlc.metrics.machine_trailer()`, and adds the coverage word for R7. `finish()` appends its result after `_use_lines()`. The line comes from close's run, so a change measured from history (`from_history()`) gets it too.

**D1: which machine.** The intent's first open question, answered from the code: close's own machine. Every factory duration the retrospective reads comes from a gate, build or accept record that counts only while this clone's records ledger, in its git common dir, vouches for it. So those steps ran in the clone that closes. One clone is one machine, except for a clone moved between machines mid-change, or one on a disk two machines share. Those are accepted limitations, and R15's docs say so. Recording the machine on each `runs/machine-use.jsonl` row instead is rejected below.

**D2: what goes into the class.** Cores, memory rounded to a power of two, and architecture. Architecture is one coarse word (`arm64` or `x86_64`) that tells apart two 8-core machines of very different speed, and it identifies nothing. The CPU model is left out: it is closer to identifying a machine, and its text varies by OS. This is the person's call (see the questions below). If the answer is to add or drop a fact, change `machine_class()`'s input and R2/R3's tests. Decide before landing: changing the facts later splits every class into an old and a new one.

**D3: the per-core figure.** Both, each where the data exists. Gate records hold wall seconds alone, so gates get wall × cores (`core_seconds`). Equal core-seconds on two machines means the gate scaled with the cores. The factory's use rows already carry CPU seconds, and `_use_figures()` already shows `cores` (CPU over wall). R11 adds `cpu_per_run`, which doesn't depend on machine size.

**The retrospective (`retro.py`).**
- `_pipeline()` reads each change's class from `c["rec"]["metrics"]["machine"]` through one helper, `_class_of(rec)`. It returns the class text, or `"unknown"` when the line is missing or has no `class=`.
- `pipeline.classes` (R9) counts changes per class, and takes `cores`, `mem_gb` and `arch` from the first change of the class.
- `_gate_spreads()`, `_machine_waits()` and `_machine_use()` each take the class per change. They compute their figure pooled, exactly as today, then once per group, and keep `by_class` only when there are two or more groups (R10).
- `before` (the last window) is built from the previous records with their classes, so the mix note can compare like with like.
- `_mix_notes(window, previous)` is a pure function over the two gate dicts, with `MIX_MOVE = 0.2` as a module constant. It returns `[{kind, pooled_move, classes: {class: move}, mix: bool, shares: {...}}]`.
- `_pipeline_speed_text()` adds the lines R13 names. `retro --insights` and the report read the same dict, so the insight agents see `by_class` and the notes with no other change.

Edge cases:
- A window where every change is unknown: one group, no `by_class`, `classes` empty, `unknown` = n.
- A class present in only one window: listed in the note's shares, never given a move.
- A window with no factory change: unchanged (`_no_factory_text()`).

**Out of scope.** These stay pooled as today: lead time, stage clocks and the scorecard rows. They are dominated by people's and queues' waits, not by the machine. The `hosts` figures are also untouched: a class hash read from another repo would be a host fact this repo's report doesn't carry. The factory's `runs/machine-use.jsonl` rows, `factory.py` and `factory_records.py` don't change.

## Contracts touched

- **The metrics trailer format and event list: extend, never redefine** (`metrics.py`'s docstring; AGENTS.md *Metrics*). This adds one new line key, `Sdlc-Machine`, and no field on an existing line. The order of the existing lines is unchanged, because the new line is last. `parse_trailers()` gains a branch for the new key only. `.sdlc/SDLC.md` lists "a new trailer line beside the old ones" as additive, so this doesn't raise the tier on that ground. The change is Tier 2 by its intent.
- **Measuring never refuses** (`measure_change()`: "Never raises"). `machine_facts()` never raises, and `_machine_line()` catches anything else into ` machine=failed`. R7 pins that every other line stays the same.
- **Nothing about a project or a workspace** (`tests/test_nothing_local.py`). The line holds numbers, an arch word and a hash (R3), never a host name, user or path. The class hash is of those same numbers, so it says no more than they do. The retrospective's report, committed to this public repo, prints cores, memory and arch. That is no more than every `Close` commit's trailer already says.
- **The scripts run on Windows** (`tests/test_windows.py`). `ctypes` is imported inside `machine_facts()` only. No subprocess is run, so no `encoding=` is needed. The facts test is marked `portable`.
- **`metrics.py` is pure** (its docstring, AGENTS.md *Modules loaded by path*). It gets `hashlib` and formatting only. The reading lives in `sdlc.py`.
- **`factory_records.py`'s copies pinned by `tests/test_modules.py`.** Not touched: D1 keeps the factory's rows as they are.
- **Retrospectives are read-only but for their report** (AGENTS.md *Retrospectives*). They stay that way: the new figures come from trailers already read, with no new git reads and no host commands.
- **An item no record could show is `unmeasured`, never `unused`.** Unknown is its own group here, under the same rule (R9).

## Alternatives rejected

- **Recording the machine on each factory step's row (`runs/machine-use.jsonl`), with close summarising them.** This would touch `factory.py`, `factory_records.py` and their pinned copies, and it would still leave a hand-built change with no rows and no machine. The ledger already ties every timed step to the closing clone (D1), so per-row records would only add value for a clone that moves mid-change. That is too rare to pay for in three files and a new contract.
- **Using `[machine] slots`, or `SDLC_CPUS`, as the machine's size.** Those are what the base branch's config said, and the share a step was given, not the machine (intent, Problem).
- **Using `usable_cores()` for `cores`.** Affinity and container limits vary by process, so one machine could get two classes. The class is about the machine. The share a step got is already on `Sdlc-Use`.
- **Hashing the CPU model or a hardware id into the class.** This would tell machines apart best, but it is closest to identifying the person's machine (intent, Constraints). Left for the person (D2).
- **A readable class (`8c-16g-arm64`) in place of a hash.** It is clearer in a report, but the intent asks for a hash, and the trailer already carries the readable facts beside it. The report prints them with the hash (R13).
- **Inferring a class for an old `Close` commit from its date, or from the nearest commit's machine.** The intent's constraints forbid it, and it would pool guesses into real figures.
- **Splitting lead time and the stage clocks by class.** They measure people and queues more than the machine. Splitting them would add noise to the scorecard. They can come later if this change's figures show the need.
- **Putting the new line before `Sdlc-Use`, or beside `Sdlc-Runtime`.** It would move lines tests pin by position, for no reader's benefit. Last moves nothing.

## Verification

Run with no person present:

```sh
uv run --group dev pytest -q tests/test_metrics.py -k machine
uv run --group dev pytest -q tests/test_sdlc.py::test_machine_facts_never_raises
uv run --group dev pytest -q tests/test_archive.py -k "machine or times_a_factory_change or close_output"
uv run --group dev pytest -q tests/test_retro.py -k "machine or class or mix or per_core"
uv run --group dev pytest -q tests/test_feature_map.py tests/test_windows.py tests/test_nothing_local.py
uv run --group dev pytest -q -m portable
./check.sh
```

A healthy run passes every test it collects, with none collected as zero. `./check.sh` ends green with ruff, the formatter, pytest and `claude plugin validate --strict` all passing. `sdlc.py drift` reports nothing, since this change doesn't touch `defaults/` or `guide/`.

Acceptance: `checks.md`'s `## The machine line is documented` exits 0 (R15).

The person's own look, after the change lands:

- Close a change, and check that its `Close` commit's last line reads like `Sdlc-Machine: cores=<n> mem_gb=<n> arch=<word> class=<8 hex>` with this machine's numbers: `git log -1 --format=%B main`.
- Run `uv run --quiet --script scripts/sdlc.py retro --json` on this repo, and check that `pipeline.classes` lists one class (or more, if you closed changes on another machine) and that `unknown` counts every change closed before this one. A two-class window shows `by_class` under the gates. Reading whether a mix note's wording is useful is a judgment only you can make.

## Boundaries

- **Always:** write the line on a landed change's `Close` commit. Leave out a fact that can't be read. Read a missing class as unknown.
- **Ask first:** any change to which facts go into the class (D2), because it splits the history's classes.
- **Never:** write a host name, user, path or CPU model. Stop or fail close over the machine. Guess an old commit's machine. Change any existing trailer line or its order. Touch the factory's rows.

