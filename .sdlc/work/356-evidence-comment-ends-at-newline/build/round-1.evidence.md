# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7b55d3e4-99f9-44c7-a797-fef0b7fe5062
Task: build

### Call 1

Command:
    ls .sdlc/work/356-evidence-comment-ends-at-newline && cat .sdlc/work/356-evidence-comment-ends-at-newline/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Never count a citation as run that no call ran, as a whole or as a part.
    - Never let a part's success stand in for an exit the call doesn't tell.

    ## Open questions

    - ~~Should a comment alone on a line leave an empty part?~~ Resolved: no; a line holding only a
      comment adds no part, as a blank line adds none.

    ## Approach

    In `command_parts()`, replace the `#` branch's `break` with a skip to the next newline (or the
    end of the command): drop the comment's text from the current part and carry on at the newline,
    which the existing `;\n` branch (or the heredoc branch, when a heredoc is pending) then handles as
    any line end. Keep the rule for what starts a comment (an unquoted `#` at a part's start or after
    whitespace). Update the docstring's *Parts of a call* to say a comment ends at its newline. Add
    the tests above.
    ?? .sdlc/work/356-evidence-comment-ends-at-newline/
    667805c6 Close 355-machine-budget
    7ba33d9e One machine budget for the factory instead of separate contention knobs
    8e44abdb File 2026-12-13-12

### Call 2

Command:
    grep -n "def command_parts" -A120 plugins/factory/scripts/evidence.py; grep -n "Parts of a call" -A40 plugins/factory/scripts/evidence.py | head -60
