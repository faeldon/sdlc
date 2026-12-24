---
id: 559
slug: builder-check-counts-as-round-gate
kind: plan
created: 2026-12-24
updated: 2026-12-24
---

# 559 — A builder's green whole check counts as its round's gate · plan

> Written by the builder after reading the code; kept in step with what was built.

## Files to change

- `scripts/run_records.py`: `FROM_CHECK_RE`, the one pattern of the `From: check` line;
  `read_gate_attempts()` gives `source`; `pipeline_counts()` passes it on; the ledger's comment
  names its row kinds.
- `plugins/factory/scripts/factory.py`:
  - `cmd_check()` reads the tree, the untracked count and `_landing_hashes()` in its slot, and
    appends the check's row (`_record_check()`, `_append_ledger()`). A file that goes away as the
    tree is read leaves no tree, which never counts, and never costs the caller the exit code.
  - `_gate_step()`'s writing of an attempt moves into `_add_attempt()`, which `gate` and the new
    `take_check()` both call; its untracked count into `_untracked_count()`, which `check` shares.
  - `newest_check()` reads the ledger for the newest check row and whether a round gate was vouched
    since; `_check_stale()` says why a row can't be taken; `take_check()` writes the attempt;
    `cmd_snapshot()` calls it after writing the snapshot.
  - `read_gate_file()` gives `source`; the docstrings and `check`'s description.
- `scripts/retro.py`: `from_check` in the round gates' figures and the report's round-gate line.
- `plugins/factory/agents/builder.md`, `plugins/factory/README.md`, `docs/REFERENCE.md`.
- `tests/test_factory_gate.py`, `tests/test_patch_round.py`, `tests/test_train.py`,
  `tests/test_modules.py`, `tests/test_retro.py`.
- `.sdlc/work/559-builder-check-counts-as-round-gate/checks.md` (new).

Reused, not derived again: `worktree_tree()`, `_landing_hashes()`, `landing.untracked_outside()`,
`_base_check()`, `build_round()`, `build_hash()`, `_unvouched_refusal()`, `_vouch()`,
`_append_ledger()`, `parking.drop_gate_park()`, `python_found()`.

Not touched: `landing.py`, `train.py`, `closing.py`, `run_state.py`, slot accounting.

## Work order

1. **The attempt's shape, read.** `source` in both readers, the pattern in `run_records.py` (R16),
   and `idle_waits()` shown to add nothing (R17's half in `test_modules.py`).
2. **The row.** `cmd_check()` records what it ran (R1, R2's verdicts, R3).
3. **Taking it.** `_add_attempt()` out of `_gate_step()`, then `take_check()` in `cmd_snapshot()`
   (R4 to R13), its guards one at a time, and the rounds it leaves alone (R14, R15).
4. **The figures.** `from_check` in the retrospective (R17).
5. **The words.** The builder's prompt, the docs, the docstrings, and `checks.md` (R18).

## Tests

In `tests/test_factory_gate.py` unless named.

- R1: `test_a_check_records_what_it_ran_in_the_ledger`
- R2: `test_only_a_pass_by_the_gates_rule_counts`
- R3: `test_check_runs_the_base_branchs_command_and_exits_with_its_code` (unchanged),
  `test_a_check_whose_row_cant_be_written_says_so_and_counts_for_nothing`, and the folder compare
  in R4's test
- R4, R5: `test_a_green_check_is_taken_as_the_rounds_gate`
- R6: `test_a_check_is_never_added_to_a_record_the_script_didnt_write`
- R7: `test_an_edit_after_the_check_voids_it`, `test_what_the_script_writes_since_leaves_it_good`
- R8: `test_a_file_staged_since_the_check_voids_it`
- R9: `test_only_the_newest_run_counts`, `test_a_check_is_taken_once`,
  `test_a_check_after_a_red_gate_is_the_next_attempt`
- R10: `test_a_check_of_another_command_is_not_taken`
- R11: `test_a_whole_check_satisfies_a_round_check_round`
- R12: `test_a_report_that_claims_a_check_counts_for_nothing`
- R13: asserted across R4, R7 and `test_snapshot_says_nothing_of_a_gate_with_no_check`
- R14: `test_a_landing_gate_and_a_reviewed_round_take_no_check`; `tests/test_patch_round.py`,
  `test_a_patch_gate_runs_after_a_green_check`
- R15: `tests/test_train.py`, `test_a_train_of_one_reuses_a_round_gate_taken_from_a_check`
- R16: `tests/test_modules.py`, `test_both_gate_readers_read_the_command_and_tail_alike`
- R17: `tests/test_retro.py`, `test_a_gate_from_a_check_is_told_apart`; `tests/test_modules.py`,
  `test_a_gate_from_a_check_adds_no_idle_time`
- R18: `checks.md`, *The docs say a check can stand for the round's gate*

## Rollback

`git revert` covers the code. What it leaves: check rows in `sdlc-factory-records.jsonl` in the git
common dir, which vouch for nothing and which every other reader skips, and `From: check` attempts
in changes already landed, which the older readers read as a PASS with no seconds. Neither needs
undoing.
