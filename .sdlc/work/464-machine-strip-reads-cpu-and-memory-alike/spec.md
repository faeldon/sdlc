---
id: 464
slug: machine-strip-reads-cpu-and-memory-alike
kind: spec
created: 2026-12-19
updated: 2026-12-19
---

# 464 — The Machine strip reads CPU and memory alike, on one line, with one bar as wide as its meter · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. R1. `factory.py` has a pure `figures_of(system, *texts)`. From each platform's raw text it gives memory **wanted** and **has**, in whole bytes, and the **parts** of wanted, or None.
   - `darwin`, from `vm_stat`'s output and the output of `sysctl -n hw.memsize vm.swapusage kern.memorystatus_vm_pressure_level`:
     - wanted is (wired + anonymous + stored in compressor) × the page size, plus swap used.
     - has is `hw.memsize`.
     - The parts are `in_use` (wired + anonymous), `compressed`, `compressor` (pages occupied by the compressor) and `swapped`.
     - `critical` is the level being 4 or more.
   - `linux`, from `/proc/meminfo`:
     - wanted is (`MemTotal − MemAvailable` + `SwapTotal − SwapFree`) × 1024.
     - has is `MemTotal` × 1024.
     - The parts are `in_use` and `swapped`.
   - `win32`, from the text `<ullTotalPageFile> <ullAvailPageFile> <ullTotalPhys>`:
     - wanted is the commit charge, `TotalPageFile − AvailPageFile`.
     - has is `TotalPhys`.
     - There are no parts.

   It gives None for text that won't parse, for a has of 0, and for any other `system`. `test_memory_figures_parse_each_platforms_text` checks this on fixed samples. One is the intent's macOS reading, which must give 36.0 GB wanted of 32 GB, with parts 16.5, 19.3, 10.5 and 0.2. The others are a swapusage line in `M` and one in `G`, a `meminfo` with no `MemAvailable`, and broken text for each platform. The test fails if any sample's figures differ.
2. R2. `factory.py`'s `memory_figures()` reads this machine through `figures_of()`.
   - Each platform's means is opened or imported inside it alone: `ctypes` only on `win32`.
   - Each subprocess runs with `encoding="utf-8"`, `errors="replace"`, `stdin=subprocess.DEVNULL` and a 5-second timeout, never through a shell.
   - It gives None where the platform has no reading, on any failure (raise, timeout or non-zero exit), and while `NO_MEMORY_READING` is `1`. It never raises.

   `test_memory_figures_never_fail_a_reading` stands in a `subprocess.run` that raises, times out or exits 1, and one that would answer while the switch is set. It fails if any of these gives figures or raises. A `real_memory`, `portable` test checks that on `darwin`, `linux` or `win32` the figures give a has above 0 and a wanted of 0 or more. `tests/test_windows.py`'s existing scans fail on a subprocess with no encoding, or on `ctypes` imported at the top.
3. R3. `_read_memory()` keeps four more keys in `MACHINE_READING`, beside `pressure`, `at` and the CPU figures: `mem_wanted`, `mem_has`, `mem_parts` and, where the platform names one, `mem_critical`. When `memory_figures()` gives None or raises, the keys are left out and the rest of the reading is written as today. The step's admission never depends on them.

   In `tests/test_machine.py`:
   - A stand-in for the figures is kept as given.
   - With a stand-in that raises, the reading still has `pressure` and `at` and no `mem_` key, and the step is still admitted.
   - With figures at 5× and no pressure, a step is admitted with no memory wait.
   - With figures at 0.5× and pressure reported, it waits for memory.

   Each of these fails if the ratio ever admits or holds a step.

   `test_the_memory_copies_are_the_factorys` keeps passing unchanged, because `memory_pressure()` is untouched in both scripts.
4. R4. `factory_records.read_reading()` reads the new keys. Each is None unless well formed:
   - `mem_wanted` is a whole number of 0 or more.
   - `mem_has` is a whole number of 1 or more.
   - `mem_parts` is an object. Only the names `in_use`, `compressed`, `compressor`, `swapped` are kept, each a whole number of 0 or more.
   - `mem_critical` is a bool.

   An older factory's reading, with none of these keys, still reads, with each new key None. `machine_use()` passes them through. A parametrized test in `tests/test_gate_queue.py`, shaped like `test_the_reading_gives_its_cpu_figures_when_well_formed`, fails if a malformed value comes through, a bool counts as a number, or an older reading stops reading.