Exit: 0
Output:
    104-`runs/unrecorded`, `UNRECORDED`, vouched in the records ledger, and a note it doesn't vouch for a
    105-stop for every reply, 298) is never judged on its own lines: its evidence is one problem naming
    106-the record.
    107-
    108-The refusals' words (`EVIDENCE_NO_SECTION`, `CITED_NEVER_RAN` and their kin) live here once;
    109-`factory.py`'s `mend_causes()` reads them back as each mend's cause (290).
    110-
    111-The line with `factory.py`. This module is loaded by path and bound to a live view of `factory.py`'s
    112-names as `factory`, reading none while it loads. It runs no process: of `factory.py` it reaches the
    113-records ledger (`vouched()`, `_vouch()`), `_placeholders()` and `_own_folder()` alone, so each stays
    114-one implementation there. The mend, its prompts and its causes stay in `factory.py`.
    115-"""
    116-
    117-from __future__ import annotations
    118-
    119-import contextlib
    120-import hashlib
    121-import json
    122-import re
    123-import shlex

### Call 3

Command:
    grep -n "command_parts\|^def \|^import\|^from\|spec_from\|load" tests/test_evidence.py | head -40
Exit: 0
Output:
    5:from __future__ import annotations
    7:import importlib.util
    8:from datetime import UTC, datetime
    9:from pathlib import Path
    12:_spec = importlib.util.spec_from_file_location("sdlc_evidence_test", ROOT / ".sdlc" / "evidence.py")
    14:_spec.loader.exec_module(evidence)
    22:def _issue(created: str, *labels: str, state: str = "OPEN") -> dict:
    26:def _by_window(rows: list[dict]) -> dict[str, dict]:
    30:def test_change_issues_are_not_counted():
    35:def test_an_issue_falls_in_the_window_its_tag_closes():
    46:def test_areas_lost_work_and_open_are_counted():
    59:def test_no_tags_is_one_unreleased_window():
    64:def test_render_prints_counts_only():
    72:def test_a_failing_gh_is_an_exit_and_stderr_never_a_count(monkeypatch, capsys):

### Call 4

Command:
    grep -rln "command_parts" tests plugins | head; grep -rn "def test.*heredoc" tests | head -20
Exit: 0
Output:
    tests/test_evidence_record.py
    tests/test_modules.py
    plugins/factory/scripts/evidence.py
    tests/test_evidence_record.py:861:def test_a_call_splits_around_a_heredoc() -> None:
    tests/test_evidence_record.py:902:def test_a_cited_heredoc_and_the_line_after_it_count_as_run(tmp_path) -> None:

### Call 5

Command:
    grep -n "command_parts\|#" tests/test_evidence_record.py | grep -n "command_parts" | head -40; sed -n 1,60p tests/test_evidence_record.py; sed -n 800,960p tests/test_evidence_record.py
Exit: 0
Output:
        assert "doesn't tell" in _parted(tmp_path, "cd wt", [{**trailing, "exit": 1}])[0]
        assert "the session never ran it" in _parted(tmp_path, "python3 other.py", [call])[0]
        assert "the session never ran it" in _parted(tmp_path, "import json", [call])[0], (
            "a body line is no part of its own"
        )


    def _parted(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
        rel = "build/round-1.md" if role == "builder" else "reviews/round-1/behaviour.md"
        return _judged(tmp_path, rel, f"Done.\n\n## Evidence\n\n$ {cited}\n", calls, role=role)


    def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
        """249: a citation that is one stage of a pipeline or one command of a chain in a call the
        session ran counts as run, for a behaviour check whatever the call's exit; one in no call is
        still never run, and a part of a call with no exit still has none."""
        calls = [
            _call('grep -n "own\\|code" autopilot.py | head -30', 0),
            _call("ruff check a.py && ruff format --check a.py && git status --short", 1),
            _call("cat gate.md | head -12; ls build", 0),

### Call 6

Command:
    grep -n "^from\|^import\|evidence =" tests/factory_helpers.py | head; cat > /tmp/p356.py <<'EOF'
    import sys, importlib.util
    sys.path.insert(0, "tests")
    from factory_helpers import factory
    p = factory.evidence.command_parts
    for c in ["a\n\nb", "a;\nb", "a\nb\n", "# probe\npython3 x"]:
        print(repr(c), p(c))
    EOF
    uv run --group dev python /tmp/p356.py
Exit: 0
Output:
    6:from __future__ import annotations
    8:import importlib.util
    9:import json
    10:import shutil
    11:import subprocess
    12:from pathlib import Path
    14:import in_process
    15:import pytest
    Using CPython 3.12.10
    Creating virtual environment at: .venv
    Installed 12 packages in 16ms
    'a\n\nb' [('', 'a\n\nb')]
    'a;\nb' [('', 'a;\nb')]
    'a\nb\n' [('', 'a'), (';', 'b')]
    '# probe\npython3 x' [('', '# probe\npython3 x')]

### Call 7

Command:
    grep -n "^def _call\|^def _judged" -A12 tests/test_evidence_record.py
Exit: 0
Output:
    649:def _call(command: str, exit: int | None, output: str = "", why: str | None = None) -> dict:
    650-    return {"command": command, "exit": exit, "why": why, "output": output}
    651-
    652-
    653:def _judged(tmp_path, rel: str, reply: str, *runs: list[dict], role: str = "builder"):
    654-    """`evidence_problems()` on `reply` filed at `rel`, its record holding one run per `runs`."""
    655-    root = tmp_path / "repo"
    656-    if not root.exists():
    657-        root = _change(tmp_path)
    658-    folder = root / ".sdlc" / "work" / NAME
    659-    path = folder / rel
    660-    path.parent.mkdir(parents=True, exist_ok=True)
    661-    path.write_text(reply, encoding="utf-8")
    662-    record = factory.evidence.evidence_record(folder, path)
    663-    if record.exists():
    664-        record.unlink()
    665-    for k, calls in enumerate(runs, 1):

### Call 8

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "comment or splits_into" 2>&1 | tail -15
Exit: 0
Output:
            """356: a call opening with a comment line, cited by the command after it, reads as run; the
            exit rule for the builder stands, and the comment itself is never a command that ran."""
            call = _call("# probe the store\ncd wt && python3 x.py", 0)
    >       assert _parted(tmp_path, "python3 x.py", [call]) == []
    E       AssertionError: assert ['build/round...never ran it'] == []
    E
    E         Left contains one more item: 'build/round-1.md: `python3 x.py`: the session never ran it'
    E         Use -v to get more diff

    tests/test_evidence_record.py:892: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_call_splits_into_its_parts - Ass...
    FAILED tests/test_evidence_record.py::test_a_comment_ends_at_its_newline - As...
    FAILED tests/test_evidence_record.py::test_a_command_after_a_comment_line_counts_as_run
    3 failed, 66 deselected in 0.44s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "comment or splits_into" 2>&1 | tail -15
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 66 deselected in 27.86s

### Call 10

Command:
    grep -n "command_parts" tests/test_modules.py scripts/*.py | head
Exit: 0
Output:
    tests/test_modules.py:225:    "_heredoc_end", "command_parts",

### Call 11

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_modules.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 33%]
    ........................................................................ [ 67%]
    ....................................................................     [100%]
    212 passed in 16.40s

### Call 12

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 1
Output:
    E501 Line too long (150 > 100)
       --> plugins/factory/scripts/evidence.py:638:101
        |
    636 | …from an unquoted `#` at a part's start
    637 | …t is no part, a line holding only a
    638 | … would without it. A heredoc (`<<WORD`, `<<-WORD`, its word quoted or not, `HEREDOC_RE`) is
        |                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    639 | …(`_heredoc_end()`), joins the part
    640 | …s it keep their own separators, and
        |

    Found 1 error.

### Call 13

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 1
Output:
    E501 Line too long (156 > 100)
       --> plugins/factory/scripts/evidence.py:639:101
        |
    637 | …s no part, a line holding only a
    638 | …uld without it. A heredoc
    639 | …) is split around (352): its body, through its closing line (`_heredoc_end()`), joins the part
        |                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    640 | …t keep their own separators, and
    641 | …The whole command as its one part
        |

    Found 1 error.

### Call 14

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 15

Command:
    ls .sdlc/work/356-evidence-comment-ends-at-newline/ && cat .sdlc/work/356-evidence-comment-ends-at-newline/notes.md 2>/dev/null; ls templates | grep -i note
Exit: 0
Output:
    intent.md
    runs
    notes.md

### Call 16

Command:
    cat templates/notes.md
Exit: 0
Output:
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 17

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_modules.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 33%]
    ........................................................................ [ 67%]
    ....................................................................     [100%]
    212 passed in 15.43s

### Call 18

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 0
Output:
    All checks passed!

### Call 19

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 0
Output:
    2 files already formatted

### Call 20

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
    ?? .sdlc/work/356-evidence-comment-ends-at-newline/

