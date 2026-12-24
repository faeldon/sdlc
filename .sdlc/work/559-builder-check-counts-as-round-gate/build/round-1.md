All five slices of 559 are built. A green `factory.py check` with nothing edited after it is now taken as the round's gate, with no second run. I didn't run the whole suite, so the round's gate will be its first full run on this build.

**Slices built**
1. **Reading the attempt:** both gate readers give `source`, and the `From: check` pattern lives in `run_records.py` alone.
2. **The ledger row:** once its command ends, `check` appends one row with its verdict by the gate's rule and the tree it ran on. Output and exit code are unchanged.
3. **Taking it:** `snapshot` turns a green row into the round's vouched attempt, or prints why it didn't. `gate` and this path now write attempts through one helper, `_add_attempt()`.
4. **Figures:** the retrospective's round gates gain `from_check`.
5. **Words:** the builder's prompt, the factory README, `docs/REFERENCE.md`, the docstrings and a new `checks.md`.

`landing.py`, `train.py`, `closing.py` and `run_state.py` are untouched.

**What I broke, and the test that went red**

Each break failed on its assertion, and the diff's hash was the same before and after.
- **R1:** no row written: `test_a_check_records_what_it_ran_in_the_ledger`.
- **R2:** exit code ignored, then tree change ignored: `test_only_a_pass_by_the_gates_rule_counts`. The timeout case is tested but had no break of its own.
- **R3:** stderr line reworded: `test_a_check_whose_row_cant_be_written_says_so_and_counts_for_nothing`. Exit code forced to 0: `test_check_runs_the_base_branchs_command_and_exits_with_its_code`.
- **R4, R13:** `snapshot` never takes the check: `test_a_green_check_is_taken_as_the_rounds_gate`.
- **R5:** `Seconds:` written instead of `From:`: same test.
- **R6:** ledger vouching skipped: same test. Hand-written record accepted: `test_a_check_is_never_added_to_a_record_the_script_didnt_write`.
- **R7:** differences ignored, then the change's whole folder exempted: `test_an_edit_after_the_check_voids_it`. `runs/`, then `decisions.md`, no longer exempt: `test_what_the_script_writes_since_leaves_it_good`.
- **R8:** untracked count not compared: `test_a_file_staged_since_the_check_voids_it`.
- **R9:** older row preferred, then later gates ignored: `test_only_the_newest_run_counts` and `test_a_check_is_taken_once`.
- **R10:** command not compared: `test_a_check_of_another_command_is_not_taken`.
- **R11:** compared with `round_check` instead: `test_a_whole_check_satisfies_a_round_check_round`.
- **R12:** the report's words believed: `test_a_report_that_claims_a_check_counts_for_nothing`.
- **R14:** review guard, then newest-round guard, removed: `test_a_landing_gate_and_a_reviewed_round_take_no_check`. Patch gate skipped after a check: `test_a_patch_gate_runs_after_a_green_check`.
- **R15:** `Worktree:` line left out: `test_a_train_of_one_reuses_a_round_gate_taken_from_a_check`.
- **R16:** core reader ignores the line: `test_both_gate_readers_read_the_command_and_tail_alike`.
- **R17:** count forced to 0: `test_a_gate_from_a_check_is_told_apart`. The check's time counted as the gate's: `test_a_gate_from_a_check_adds_no_idle_time`.
- **R18:** proved by its `checks.md` section, so it had no broken run.

**Tests run**
- **The spec's six suites:** 1300 passed, 1 skipped.
- **Fifteen other suites** that read the factory, ledger, prompts or docs: 3237 passed, 87 skipped.
- **The files and tests that carry the requirements,** rerun by name at the end: 342 passed.

**`plan.md`** now has the final helper names and the added tests. I left nothing in `notes.md`.

- FINDING: An attempt taken from a check holds no test output, since `check` prints to the session that ran it, as the spec chose. `agents/reviewer-test.md` still tells the test reviewer to read the gate's record for its test count, which such a record doesn't have. The record says where the output went, but a reviewer may ask about it.

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_gate.py tests/test_patch_round.py::test_a_patch_gate_runs_after_a_green_check tests/test_train.py::test_a_train_of_one_reuses_a_round_gate_taken_from_a_check tests/test_retro.py::test_a_gate_from_a_check_is_told_apart tests/test_modules.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 559
$ ! git grep -nE "records nothing|recording nothing" -- plugins/factory/README.md plugins/factory/scripts/factory.py plugins/factory/agents
$ git grep -n "factory.py check" -- docs README.md AGENTS.md plugins/factory && git status --short && git log --oneline -1
```

The red gate is fixed. It had one failure, `test_each_command_sits_beside_its_handler[factory]`: each command's `cli_*` function must come right after its `cmd_*`, and I had put `_record_check()` between `cmd_check()` and `cli_check()`.

**The fix:** `_record_check()` now sits above `cmd_check()` in `plugins/factory/scripts/factory.py`. Only its position changed, so the behaviour and the round's broken-run proofs stand. I missed this in the first report because `tests/test_registry.py` wasn't among the suites I ran by name.

**Tests run:** `tests/test_registry.py`, which holds the failed test, plus the gate and module tests: 356 passed. Lint, formatting and the acceptance check pass too. I didn't rerun the whole suite; the gate's rerun covers it.

**Delay:** the machine refused most of my commands this round, first for slots and then for memory held outside the factory. The gate's rerun may have to wait for the same reason.

`plan.md` and `notes.md` are unchanged, and I raised no decisions.

## Evidence

```
$ uv run --group dev pytest -q tests/test_registry.py tests/test_factory_gate.py tests/test_modules.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 559
```
