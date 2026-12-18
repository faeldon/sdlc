# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 07c9c697-fc99-4513-b9df-0a5d6984d063
Task: land-review

### Call 1

Command:
    git diff 83c769bd9665245ddca511da730103820af036d4...HEAD --stat; ls .sdlc/work/442-*/build/ | tail -20
Exit: 0
Output:
     scripts/factory_records.py                         |  63 +-
     scripts/retro.py                                   |  26 +
     tests/test_factory_decisions.py                    | 265 ++++++++
     tests/test_modules.py                              |  17 +
     tests/test_retro.py                                | 165 ++++-
     tests/test_supervisor.py                           |  18 +
     60 files changed, 2789 insertions(+), 22 deletions(-)
    land-1.gate.md
    land-2.ask.md
    land-2.evidence.md
    land-2.fixed
    land-2.gate.md
    land-2.md
    land-2.untracked
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    grep -n "test_a_reason_changes_no_stop_hold_or_signal" -r tests | head
Exit: 0
Output:
    tests/test_factory_decisions.py:622:def test_a_reason_changes_no_stop_hold_or_signal(tmp_path, capsys, monkeypatch) -> None:

### Call 3

Command:
    sed -n 600,700p tests/test_factory_decisions.py; cat .sdlc/work/442-*/build/land-2.md
Exit: 0
Output:
        _run(capsys, factory.cmd_decisions, root, "008")
        path = root / ".sdlc" / "work" / NAME / "decisions.md"
        path.write_text(path.read_text().replace("- [ ] D4", "- [x] D4").replace(
            "draft id?", "draft id? → decided: no"))  # fmt: skip
        target = {"blocking": "D1", "decided": "D4", "superseded": "D2", "unknown": "D9"}.get(
            case, "D3"
        )
    `test_a_reason_changes_no_stop_hold_or_signal` no longer depends on the two repos being made in the same second. I took the first option you offered: the test now compares the verdicts readings without their `head`, and leaves the commit da

    - **Why it could fail:** `head` is the short id of the repo's newest commit (`run_state.py:202`), and that id depends on the second each repo was made. Two repos made a second apart gave different `head`s, and the test failed.
    - **The change:** one line in `tests/test_factory_decisions.py` drops the `head` key from each `_verdicts()` reading before the comparison, with a comment saying why. Everything else in the verdicts reading is still compared, and so are the

    The test passes, and ruff format and lint are clean on the file. I ran no git command.

    ## Evidence

    ```
    $ uv run --group dev pytest -q -p no:xdist tests/test_factory_decisions.py::test_a_reason_changes_no_stop_hold_or_signal
    $ uv run --group dev ruff format --check tests/test_factory_decisions.py && uv run --group dev ruff check tests/test_factory_decisions.py
    ```

### Call 4

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_decisions.py::test_a_reason_changes_no_stop_hold_or_signal
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.59s

