All four faults and the nit are fixed. Every new test went red on today's code and is green now. The last full run of `factory.py check 741` was green, with no code edited after it; the first two runs were red and are covered under Evidence.

## Slices built

1. **Resolve: deleting a conflicted file** (2026-12-30-63). `resolve --continue` used to stop with a file-not-found traceback; it now checks only the conflicted files still on disk for conflict markers. For a file that is gone, it reads the file's index stages. If both sides kept the file, it refuses, names it, and says to write the file again with the answer or run `resolve --abort`. Otherwise it stages the deletion, and the file is still named in `conflicts.md`. New helper: `_unmerged_stages()`. `skills/ship/conflict.md` gains a line saying deletion is an answer when one side deleted the file.
2. **The docs review keeps the base branch's lists** (2026-12-30-65). `_context_report()` now takes the base branch's `[docs] context` and `reviewed`, then adds the checkout's, base first, each once. It gains the `reviewed` field. With no base branch it uses the checkout's lists alone. `_docs_list_at()` now runs on a new `_docs_lists_at()`. `skills/ship/docs.md` hands the reviewer `preflight`'s `reviewed` instead of reading `docs.reviewed` from `config`. I updated the matching lines in `skills/ship/SKILL.md`, `docs/REFERENCE.md` and `cmd_context()`'s docstring.
3. **A file the board can't open** (2026-12-30-66). A new `_card_text()` in `run_records.py` is used for each review, `verified.md`, `decision.md` and the ledger. A file that won't open becomes a `<file> couldn't be read: <why>` problem on its own card, and the rest of the card is still read. `_entry()` now also calls `card_reading()` through its usual guard, with a new `empty_card_reading()` as the fallback, for anything else (for example an unreadable `runs/costs.jsonl`).
4. **The gate tick** (2026-12-30-67). The new `_gate_as_recorded()` in `board.py` wraps the build track. A gate step that would show as done stays done only when `run_records.gate_of()`, which reads that round's own gate record, returns a vouched `PASS`. Otherwise it shows as an earlier round's row does: `gate –` or `gate FAIL`. `gate_of()` is new so that only `run_records.py` names the record's path, which a test requires. `_progress()` itself is unchanged, because the lifecycle table names it.
5. **Nit 2026-12-30-68.** `_task_names()` now reads only the Makefile and justfile names the folder actually holds, so a case-insensitive disk no longer lists their tasks twice.

## How each change was shown to fail

- **Resolve, both sides kept the file:** I flipped the stage check (`<=` to `>`). `test_a_conflicted_file_both_sides_kept_is_never_resolved_by_deleting_it` failed on `'clean' == 'refused'`.
- **Resolve, one side deleted it:** I replaced the `git rm --cached` line with `pass`. Both `[base]` and `[change]` cases of `test_a_conflicted_file_one_side_deleted_resolves_by_deleting_it` failed on `'conflict' == 'clean'`.
- **Docs lists:** I set the base branch's lists to empty. Both cases of `test_ship_s_docs_review_keeps_the_base_branch_s_lists` failed on their list assertions.
- **Board, unopenable file:** I dropped the file name from the problem line. `test_a_file_the_board_can_t_open_is_named_on_its_own_card` failed on its `problems` assertion. Before the fix, all six cases raised out of `board.state`.
- **Board, the `_entry` guard:** `test_a_run_record_the_card_reading_misses_still_leaves_every_card` raised `PermissionError` before the guard. It's an exception rather than a failed assertion, but a whole board going down is the bug itself.
- **Gate tick:** I changed `verdict != "PASS"` to `verdict == "FAIL"`. Four cases of `test_the_gate_of_the_round_under_way_is_ticked_only_on_its_vouched_pass` went red (no record and unvouched, with and without a review).
- **Task files:** I reverted the justfile check to `is_file()`. `test_each_task_file_is_read_once_under_the_name_the_folder_holds` failed on its list comparison.

Each break was put back with Edit and its test rerun green.

## Existing tests I changed

The new gate rule meant 17 existing board tests had a run past its gate with no gate record. `_run_at()` now writes a vouched `PASS` gate record for its round, which a real run past its gate has; `gate=False` leaves it out. A few tests now pass round 1 instead of `None`, or write their own vouched record (`003` round 2, `029` round 2, plus a `build/round-1.md` in two tests).

## Notes

There's no `plan.md`, and nothing left in `notes.md`.

- DECISION: [default: spec] The board's gate rule also applies to a finished track (a decision at `test`, or `handback`). With no round known, or no vouched `PASS` for the last round, its gate shows `gate –` rather than a tick. Going ahead with this unless told otherwise.
  - OPTION: apply it to every build track — the tick is never shown without its record; a finished run with a missing record shows `gate –`
  - OPTION: only the round under way — finished tracks stay all done; a finished run with no gate record still shows a green tick
  - WHY: the intent says an unvouched gate never reads green, and a finished run's last round passed its gate, so a vouched record should be there.
- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_resolve.py`: 7 passed.
- `tests/test_preflight.py tests/test_pull_review.py tests/test_config_resolution.py`: 308 passed.
- `pytest -n 8 tests/test_board.py`: 696 passed, 87 skipped.
- `tests/test_modules.py tests/test_board.py`: 925 passed, 87 skipped.
- `tests/test_readiness.py`: 43 passed.
- `ruff check scripts tests`: all checks passed. `ruff format --check`: 244 files already formatted.
- **`factory.py check 741`, run three times:**
  - First run: red. A docstring line in `sdlc.py` was too long (E501), and `test_no_factory_record_is_named_outside_its_reader` failed because `board.py` named the gate record's path. Fixed by wrapping the line and adding `run_records.gate_of()`.
  - Second run: red on `test_no_test_takes_a_fixture_it_never_uses`, an unused `capsys` argument, which I dropped.
  - Third run: green, ending `✔ Validation passed`.
- **Docs search:** `git grep` for `` `stale` `` across `README.md`, `docs/`, `skills/` and the factory README found no doc restating the `context` part's fields, so only `cmd_context()`'s docstring needed `reviewed` added.
