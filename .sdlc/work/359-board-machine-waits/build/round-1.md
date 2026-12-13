I've built all 17 requirements of the spec as `plan.md` laid them out. The gate itself has not run yet. The full `check` was stopped by the time limit while still waiting for 6 gate slots, with the pool full (10 of 10 in use) and the check itself never started, so the round's gate will be its first full run. Every test file the change touches passes when run by name, and ruff is clean.

The browser test for the card's line skipped because this machine has no Chromium. The page's rendering is otherwise checked only by reading its source, and by your look in Verification.

## Slices built

1. **Why a step waits** (R1, R6): both copies of `read_ticket()` read a `cause` (`slots`, `memory`, else None, and the ticket still reads). `gate_queue()` gives `cause` (`unknown` when none), and `status` prints `slots full`, `memory pressure` or `cause unknown` on each queue line.
2. **What `machine_slots()` publishes** (R2–R5, R10):
   - It takes new `step` and `record` arguments, which every caller now passes: `check`, `gate`, `accept`, `precheck` and agent sessions.
   - While it waits, it rewrites its ticket's `cause` whenever the reason changes, and keeps each memory reading in `sdlc-factory-machine-reading.json`.
   - Once it holds its slots it keeps a hold file plus lock until the step ends. Dead holds are cleared by the factory alone.
   - A step that waited past the grace appends a row to `runs/machine-waits.jsonl`, including a wait that ran out (`took: false`).
   - Every recording write drops `OSError`, so recording never changes when a step starts.
   - I also added `MACHINE_WAITS` to `RESOLVE_RECORDS`, so a resolver's row written mid-rebase is staged like `LAND_TIMES`.
3. **Core's copies** (R11): `factory_records.py` gained the pinned names, `read_hold()`, `read_reading()`, `machine_waits()` and `machine_spans()`.
4. **The board** (R7, R8, R16): `sdlc.machine_use()` reads the holds read-only. `state()` carries `machine`, and each card with a live ticket carries `machine_wait`. The page shows `waiting for the machine: place N · kind · time · cause` on the card and the pool in use in the queue strip, all built by `h()`.
5. **A park on the machine** (R9): `park_line()` now says `waited past the limit for the machine: slots|memory; retry …`. I kept the `; ` so `status` can still split the line in two.
6. **Measuring** (R12, R13): `pool` and `memory` are new timed causes after the existing ones, giving `wait_pool`, `wait_memory`, `idle_pool` and `idle_memory`. When the rows file is on the branch, a round gate's `Waited:` no longer counts as `idle_slot`, so no wait counts twice.
7. **The retro** (R14, R15): `IDLE_SPLIT` keeps old `Close` lines split. The new causes are named `the machine's slots` and `memory`. `pipeline.machine` gives waits per step with their spread, seconds by cause, which cause dominates, and seconds per change; each change's own figure is in `changes`.
8. **Docs** (R17): `docs/REFERENCE.md`, `plugins/factory/README.md`, `AGENTS.md`, and `metrics.py`'s docstring.

## Tests

Every test the spec names was added. I saw each one fail for the expected reason before its code went in. I also added:
- `test_the_machine_records_names_stay_pinned`
- `test_no_machine_wait_reads_as_none`
- `test_the_machine_lines_are_built_as_text`
- `test_a_wait_row_written_mid_rebase_is_staged`

I updated these existing tests to the extended contract:
- **Folder unchanged after a failed wait:** the two `test_machine.py` tests now allow the one wait row R10 requires.
- **`machine_slots` stand-ins:** they now accept the new keywords.
- **Pinned cause tuples, splits and `idle_waits()` keys:** in `test_metrics.py` and `test_modules.py`, extended with the new causes.
- **`gateQueue` regexes:** in `test_board.py`, matched to the new `gateQueue(q, m)` signature.
- **Close's exact field sets:** in `test_archive.py`, now including the machine's fields at 0.