5. R5. The heading line shows `Machine` on the left. On the right, in one span right-aligned to the meter's right edge, it shows:
   - `cpu <r>×`, the load over the cores to one decimal, only while the reading holds both;
   - then `mem <r>×`, wanted over has to one decimal, while the reading holds both. With no memory figures it shows `mem –`;
   - the two joined by ` · `, as in `cpu 1.2× · mem 1.1×`.

   The cpu span's class:
   - `m-cpu` at or under 1×;
   - `m-cpu over` past 1×.

   The memory span's class:
   - `m-mem` at or under 1× with no pressure;
   - `m-mem over` past 1×, or while `pressure` is true, with or without figures;
   - `m-mem critical` while `mem_critical` is true, styled in `var(--stop)`.

   The words `mem ok` and `mem pressure` are gone from the page. A `machineLine()` test in `tests/test_board.py` checks each case's text and classes: readings at 0.5×, exactly 1×, and 1.17× for each resource; 0.5× under pressure; critical; and no memory figures, with and without pressure. It fails if any of them differs.
6. R6. While the reading is no older than `MACHINE_STALE_SECONDS`, no age is shown. Past it:
   - The words read `cpu stale` (only where the reading holds CPU figures) and `mem stale`, then ` · <age> ago`, for example `cpu stale · mem stale · 2h 0m ago`.
   - Both spans are muted and slanted.
   - The bar is left out.

   The rewritten `test_the_strip_says_its_reading_age_and_stale_past_the_bound` fails if a fresh reading shows an age or a stale one shows a ratio.
7. R7. Each figure's hover gives its units and parts, then when it was read. Formats:
   - cpu: `<load> threads runnable on <cores> cores · read at <at>`, plus ` · stalled` when PSI said so.
   - Memory: `<wanted> GB wanted of <has>`, then `: ` and each recorded part, then ` · read at <at>`.
     - Parts are phrased as `<in_use> in use`, `<compressed> compressed into <compressor>` and `<swapped> swapped`, joined by `, `.
     - With no parts, nothing follows the has.
     - ` · the kernel reports memory pressure`, or `· the kernel reports critical memory pressure`, is added while the reading says so.
   - With no memory figures: `read at <at>`, with the same pressure note. With no reading at all: `no memory reading yet`.
   - GB is 2³⁰ bytes, to one decimal. The has drops a trailing `.0`.

   A test fails unless the intent's macOS sample hovers exactly `36.0 GB wanted of 32: 16.5 in use, 19.3 compressed into 10.5, 0.2 swapped · read at 2026-12-18T10:00:00Z`.
8. R8. Under the meter there is one thin bar, class `machine-bar`. It shows only while the reading is fresh and holds at least one ratio.
   - Its fill is `min(the higher ratio, 1) × 100%`, rounded.
   - Its fill's class is `fill cpu` or `fill mem`, by the higher ratio, with `mem` on a tie. Each class has its own colour in both themes.
   - Its title is `<cpu|memory> binds at <r>×: the meter is what the factory handed out to its steps, by weight; this bar is what the machine carries, every process included`.
   - The old `cpu-bar` is gone.

   A test checks the bar's width, class and title for cpu binding, memory binding, a tie, a single ratio and none. It fails on any mismatch.
9. R9. The meter and the bar are always exactly as wide as each other, at any slot count. This fixes bug 2026-12-19-21.
   - The heading line, meter and bar sit in one `m-gauge` element. Its `style` is `--slots: <n>`, where `n` is `m.slots` when it is a whole number of 0 or more, else 0.
   - The CSS gives `.m-gauge` `max-width: calc(var(--slots) * 30px - 2px)` and `min-width: max-content`.
   - `.meter` and `.machine-bar` get `width: 100%` and no `max-width`.
   - `.meter .cell` keeps `flex: 1 1 0` and loses its `max-width: 28px`.
   - `max-width: 286px` is gone.

   A test runs `machineLine()` at 10 and at 18 slots, then:
   - asserts the gauge's style is `--slots: 10` and `--slots: 18`, and that the meter and bar are both its children;
   - evaluates the CSS cap to 298px and 538px, and checks that each cell is 28px at the cap: `(cap − (n − 1) × gap) / n`;
   - fails if the meter, the bar or a cell carries a `max-width` of its own.
10. R10. `status`'s `Machine` line ends with the same figures, each only when read, then the age after them:
    - ` · cpu <r>× (<load> on <cores> cores)`, with `, stalled` when PSI said so;
    - ` · mem <r>× (<wanted> GB of <has>)`, with `, pressure` or `, critical` while the reading says so;
    - ` · <age> ago` after the last figure shown.

    With neither figure there are no words and no age, as today. The rewritten `test_status_says_the_cpu_reading_beside_the_slots` fails if any case's line differs:
    - both figures;
    - CPU alone;
    - memory alone under pressure;
    - critical;
    - an older reading with neither.
