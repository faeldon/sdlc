I've built all four parts of 752 and left them uncommitted. The full gate (`factory.py check 752`) passed on the finished code, except for one shortfall in the cost-parser part, which I explain below.

**Slice 1: a stopped round now records a snapshot, and the landing reads it**
- `_record_patch_end()` in `patch_round.py` now writes `build/patch-<k>.snapshot` on a stop as well as on a done, using `_landing_hashes()`, vouched and written before the stop record. A person's stop and a train's stop (`stop_train_round()`) both go through it. With no base branch, or a file that can't be read (`_stop_hashes()`), the stop record is written alone. A git call that fails just lists fewer paths, which the landing then refuses.
- `_patch_wrote()` in `landing.py` no longer takes "the round didn't finish" to mean "the round wrote it". A round wrote a path only if its ask record doesn't list it and either:
  - its vouched snapshot names it (a done or stopped round), or
  - the `ASIDE-TREE:` in its vouched aside record holds it (a round set aside).
- With neither record, the round wrote nothing. `_patch_strays()` no longer takes `done_patches()`. `patch_snapshot()` and the other readers still start from `done_patches()`, so the stop snapshot is read in this one place only.
- In `plugins/factory/README.md`, the `stop` row and the record list now mention the stop's snapshot.

**Slice 2: costs.** `run_records.parse_costs(bytes)` returns the rows, the usd, the split by role and by model, the run count and the unknown count. `run_records.cost()` adds only the time (`duration_ms`), and `factory.costs_of()` adds only the tokens.

**Slice 3: comment order.** `register_github._comment_order()` orders by creation time, then id, with a comment that has no id last among comments of the same time. `view()`, `_newest()` and also `_posted()`, a third copy I found, all use it. `test_stopped_notes_are_posted_over_older_ones` now dates its older comment older (`2026-10-26`).

**Slice 4: docstring.** `issue()` in the GitHub tracker now names its three readers: `filed()` (585), `_shown()` (737) and `_post_once()` (737).

**Tests added** (all failed on today's code before the fix)
- `tests/test_land.py`:
  - `test_a_file_added_after_a_round_ended_unfinished_is_refused[stop|train-stop|aside]`: before the fix, the landing committed the scratch file.
  - `test_a_stopped_round_with_no_snapshot_wrote_nothing`.
  - `test_a_stopped_rounds_snapshot_makes_it_no_done_round[stop|train-stop]`.
  - `test_a_stop_with_no_base_branch_is_recorded_alone`.
  - `test_a_file_an_earlier_patch_round_wrote_lands` gained `train-stop` and `aside` cases. The `aside` case puts the removed file back by hand.
  - The `_round` helper can now end a round as a train's stop or a set-aside, through the real `stop_train_round()` and `train._set_aside()`.
- `tests/test_board.py::test_the_costs_file_is_parsed_in_one_place`: checks the parser's figures, then swaps in a fake `parse_costs` on both module copies to show both callers build on it.
- `tests/test_register_github.py::test_newest_and_view_order_comments_alike`.

**Prove it can fail** (each broken with Edit, run by name, red on an assertion, then restored and green)
- Stop snapshot: commenting out the snapshot write made the refused tests (stop, train-stop), the no-done-round tests and the stop/train-stop lands tests fail.
- Set-aside tree: flipping `if tree is None` to `is not None` made `test_a_file_an_earlier_patch_round_wrote_lands[aside]` fail with `made.txt` refused.
- Cost parser: returning `rows[1:]` made `test_the_costs_file_is_parsed_in_one_place` fail (`['s-1','s-2'] != ['s-1','s-1','s-2']`).
- Comment order: putting id before creation time made `test_newest_and_view_order_comments_alike` fail (`[8, 9, None] != [9, None, 8]`).
- The docstring outcome is prose, read in review. It needs no broken run.

`notes.md`:
- [ ] `factory.cost_rows()` still reads `costs.jsonl` itself and keeps rows with no `session`, which `purpose_of()` may count. Folding it in would change that count, so I left it.

- FINDING: The Outcome's "`runs/costs.jsonl` is parsed in one place" isn't fully met. The board's and the factory's cost totals share `parse_costs()`, but `factory.cost_rows()` (rows for `purpose_of()`) still parses the file separately. It is in `notes.md`.
- DECISION: [default: spec] Put a comment with no id last among comments of the same creation time, not last overall? Going ahead with last among its time unless told otherwise.
  - OPTION: last among its time — keeps `view()`'s time-first order; only ties move
  - OPTION: last overall — what `_newest()` did before; moves `view()`'s order for an id-less comment much further
  - WHY: the intent's order is creation time first, and only GitHub's tie between equal times needs the id

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_land.py -k "earlier_patch_round or added_after or no_snapshot_wrote or makes_it_no_done or stray_there"`: 6 failed / 5 passed before the fix (stray committed, snapshot missing), 11 passed after it. With each break in place, the named tests went red on assertions as listed above.
- `uv run --group dev pytest -q tests/test_land.py -k no_base_branch_is_recorded`: 1 passed.
- `uv run --group dev pytest -q tests/test_board.py -k cost`: 4 passed, after an `AttributeError` red before `parse_costs` existed.
- `uv run --group dev pytest -q tests/test_register_github.py`: 146 passed, 1 failed. The failure was `test_stopped_notes_are_posted_over_older_ones`, on the dates the intent predicted. After the date fix, the three ordering and notes tests passed.
- Wider run, `pytest -n 8` over the test_land, board, patch_round, patch_lifecycle, train_marshal, modules, factory_agent, factory_stop and retro files: 1837 passed, 1 failed. The failure was `test_no_record_reader_is_defined_twice`, a name clash with `factory.cost_rows`; I renamed mine to `parse_costs`, and the targeted rerun gave 10 passed.
- `uv run --group dev ruff check` and `ruff format --check`: clean.
- `factory.py check 752`: the remote gate first went red on one E501 in `tests/test_board.py`, which I fixed. The rerun ended `✔ Validation passed`, and a further call said the code had already passed a check.
- Docs search: `git grep -n "leaves no snapshot\|no snapshot of its files\|ask record alone\|ordered by comment id\|Newest by comment id"` over the README, `docs/`, the factory README and the scripts found nothing more to bring in line.
