I built the change, left uncommitted. The full gate passed: 11,075 tests passed, 94 skipped, ruff clean, plugin validation passed. Nothing has been edited since that run.

The full gate ran twice. The first run went through the main checkout's `factory.py`, which doesn't have this change, so the skip couldn't apply and I ran it again by mistake. That second run is the green one with no edit after it.

## Slices built

1. **Each check row records the code it ran on.** `cmd_check()` takes `build_hash(root)` before anything runs and gives it to both rows as `build`: the local check's and `_remote_check()`'s, which gets a new `build` argument.
2. **A check skips code that already passed.** A new `_passed_already()` runs before the remote is weighed or any command runs. It skips in two cases:
   - the newest build round's gate has a current PASS on this code (`run_state._gate_state()`);
   - the newest check row is a PASS not yet spent on a round gate, whose `build` matches the code now, whose command is the current `check` (or `round_remote` for a round-scope row), and whose untracked count is unchanged.

   On either, `check` prints `<change>: this code already passed <what>; nothing ran` on stderr, exits 0 and writes no ledger row. A row without `build` never counts, so changes in flight behave as before.
3. **`_check_stale()` uses the round gate's rule.** A row with `build` stands while the code hash matches, so nothing in the change's folder voids it, `plan.md`, `notes.md` and `checks.md` included. When the hash differs, it still names the paths that changed (anything outside the folder), or says "the code changed since the check". A row without `build` keeps the old tree-diff rule. The untracked-count rule is kept for both.
4. **`cmd_open_seed()` vouches before it moves (nit 2026-12-28-21).** The session rows are vouched under the change before the `SEED_MOVES` loop. If that vouch fails, or the seed's copy wasn't vouched, `runs/session-start.jsonl` stays in the seed folder and the change starts with no rows.

## Tests added and changed

- `test_factory_gate.py`, new:
  - `test_a_check_on_code_whose_round_gate_passed_runs_nothing`
  - `test_a_check_on_code_a_green_check_passed_runs_nothing`
  - `test_a_check_runs_again_on_what_never_passed`, four cases: red, edit, command, staged
  - `test_a_check_row_without_its_code_is_read_as_before`
- `test_factory_gate.py`, changed:
  - The ledger-row test expects `build`, and gives the green and red rows different code.
  - The remote check test checks the row's `build`.
  - The `plan.md`, `notes.md` and `checks.md` cases moved out of `test_an_edit_after_the_check_voids_it` into `test_what_the_script_writes_since_leaves_it_good`.
- `test_factory_seed.py`: new `test_open_seed_carries_no_session_rows_it_couldnt_vouch`. `test_seed_spend_is_counted_in_the_change` now checks the carried file is `vouched()` under the change.
- **Tests that ran a check twice on unchanged code and expected two runs** now edit `README.md` in between: `test_only_the_newest_run_counts[red check]` (the edit is undone before the snapshot, so the tree is the same), `test_check_runs_here_by_the_rule`, `test_gate_and_check_say_the_remote_warning`, and in `test_machine.py` `test_a_check_inside_an_agent_starts_past_a_gate_that_cannot` and `test_a_second_wait_adds_a_row_and_keeps_the_first`.

## Proved it can fail

Each break was made with Edit, the named test went red on its assertion, then the code was put back with Edit and the test passed again.

- **Gate PASS skip:** compared `gate["current"]` to `"XPASS"`. `test_a_check_on_code_whose_round_gate_passed_runs_nothing` failed: stderr was empty.
- **Unspent check skip:** turned `row.get("build") != build` into `==`. Three tests failed: `…a_green_check_passed_runs_nothing` (no reason on stderr), `…runs_again…[edit]` (ran 1 time, expected 2) and `…without_its_code_is_read_as_before` (1 run, expected 2).
- **A red check never counts as passed:** removed the PASS test. `…runs_again_on_what_never_passed[red]` failed: exit 0, expected 1.
- **A file staged since makes it run:** replaced the untracked comparison with `== -1`. `…runs_again…[staged]` failed: ran 1 time, expected 2.
- **Folder edits leave a check good:** forced the tree-diff branch with `if True:`. `test_what_the_script_writes_since_leaves_it_good` and `…a_green_check_passed_runs_nothing` failed (`taken` was False).
- **The row records its code:** set the local row's `build` to None, and `test_a_check_records_what_it_ran_in_the_ledger` failed. Did the same to the remote row, and `test_a_check_runs_round_remote_first_and_is_taken_as_a_round_gate` failed.
- **Seed carry:** made the skip check `carried is None`. `test_open_seed_carries_no_session_rows_it_couldnt_vouch` failed: the file was in the change.

## The lists your docs restate

I searched with `git grep` for the voiding rule, for "nothing edited since" and for the row's fields, and updated each place that states them:
- `builder.md`: the paragraph that said the three notes files void a check, and the "nothing edited since" line under *A red gate*
- the factory `README.md`: the take-check rules and the `check` bullet
- `docs/REFERENCE.md`: the green-check sentence
- the ledger-row comment and the `cmd_check` docstring in `factory.py`

No plan.md or notes.md was written.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q -n 4 tests/test_factory_gate.py -k "check or remote"`: 122 passed.
- `uv run --group dev pytest -q -n 4` on the gate, seed, agent, hand-gate, patch-round, gate-queue, park, machine and sweep test files: 1512 passed, 2 failed in `test_machine.py`. Both ran a check twice on unchanged code; after adding an edit between the checks, those two passed.
- `uv run --group dev ruff check . -q` and `ruff format --check -q .`: clean.
- Each break above was run by test name.
- `uv run --quiet --script …/factory.py check 656`, the main checkout's script: ran twice, the first through the remote. The second ran locally: 11075 passed, 94 skipped, "All checks passed!", 518 files already formatted, "✔ Validation passed", exit 0.
