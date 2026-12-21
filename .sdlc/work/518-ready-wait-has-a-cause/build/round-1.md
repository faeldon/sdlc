I've built all of 518's requirements (R1–R10). The work is uncommitted, `HEAD` hasn't moved, and I didn't touch the register. The touched test files pass (1255 tests), ruff is clean and the acceptance check passes. One earlier full run of the gate failed on one test, which I fixed afterwards; I didn't rerun the whole gate, so the script's gate will be the first full run of the finished build.

## Slices built

1. **The split** (`scripts/metrics.py`). `READY_CAUSES` now has `depends` and `handed` before `rest`, and a new `READY_LATE = ("depends", "handed")` names them. `ready_split()` claims those two only after `gate` and `slot` are capped, and only on instants no older cause already holds. A late cause the caller doesn't pass is left out of the split, never written as 0. `lead_trailer()` needed no change: it already skips a cause the split doesn't hold.
2. **The mark.** `factory.py stage <NNN> test` now appends `{"mark": "handback", "at": <stamp>}` to the change's `runs/ready-waits.jsonl` each time it hands a change back. A new reader, `run_records.handbacks()`, reads those rows; the existing reader of that file already skipped them.
3. **Close reads it** (`scripts/closing.py`).
   - `depends` runs from ready until each `depends_on:` change's `Close` commit, or the landing if that's earlier.
   - `handed` runs from the later of ready and the latest handback mark at or before the landing, to the landing.
   - If reading either raises, both are dropped and the message goes into close's errors as `lead: <type>: <message>`. The line is still written, never `lead=failed`.
4. **The retrospective** (`scripts/retro.py`). The report names the two causes "a change it depends on" and "handed back, no landing started". The set of fields that marks a line as split stays the same five.
5. **The docs.** `docs/REFERENCE.md` *Metrics*, the trailer contract in `metrics.py`'s docstring, the factory README's file list and its *What sdlc reads and writes of the factory's* section now describe both fields and the handback row. The new `checks.md` check, *The handback mark is documented*, passes.

## Tests, and proof each can fail

The new tests are the ones the spec names: three in `tests/test_metrics.py` for R1–R3, plus one there for R5; one in `tests/test_factory_loop.py` for R4; three in `tests/test_archive.py` for R6–R8; and one in `tests/test_retro.py` for R9. For each, I broke the code with one edit, watched the test fail on its assertion, put the code back and saw it pass:

- **R1:** I let the late claim ignore the instants the older causes had taken, and `test_late_causes_take_only_from_the_rest` failed. I also moved the late claim ahead of `gate` and `slot`, and it failed on the case where the gate fills the window.
- **R2:** I kept both late causes whether they were passed or not, and `test_a_late_cause_not_given_is_left_out` failed.
- **R3:** I put `depends` and `handed` before `gate` in the tuple, and `test_the_trailer_adds_the_late_causes_before_the_rest` failed. I first rewrote that test to spell the field order out, because comparing against the tuple itself couldn't catch a reorder.
- **R4:** I stopped writing the row, and `test_handback_marks_its_time` failed.
- **R5:** I dropped the `mark == "handback"` check, and `test_handbacks_read_only_their_rows` failed.
- **R6:** I used the earliest mark instead of the latest, and `test_close_times_a_handed_back_wait` failed on the restart case.
- **R7:** I counted a dependency's wait all the way to the landing, and `test_close_times_a_dependency_wait` failed.
- **R8:** I narrowed the `except` to `KeyError`, and `test_a_late_cause_that_cannot_be_read_is_left_out` failed with `lead=failed`.
- **R9:** I reworded the `handed` name, and `test_the_late_causes_share_over_their_own_lines` failed. Before the names existed it failed with the `KeyError` the spec predicts.
- **R10:** The two existing doc tests were red until the REFERENCE.md and docstring edits. The README part is proved by the `checks.md` check.

Existing tests I changed:
- The two tests that pin the old cause tuple now pin the new one.
- One sum now reads a missing late field as absent.
- The empty-window comparison now expects the older causes only.
- Beyond the one test the spec named, two more close tests gained `"wait_depends": 0`, because they pin every `wait_*` field.
- The new names are listed in `tests/test_modules.py` under 518.

## What departed from the first plan (`plan.md` is updated)

- **A function-length test.** The full run failed one test, `test_close_is_a_sequence_of_named_steps`, because my edit made `measure_change()` 101 lines against its limit of 100. I took the line back by creating the error list inside the call (`errors := []`). `tests/test_modules.py` and `tests/test_archive.py` passed again afterwards, and so did the later run of all five touched test files.
- **Where the base branch comes from.** `_lead_line()` takes the base branch as an optional `trunk`. Close passes its own config's `git.base`; if none is given, it reads the config. The dependency test covers both ways.
- **Small doc edits.** The help text of the `stage` command, and the docstrings of `retro.lead_view()` and `run_records.ready_waits()`, now mention the new causes and the row.

Nothing is left in `notes.md`. I raised no decisions.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q -n 4 --dist worksteal tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_factory_loop.py tests/test_modules.py
$ uv run --group dev pytest -q tests/test_archive.py::test_close_times_a_dependency_wait tests/test_archive.py::test_close_times_a_handed_back_wait tests/test_archive.py::test_a_late_cause_that_cannot_be_read_is_left_out tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait
$ uv run --quiet --script scripts/sdlc.py accept 518
$ git grep -n "wait_depends" -- docs/REFERENCE.md scripts/metrics.py
$ git grep -n "handback row" -- plugins/factory/README.md docs/REFERENCE.md
$ ! git grep -n "the six \`wait_\|seven \`wait_\|eight \`wait_" -- docs README.md plugins/factory/README.md
```
