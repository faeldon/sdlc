I took out the `dur()` change and its test as R1 directs. The board and `status` changes for the reading's age are built and pass their tests. The work is uncommitted in the worktree. I didn't run the whole suite; the gate runs it.

**Slices built**
1. **The strip's age and staleness** (`scripts/board.html`):
   - `machineLine(m, now)` gets the time the board served its state (`st.at`, which the state already carries), passed down through `gateQueue(q, m, now)` and `render()`. No change to `board.py` or `machine_use()` was needed.
   - The memory label ends with the reading's age: `mem ok · 3m ago`.
   - The new constant `MACHINE_STALE_SECONDS = 300` has a comment explaining it. Past it, the CPU label reads `cpu stale` and the memory label reads `mem stale · <age> ago`. Both are muted and in italics (a new `.stale` CSS rule), never in the `ok` style or the warning colour, and the CPU bar is left out. Hovering still gives the exact `read at …` time.
   - A fresh reading keeps today's words (`mem ok`, `mem pressure`, `mem –`).
2. **`status`'s `■ Machine` line** (`scripts/sdlc.py`): adds ` · 3m ago` after the `cpu` figure, using the existing `_ago()`. Nothing new is written or run.
3. **Docs**: one passage each in `plugins/factory/MACHINE.md` and `docs/REFERENCE.md` on the age and `stale`.

`dur()` is back exactly as it was, and its test is removed. This leaves out the intent's `dur()` outcome and its "Nits taken in: 2026-12-19-14" line. I didn't edit the intent, so that line still says the nit is taken in.

**Tests**
- `test_the_strip_says_its_reading_age_and_stale_past_the_bound`: at exactly 300 seconds the reading still shows normally, with its warning colour and bar. At 301 seconds and at 2 hours it reads stale: `stale` class, no bar, the `read at` hover kept. The CSS rule is checked too.
- Updated to expect the age:
  - `test_the_strip_says_cpu_only_when_read`
  - `test_the_strip_says_the_cpu_reading_beside_memory`
  - `test_status_says_the_cpu_reading_beside_the_slots`, which now writes a reading 185 seconds old and expects `· 3m ago`.
- Four tests that checked the old function signatures by regex now name `machineLine(m, now)` and `gateQueue(q, m, now)`.

**Runs**
- Last round, before the code, the new tests failed for the reasons expected (no age, no stale). That run is not cited below.
- Now: 14 passed in the named strip and status tests, which include the check that `MACHINE.md` quotes what the code prints.
- `test_board.py`, `test_gate_queue.py` and `test_feature_map.py` whole: 601 passed, 68 skipped.
- Ruff check and format are clean on the three changed Python files.

**`plan.md`** now leaves `dur()` alone (R1) and drops its slice and test. It also notes the test regexes updated for the new signatures. `notes.md` has nothing.

- BUILT: R1: `dur()` and nit 2026-12-19-14 left to 457; `dur()` is unchanged and its test removed.
- DECISION: [default] Stale after 5 minutes (`MACHINE_STALE_SECONDS = 300`)? Going ahead with 300 unless told otherwise.
  - OPTION: 300 s — what the Approach suggests; a reading taken at the start of a long gate reads stale before the gate ends, which is true of what it knows
  - OPTION: tie it to `MEMORY_POLL`/`SLOT_GRACE_POLL` — follows the factory's poll rate; the board can't import the factory's constants, so a copy would need a pin
  - WHY: the intent's Approach and Open questions point to about 5 minutes, and a reading is only taken while a step waits, so a short poll interval says nothing about how often a reading is taken
- DECISION: [default] Show the age once, on the memory label, and show a stale CPU label as `cpu stale` without its figure? Going ahead with that unless told otherwise.
  - OPTION: age on `mem` only; stale `cpu` drops the figure — the age isn't said twice; an hour-old load figure can't pass for a live one
  - OPTION: age on both labels, as the Approach says — repeats ` · 3m ago` twice on one line
  - WHY: the Outcome's example is `mem ok · 3m ago`, and both labels come from the same reading taken at the same time

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_strip_says_its_reading_age_and_stale_past_the_bound tests/test_board.py::test_the_strip_says_cpu_only_when_read tests/test_board.py::test_the_machine_lines_are_built_as_text tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory tests/test_board.py::test_the_board_strip_names_each_kind tests/test_gate_queue.py::test_status_says_the_cpu_reading_beside_the_slots tests/test_gate_queue.py::test_the_board_counts_holds_by_admission tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_board.py tests/test_gate_queue.py tests/test_feature_map.py
$ uv run --group dev ruff check scripts/sdlc.py tests/test_board.py tests/test_gate_queue.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_board.py tests/test_gate_queue.py
```

I removed the "Nits taken in: 2026-12-19-14." line from the intent's Approach, as R2 directs. Nothing else changed this round, and the 14 named strip and status tests still pass.

Two older mentions of the `dur()` work are still in `intent.md`; I left them because R2 names only the Approach line. Say if you want them out too:
- The Problem section still names nit 2026-12-19-14 when it describes `dur()`'s flaw.
- The Outcome and the rest of the Approach still describe the `dur()` change and its tests. R1 already took that work out of this change.

The build itself is the same as last round:
- **Board strip:** the memory label shows the reading's age (`mem ok · 3m ago`). Past `MACHINE_STALE_SECONDS = 300` both labels read `stale`, muted, with no CPU bar.
- **`status`:** the `■ Machine` line adds the same age after its `cpu` figure.
- **`dur()`:** unchanged, per R1.

`plan.md` needs no change this round, and `notes.md` has nothing. The two `[default]` decisions raised last round (the 5-minute bound, and showing the age once with no figure on a stale CPU label) are still open.

- BUILT: R2: the "Nits taken in: 2026-12-19-14." line is removed from `intent.md`'s Approach; 457 takes that nit.
- BUILT: R1: `dur()` and nit 2026-12-19-14 left to 457; `dur()` is unchanged and its test removed.

- UNTESTABLE: none

## Evidence

```
$ ! grep -n "Nits taken in" .sdlc/work/459-machine-reading-says-its-age/intent.md
$ uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_strip_says_its_reading_age_and_stale_past_the_bound tests/test_board.py::test_the_strip_says_cpu_only_when_read tests/test_board.py::test_the_machine_lines_are_built_as_text tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory tests/test_board.py::test_the_board_strip_names_each_kind tests/test_gate_queue.py::test_status_says_the_cpu_reading_beside_the_slots tests/test_gate_queue.py::test_the_board_counts_holds_by_admission tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_board.py tests/test_gate_queue.py tests/test_feature_map.py
$ uv run --group dev ruff check scripts/sdlc.py tests/test_board.py tests/test_gate_queue.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_board.py tests/test_gate_queue.py
```
