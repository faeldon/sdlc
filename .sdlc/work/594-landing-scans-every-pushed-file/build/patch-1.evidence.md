# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5fb7eed8-5a89-4713-9d47-5dfbfdb45c10
Task: patch

### Call 1

Command:
    ls .sdlc/work/594-landing-scans-every-pushed-file/build/ && cat .sdlc/work/594-landing-scans-every-pushed-file/build/patch-1.md 2>/dev/null; grep -n "Only the terms\|_main_terms" plugins/factory/scripts/train.py
Exit: 0
Output:
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md
    1413:    """Each line a term of the main checkout's `.sdlc/terms.local` (`factory._main_terms()`)
    1416:    at a train's tip, every change under it too, since each is stacked below. Only the terms: the
    1421:    base, terms = factory._base(root), factory._main_terms(root)

### Call 2

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_pushed_file_list or test_a_term_in_a_pushed_file or leak"
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 380 deselected in 9.34s

