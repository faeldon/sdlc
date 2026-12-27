# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 713058ac-ef91-4935-bd73-9043aa664972
Task: land-review

### Call 1

Command:
    ls .sdlc/work/623-newest-notes-and-ready-at-begin .sdlc/work/623-newest-notes-and-ready-at-begin/build; git diff 6c871e445e382dbffc2e039ed34cea7fab6dddbb...HEAD --stat; cat .sdlc/work/623-newest-notes-and-ready-at-begin/intent.md; cat .sdlc/work/623-newest-notes-and-ready-at-begin/checks.md
Exit: 1
Output:
      additions.
    - **Contracts:** none: no record format, trailer or lifecycle changes.

    ## Constraints

    - Only a trusted member's notes count, as today; an outsider's newer comment never replaces them.
    - 621's `post_notes()` rerun check keeps reading every notes comment.

    ## Open questions

    ## Approach

    In `scripts/register_github.py`'s `view()`, assign `out["notes"][m.group(2)] = {...}` for each
    trusted notes comment instead of `setdefault`, so the last in the oldest-first walk wins; its
    docstring says `notes` holds each entry's newest. In `plugins/factory/scripts/train.py`, wrap the
    default: `name in (state.get("ready_at_begin") or [])`. Add a test for each in
    `tests/test_register_github.py` and `tests/test_train.py`.

    Nits taken in: 2026-12-27-7, 2026-12-27-8.
    [31m[bat error][0m: '.sdlc/work/623-newest-notes-and-ready-at-begin/checks.md': No such file or directory (os error 2)

### Call 2

Command:
    git diff 6c871e445e382dbffc2e039ed34cea7fab6dddbb...HEAD -- scripts plugins tests; cat .sdlc/work/623-newest-notes-and-ready-at-begin/build/round-1.gate.md; uv run --group dev pytest -q tests/test_register_github.py tests/test_train.py -k "notes or ready_at_begin or addition" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 8cfe63dd3ccda7a1624dbc2753680ebf63b2f2a7
    Changed: cb5983285c225b5939ea9f3423fc4d1839335aeedb209545a2d50f012a2ade9b
    Build: 010ebdb2fa66ba01
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 589.2s, ended 2026-12-27T03:35:31Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    ............                                                             [100%]
    12 passed, 509 deselected in 46.31s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_an_entrys_newest_notes_are_read tests/test_train.py::test_a_join_check_reads_a_state_with_no_ready_at_begin 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed in 0.66s