11. R11. `plugins/factory/MACHINE.md` (*Reading what you see*) and `docs/REFERENCE.md` (the hand gate's paragraph, and *The machine's share*, which gains one sentence saying the reading records memory wanted and has, which nothing waits on) describe the new heading line, the hovers, the bar and `status`'s line. `test_the_machine_doc_quotes_what_the_code_prints` is updated to quote `Machine cpu 1.2× · mem 1.1×` and the bar's title from the pieces the page builds. A failing quote fails it. The change's `checks.md` section `## The docs no longer quote the old strip` checks that neither doc holds `` `mem ok` ``, `` `cpu 11.7/10` `` or `mem ok · 3m ago`.

## Design

**Assumptions checked in the code.**
- The hand gate in `sdlc.py` reads `MACHINE_READING` (`machine_use()`, `scripts/sdlc.py:4526`) but never writes it. Its `memory_pressure()` copy feeds only its wait. So the figures are the factory's alone: core gets no copy of `figures_of()` or `memory_figures()`, and `sdlc.py`'s pinned `memory_pressure()` is untouched.
- A CPU reading is kept only for a step admitted by measured fit (`_read_memory(where, seen)`, `factory.py:7079`). A memory reading is kept at every admission attempt. So `cpu` may be missing while `mem` shows, and the board already handles that.
- The board's node tests run under node over a stand-in DOM with no layout engine. So R9 pins the geometry by structure and by evaluating the CSS, and the look itself goes in Verification.
- `h()` sets every attribute but `class` through `setAttribute` (`board.html:499`). So `style: "--slots: 18"` is a plain attribute string, built from a number checked to be whole, never from text in the state.

**Reading (factory).** `figures_of()` sits beside `pressure_of()` and is pure like it. `memory_figures()` sits beside `memory_pressure()`.
- On macOS it runs `vm_stat`, then one `sysctl -n hw.memsize vm.swapusage kern.memorystatus_vm_pressure_level`, in a new constant `MACOS_FIGURES`. `MACOS_PRESSURE` stays as it is.
- The page size comes from `vm_stat`'s header (`page size of N bytes`). Counts are the `Pages wired down`, `Anonymous pages`, `Pages stored in compressor` and `Pages occupied by compressor` lines, each with its trailing `.` dropped.
- Swap used is `vm.swapusage`'s `used = <n><K|M|G>`.
- On Linux it reads `/proc/meminfo`. On Windows, `GlobalMemoryStatusEx` with the same structure `memory_pressure()` declares, formatted as text for `figures_of()`.

`_read_memory()` calls `memory_figures()` after `_short_of_memory()`, inside `suppress(Exception)`. Then it adds `mem_wanted`, `mem_has`, `mem_parts` and `mem_critical` (macOS alone) to `kept` before the write. The return value is still `short`. Nothing new is passed back to `machine_slots()`, so no caller can read a ratio. The figures are recorded in bytes, as whole numbers. Rounding to GB is the reader's.

**Core's reader.** `factory_records.read_reading()` validates the four keys as R4 says. `machine_use()` already passes the dict through to the board's `/state.json` and to `status`.

**The board.** `machineLine()` builds:

- `div.m-part` > `div.m-gauge[style=--slots: n]` > `div.m-headline` (`h2.m-head` "Machine", `span.m-figs` holding the cpu span, ` · `, and the memory span) + `div.meter` + optional `div.machine-bar > div.fill`
- the legend, after the gauge.

CSS:
- `.m-headline` becomes `flex-wrap: nowrap; justify-content: space-between; white-space: nowrap`.
- `.m-mem.critical` gets `var(--stop)` and weight 700.
- `.machine-bar .fill.cpu` and `.fill.mem` take `--bar-cpu` and `--bar-mem`, defined in each theme block beside the slot colours.

The gauge's cap is n × 28px cells + (n − 1) × 2px gaps, which is the same as `calc(var(--slots) * 30px - 2px)`. The meter and bar are both `width: 100%` of it, so they end together however narrow the strip's column makes the gauge. `min-width: max-content` keeps the heading line on one line for a small pool. At that width the cells, now uncapped, grow past 28px together with the bar.

Display helpers live in the page: `ratio(a, b)` gives `x.y×` and `gb(bytes)` gives one decimal of 2³⁰.

**`status`.** The `Machine` block in `cmd_status`'s printer (`scripts/sdlc.py:13856`) builds the cpu and memory fragments R10 names. GB uses the same 2³⁰ rule, in a small `_gb()` helper. The age follows the last fragment shown.

**Edge cases.**
- A has of 0 is never recorded (R1), so neither side divides by it.
- `cores` of 0 is already None in `read_reading()`.
- A stale reading draws no ratio and no bar.
- A reading from before this change shows `cpu` as a ratio when it has CPU figures, and `mem –`, coloured by its pressure.
- Windows has no CPU reading, so it shows `mem` alone.

