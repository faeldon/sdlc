---
id: 464
slug: machine-strip-reads-cpu-and-memory-alike
kind: plan
created: 2026-12-19
updated: 2026-12-19
---

# 464 — The Machine strip reads CPU and memory alike, on one line, with one bar as wide as its meter · plan

> Written after reading `factory.py`'s memory and CPU readings (`pressure_of()`,
> `memory_pressure()`, `_read_memory()`, `machine_slots()`), `factory_records.read_reading()`,
> `sdlc.py`'s `machine_use()` and `status` printer, `board.html`'s `machineLine()` and its CSS,
> and the tests and docs that pin them.

## Files to change

- `plugins/factory/scripts/factory.py`: `figures_of()` (new, pure, beside `pressure_of()`);
  `memory_figures()` (new, beside `memory_pressure()`), with `MACOS_VM_STAT`, `MACOS_FIGURES` and
  `FIGURES_TIMEOUT`; `_read_memory()` keeps `mem_wanted`, `mem_has`, `mem_parts`, `mem_critical`.
  `memory_pressure()`, `pressure_of()`, `MACOS_PRESSURE` and `_short_of_memory()` untouched.
- `scripts/factory_records.py`: `read_reading()` validates the four new keys.
- `scripts/sdlc.py`: `machine_use()`'s docstring names the figures; `status`'s `Machine` line
  builds the `cpu <r>× (…)` and `mem <r>× (…)` fragments, through a small `_gb()`.
  `memory_pressure()` untouched.
- `scripts/board.html`: `machineLine()` rewritten (gauge, one-line heading, ratios, hovers, one
  bar), `gb()` and `ratio()` helpers beside it; CSS: `.m-gauge`, `.m-headline` on one line,
  `.m-mem.critical`, `.machine-bar` and its fills, `--bar-cpu`/`--bar-mem` in all three theme
  blocks; `.cpu-bar` and both `max-width` caps gone.
- `tests/test_factory_gate.py`: `test_memory_figures_parse_each_platforms_text` (R1),
  `test_memory_figures_never_fail_a_reading` and the `real_memory`/`portable` figures test (R2).
- `tests/test_machine.py`: the reading keeps the figures; a raising stand-in leaves them out; the
  ratio never admits or holds (R3).
- `tests/test_gate_queue.py`: the parametrized reader test for the new keys (R4); the reader's CPU
  test updated for the new keys; the rewritten `test_status_says_the_cpu_reading_beside_the_slots`
  (R10); `test_the_machine_doc_quotes_what_the_code_prints` (R11).
- `tests/test_board.py`: `machineLine()` cases (R5), stale (R6), hovers (R7), the bar (R8), the
  gauge's geometry (R9); the old strip tests that quote `mem ok` and `cpu-bar` rewritten.
- `tests/test_modules.py` (`OWN_ENV`) and `tests/test_git_reads.py` (`NO_REF_MOVES`):
  `memory_figures` added beside `memory_pressure`, a fixed tool's child (`vm_stat`, `sysctl`) that
  takes no `child_env()` and moves no ref. Found by the full gate, not foreseen here.
- `tests/test_board.py`'s `test_the_bar_is_drawn_from_the_capped_fraction`: the bar's width is
  `Math.min(high, 1)` now, and the gauge's `--slots` is the one other style allowed.
- `plugins/factory/MACHINE.md` (*Reading what you see*) and `docs/REFERENCE.md` (the hand gate's
  paragraph, *The machine's share*): the new strip and `status` line (R11). And
  `plugins/factory/README.md`'s paragraph on the reading, which quoted `cpu <load>/<cores>`.
- `.sdlc/work/464-machine-strip-reads-cpu-and-memory-alike/checks.md` (new): *The docs no longer
  quote the old strip*.

## Work order

1. **The figures, parsed** (R1): `figures_of()` and its fixed samples. Stops at a pure function
   with its test green.
2. **The figures, read** (R2): `memory_figures()`, its failure test and the real-machine test.
3. **The figures, kept** (R3): `_read_memory()` writes them; the admission tests show no ratio
   admits or holds.
4. **Core reads them** (R4): `read_reading()` and its parametrized test; the CPU reader test's
   expected dicts gain the four keys as None.
5. **`status` says them** (R10): the `Machine` line's fragments and its rewritten test.
6. **The board** (R5–R9): `machineLine()`, its helpers and CSS, each case's node test; the old
   strip tests rewritten to the new words.
7. **The docs** (R11): `MACHINE.md`, `REFERENCE.md`, the doc-quote test and `checks.md`.

## Tests

- R1: `test_memory_figures_parse_each_platforms_text` — the intent's macOS sample (36.0 GB of 32,
  parts 16.5/19.3/10.5/0.2), a `G` swapusage, Linux with and without `MemAvailable`, Windows, and
  broken text per platform, a has of 0, an unknown system.
- R2: `test_memory_figures_never_fail_a_reading` (raise, timeout, exit 1, the switch set);
  `test_this_machine_gives_memory_figures` (`real_memory`, `portable`); `test_windows.py`'s scans.
- R3: `test_the_reading_keeps_the_memory_figures`, `test_a_failed_figure_reading_leaves_the_rest`,
  `test_the_memory_ratio_never_admits_or_holds` in `tests/test_machine.py`;
  `test_the_memory_copies_are_the_factorys` unchanged.
- R4: `test_the_reading_gives_its_memory_figures_when_well_formed` (parametrized).
- R5, R7, R8: `test_the_strip_reads_cpu_and_memory_alike` and its bar/hover assertions.
- R6: the rewritten `test_the_strip_says_its_reading_age_and_stale_past_the_bound`.
- R9: `test_the_bar_and_the_meter_end_together`.
- R10: the rewritten `test_status_says_the_cpu_reading_beside_the_slots`.
- R11: `test_the_machine_doc_quotes_what_the_code_prints`; `checks.md`'s section.
- The look on a real browser is the spec's Verification, the person's.

## Rollback

`git revert` undoes it all. The only data written outside the repo is the four new keys in
`sdlc-factory-machine-reading.json` in the git common dir, which the next reading overwrites and an
older reader ignores; nothing to undo by hand.
