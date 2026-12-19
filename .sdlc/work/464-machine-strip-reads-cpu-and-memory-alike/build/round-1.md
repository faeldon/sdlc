I built all 11 requirements, writing each test first, and the full gate passes: 7140 passed, 69 skipped, ruff clean, and `claude plugin validate --strict` passes. Nothing is committed, and I didn't touch the register. At the start of the session every shell command was refused because the machine was short of memory. Once the shell came back, I watched each new test fail for the expected reason before writing the code. This reply repeats the round's report; the five commands the script flagged as piped now pass when run on their own.

**What I built, slice by slice**
1. **Reading the figures (R1, R2).** `factory.py` gets two new functions. `figures_of()` is pure and sits beside `pressure_of()`; `memory_figures()` sits beside `memory_pressure()`.
   - On macOS it runs `vm_stat` and one `sysctl`, each with no shell, no stdin and a 5-second timeout.
   - On Linux it reads `/proc/meminfo`. On Windows it calls `GlobalMemoryStatusEx`, importing `ctypes` only inside the function.
   - Any failure, or the suite's switch being set, gives None.
   - `memory_pressure()` and `pressure_of()` are unchanged in both scripts.
2. **Keeping them (R3).** `_read_memory()` adds `mem_wanted`, `mem_has` and `mem_parts`, plus `mem_critical` where the platform names a pressure level. If the read fails, those keys are left out. Nothing is passed back to `machine_slots()`, so no ratio can let a step start or make one wait.
3. **Core's reader (R4).** `factory_records.read_reading()` checks each new key and gives None for anything malformed. A bool never counts as a number.
4. **`status` (R10).** The `Machine` line now ends with `· cpu 1.2× (11.7 on 10 cores) · mem 1.1× (36.0 GB of 32) · 3m ago`. It adds `, stalled`, `, pressure` or `, critical` when the reading says so. A new `_gb()` helper formats GB.
5. **The board (R5–R9).** I rewrote `machineLine()`.
   - One gauge, styled `--slots: n`, holds a single heading line, the meter and one `machine-bar`.
   - The bar fills to the higher of the two ratios, takes the colour of whichever resource is higher (memory on a tie), and its hover says which.
   - A stale reading shows no ratio and no bar.
   - `.cpu-bar` is gone, along with both fixed widths (286px on the bar, 28px on each cell). The gauge's width is now `calc(var(--slots) * 30px - 2px)`.
6. **Docs (R11).**
   - `MACHINE.md`: *Reading what you see* and the `status` example.
   - `REFERENCE.md`: the hand gate's paragraph, plus one sentence in *The machine's share*.
   - The factory README's paragraph on the reading.
   - `checks.md` has *The docs no longer quote the old strip*. It passes now, and I confirmed it would fail on the old `REFERENCE.md`.

**Tests added**
- `test_memory_figures_parse_each_platforms_text` (14 samples). The intent's macOS reading gives 36.0 GB wanted of 32, with parts 16.5, 19.3, 10.5 and 0.2.
- `test_memory_figures_never_fail_a_reading` covers a raise, a timeout, exit 1, the switch set and an unknown platform.
- `test_this_machine_gives_memory_figures` (`real_memory`, `portable`) passed against this Mac's real memory.
- In `test_machine.py`:
  - `test_the_reading_keeps_the_memory_figures`
  - `test_a_failed_figure_reading_leaves_the_rest`
  - `test_the_memory_ratio_never_admits_or_holds`: at 5× with no pressure the step starts at once; at 0.5× under pressure it waits.
- `test_the_reading_gives_its_memory_figures_when_well_formed` (15 cases).
- In `test_board.py`:
  - `test_the_strip_reads_cpu_and_memory_alike`
  - `test_each_figure_hovers_its_units_and_parts`
  - `test_one_bar_fills_to_what_binds`
  - `test_the_bar_and_the_meter_end_together` at 10 and 18 slots: the width limit works out to 298px and 538px, 28px per cell.
- Rewritten:
  - the stale test;
  - the strip test, renamed `test_the_strip_draws_its_meter_legend_and_queue`;
  - the `status` CPU test;
  - the doc-quote test, which now also pins the `status` line with figures.

**Existing tests I changed so they still pass**
- `tests/test_modules.py` (`OWN_ENV`) and `tests/test_git_reads.py` (`NO_REF_MOVES`) now list `memory_figures` next to `memory_pressure`. Like it, it starts fixed tools and runs no git. The full gate caught the second list.
- `test_the_bar_is_drawn_from_the_capped_fraction` now expects the bar's new width formula, and allows the gauge's `--slots` style. That style is built only from a value checked to be a whole number.

**`plan.md`** was written before any code. Afterwards I added the three test files above and the factory README to its file list. `notes.md` has nothing in it.

**Departure from the spec's wording:** R7 writes the critical note as `· the kernel reports critical memory pressure`, with no leading space. I built it as ` · the kernel reports …` to match the pressure note.

- DECISION: [default] Colour the bar's fills `--bar-cpu` #4a6a86 / `--bar-mem` #8a4fa3 (light) and #8fb3d1 / #d0a2e6 (dark)? Going ahead with these unless told otherwise.
  - OPTION: muted blue for cpu, purple for memory — distinct from the four slot colours and from the wait and stop colours; a guess until the person sees it
  - OPTION: reuse `--wait` / `--accent` — no new variables; looks like a wait or a link, which it isn't
  - WHY: R8 only asks for a colour per class in each theme, and the meter already uses the slot colours
- PERSON: the spec's Verification look: run `sdlc.py board` with `[machine] slots` at 18 and at 10 while a step holds slots, check that the bar and `cpu …× · mem …×` end under the last cell, including in a narrowed window, and read each hover. The maintainer.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_gate.py -k "memory_figures"
$ uv run --group dev pytest -q tests/test_machine.py -k "memory_figures or failed_figure or memory_ratio"
$ uv run --group dev pytest -q tests/test_gate_queue.py -k "well_formed"
$ uv run --group dev pytest -q tests/test_gate_queue.py -k "test_status_says_the_cpu_reading_beside_the_slots"
$ uv run --group dev pytest -q tests/test_gate_queue.py -k "doc_quotes"
$ uv run --group dev pytest -q -m "real_memory and portable" -k figures
$ uv run --group dev pytest -q tests/test_git_reads.py
$ uv run --group dev ruff check tests/test_git_reads.py && uv run --group dev ruff format --check tests/test_git_reads.py
$ uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_gate_queue.py tests/test_machine.py tests/test_hand_gate.py tests/test_factory_gate.py tests/test_modules.py tests/test_windows.py tests/test_git_reads.py
$ sh -c "$(sed -n '/^```sh$/,/^```$/p' .sdlc/work/464-machine-strip-reads-cpu-and-memory-alike/checks.md | sed '1d;$d')"
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 464
```