**Boundaries.**
- Always: the wait stays the kernel's pressure level. A figure that won't read is left out. The board and `status` only read.
- Asks first: nothing. No config key is added, and no host command is run.
- Never:
  - a ratio in `machine_slots()`, `_short_of_memory()` or any admission path;
  - an edit to either `memory_pressure()`;
  - per-step peak memory, which the entry lists as a later step.

## Contracts touched

- **`factory.py` never imports `sdlc.py`, and core reads the factory's files with copies in `factory_records.py` alone.** The new keys are read by `read_reading()` in `factory_records.py`. `sdlc.py` reaches them only through `machine_use()`. No file name changes, so `tests/test_modules.py`'s name pins stand.
- **`factory_records.py` is pure** (no subprocess, no import of `sdlc.py`). `read_reading()` stays a JSON parse.
- **The board builds every node with `textContent`, writes nothing, and serves `127.0.0.1` alone.** Every new node goes through `h()`. The one `style` value is built from a checked whole number. Nothing is written.
- **The scripts run on Windows.** `ctypes` is imported inside `memory_figures()` alone. Each new `subprocess.run` names `encoding="utf-8"` and `errors="replace"`, and none uses `shell=True`. The new `real_memory` figures test is `portable`, so CI's Windows job checks the `GlobalMemoryStatusEx` path.
- **Pinned copies (`tests/test_hand_gate.py`).** `memory_pressure()`, `pressure_of()` and the `MEMORY_*`/`MACOS_PRESSURE` constants stay identical in both scripts. Nothing new needs a pin, because core has no copy of the figures.
- **The suite never reads real memory unless marked.** `memory_figures()` honours `NO_MEMORY_READING` itself, which the session-wide fixture and `no_memory_reading` set for every unmarked test and its children.
- **A doc's claim the change made false** (REVIEW.md). R11 rewrites each sentence in `MACHINE.md` and `REFERENCE.md` that quotes the old strip. The builder also greps `AGENTS.md` and both READMEs for `mem ok`, `cpu-bar` and `load bar`; today none holds them. `machine_use()`'s docstring gains the memory figures.

No policy needs to change.

## Alternatives rejected

- **Used over total memory.** Memory in use never passes the total, because macOS compresses and every platform swaps the excess. So it would hide exactly the overflow the CPU ratio shows (intent, Problem).
- **Returning figures, or the level, from `memory_pressure()`.** It is pinned source-for-source to the hand gate's copy, and it is the wait rule's input. Widening it would touch the wait path the constraints fix. A separate `memory_figures()` reads the critical level from its own `sysctl` call instead.
- **`host_statistics64` through `ctypes` on macOS.** It saves a subprocess but depends on Mach's `vm_statistics64` struct layout, which a reader can't check against anything. `vm_stat`'s text is stable, the pressure reading is already a subprocess, and readings happen only at an admission attempt and once every `MEMORY_POLL` while waiting.
- **Setting the bar's cap in px from JS (`m.slots × 30 − 2`).** That copies the cell size and gap out of the CSS into the script, where the two drift. A shared gauge, with the cap computed from one `--slots` value in CSS, keeps the numbers in one place.
- **Two bars, one per resource.** The intent asks for one bar, filled by what binds. A second bar would put back the clutter the one-line heading removes.
- **Removing the bar** (the subtraction). The bar is where the factory's booking and the machine's load are seen to disagree (6 of 10 slots at 4.3×), which the intent names as the useful signal. Removing the fixed width, not the bar, is the fix.
- **Recording GB.** Rounding at write time loses what a later reader might want. Bytes are exact, and display is the reader's.
- **Per-step peak memory in the machine history.** This is the entry's "later step". It changes `MACHINE_USE`'s rows and `retro`'s reading of them, and is a change of its own.

## Verification

- `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict`, all green, with the collected count above zero.
- `uv run --group dev pytest -q tests/test_board.py tests/test_gate_queue.py tests/test_machine.py tests/test_hand_gate.py tests/test_factory_gate.py`: green.
- `uv run --group dev pytest -q -m "real_memory and portable" -k figures`: passes on this macOS machine, reading real figures. CI runs the same test on Windows and Linux.
- `sh` of the change's `checks.md` section *The docs no longer quote the old strip*: exits 0.
- The person's look, which isn't a requirement's check because no layout engine runs in the suite:
  1. Run `uv run --quiet --script scripts/sdlc.py board` with `[machine] slots` at 18, then at 10, while a factory step holds slots.
  2. In the browser, check that the bar's right end sits under the last cell's right edge at both sizes, and when the window is narrowed.
  3. Check that `cpu …× · mem …×` ends at the same edge.
  4. Hover each figure and the bar and read the words.

