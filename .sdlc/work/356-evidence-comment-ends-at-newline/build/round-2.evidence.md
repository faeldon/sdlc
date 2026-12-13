# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7b55d3e4-99f9-44c7-a797-fef0b7fe5062
Task: rework

### Call 1

Command:
    sed -n 775,830p plugins/factory/scripts/evidence.py
Exit: 0
Output:
    def _expected_run(
        calls: list[dict], key: str, name: str | None = None
    ) -> tuple[dict | None, tuple[dict, int | None, bool] | None, bool]:
        """The record's latest run of citation `key` (255, 263): `(call, part, flip)`, `call` the last
        call run whole as `key` and `part` None, or `call` None and `part` the last call with `key` as
        a part, as `_part_run()` gives it, whichever ran later; a part whose exit the call doesn't
        tell never outranks a whole run, and is found only when no whole run is. A citation led by
        `NEGATED` expects the command after it to exit non-zero, so it matches a run of that command
        too, `flip` True when the run found is one. A bare `<path-to-clone>` in it may stand for
        change `name`'s own worktree too (`_cloned()`, 300)."""
        bare = key.removeprefix(NEGATED).strip() if key.startswith(NEGATED) else None
        keys = {k: False for k in _cloned(key, name)}
        keys.update({k: True for k in (_cloned(bare, name) if bare else [])})
        order = {id(call): i for i, call in enumerate(calls)}
        whole = None
        for call in reversed(calls):
            flip = keys.get(_command_key(call["command"]))
            if flip is not None:

### Call 2

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k comment_line 2>&1 | tail -5
Exit: 0
Output:
    tests/test_evidence_record.py:899: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_command_after_a_comment_line_counts_as_run
    1 failed, 68 deselected in 1.04s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k comment_line 2>&1 | tail -5
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 68 deselected in 2.44s

### Call 4

Command:
    grep -ln "evidence_problems\|_part_run\|evidence\.md" tests/*.py | tr '\n' ' '
Exit: 0
Output:
    tests/test_evidence_record.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_land.py tests/test_modules.py tests/test_records_ledger.py tests/test_round_tests.py

### Call 5

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_land.py tests/test_modules.py tests/test_records_ledger.py tests/test_round_tests.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 20%]
    ........................................................................ [ 30%]
    ........................................................................ [ 40%]
    ........................................................................ [ 50%]
    ........................................................................ [ 61%]
    ........................................................................ [ 71%]
    ........................................................................ [ 81%]
    ........................................................................ [ 91%]
    ...........................................................              [100%]
    707 passed in 241.32s (0:04:01)

### Call 6

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 0
Output:
    All checks passed!

### Call 7

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 0
Output:
    2 files already formatted