Runs by name: 174 passed (machine, gate queue); 651 passed (metrics, modules, archive, feature map, hand gate); 12 passed and 1 skipped (board and browser, with Chromium absent); 31 passed (retro, selected by keyword). An earlier full run of `test_board.py` also passed (423 passed, 54 skipped) apart from the two `gateQueue` regex tests, which pass now.

## Changes to `plan.md`
The files list now names the existing tests I updated, and R15 names its second test.

## In `notes.md`
- The hand gate still takes no hold and writes no cause.
- `MACHINE_READING` is written on every memory read, as R5 asks; it could be throttled if that ever shows as load.
- Wait rows keep seconds per cause, not spans; close lays a row out as the slots' wait first, then memory's.

## Decisions
- DECISION: [default] Leave the hand gate (`_hand_slot()`) without a hold or a cause, as the spec's Design says. The strip's slot count leaves its slots out, and its wait reads `cause unknown`. Going ahead unless told otherwise.
  - OPTION: leave it — no new copies in core; the strip undercounts while a hand gate runs
  - OPTION: give it a hold and a cause — the strip counts every slot; adds two pinned copies to `sdlc.py`
  - WHY: the spec's Design leaves `_hand_slot()` as it is
- DECISION: [default] Close writes `wait_pool`/`wait_memory` and `idle_pool`/`idle_memory` on every split from now on, as 0 when the branch has no rows. Older `Close` lines have no such fields, and the retro shares each new cause over the lines that carry it. Going ahead unless told otherwise.
  - OPTION: always write them — a change that never waited counts as 0 in the shares, not as unknown
  - OPTION: write them only when the rows file exists — a no-wait change and an older change look alike, which biases the shares upward
  - WHY: "Close writes all of them or none"; it also keeps the shares honest
- DECISION: [default] The machine park's line keeps `; ` before `retry`, not the spec's `, `, so `status` still splits it into two lines. Going ahead unless told otherwise.
  - OPTION: `; ` — status prints it as it does any park
  - OPTION: `, ` — matches the spec's wording exactly; `status` prints it as one line plus an empty one
  - WHY: `status` splits every park line at `; `

- PERSON: R8: look at the board while two factory builds contend for a small `[machine] slots`, and check the card line and the band (the spec's Verification), the maintainer

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 1 tests/test_machine.py tests/test_gate_queue.py
$ uv run --group dev pytest -q -n 1 tests/test_metrics.py tests/test_modules.py tests/test_archive.py tests/test_feature_map.py tests/test_hand_gate.py
$ uv run --group dev pytest -q tests/test_board.py tests/test_board_browser.py -k "gate_queue or strip_names or band_shows or reading_the_machine or waits_for_the_machine or machine_lines or park_on_the_machine or parked or render_key or writes_nothing or machine_wait_shows"
$ uv run --group dev pytest -q -n 1 tests/test_retro.py -k "machine or cause or split or pipeline"
$ uv run --group dev ruff check scripts plugins tests
$ uv run --group dev ruff format --check scripts plugins tests

I fixed both failures from the round-1 gate, and both test files now pass in full. The gate itself will run again on this fix; I didn't rerun the whole suite.

1. **`tests/test_land.py::test_every_module_cache_is_reset_or_named`** failed on `factory.py`'s new `_READING` dict. This test wants every module-level empty value either reset between in-process calls or named with a reason. `_read_memory()` empties `_READING` before every reading, so nothing in it carries over from one call to the next. I named it in `EXEMPT` in `tests/in_process.py` with that reason, rather than adding it to `RESET`.
2. **`tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses`** failed because three of my tests in `tests/test_machine.py` took `capfd` without using it. I dropped the argument from `test_each_heavy_step_records_its_wait`, `test_a_step_that_never_waited_records_nothing` and `test_an_expired_wait_is_recorded`.

Neither fix touches the change's code, and `plan.md` is unchanged. Ruff check and format are clean.

## Evidence

$ uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_suite_shape.py tests/test_machine.py -k "module_cache or fixture or records_its_wait or never_waited or expired_wait_is"
$ uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_suite_shape.py
$ uv run --group dev ruff check scripts plugins tests
$ uv run --group dev ruff format --check scripts plugins tests
