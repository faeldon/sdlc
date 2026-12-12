# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8c9231c6-3b44-4053-8b83-0dbd5ce8612f
Task: land-review

### Call 1

Command:
    ls .sdlc/work/340-test-helper-tidies .sdlc/work/340-test-helper-tidies/build .sdlc/work/340-test-helper-tidies/reviews/* ; git log --oneline 31851de9925d686050fd585c922bc0db05920f5c..HEAD; git diff --stat 31851de9925d686050fd585c922bc0db05920f5c...HEAD; git status --short
Exit: 0
Output:
     .../reviews/round-1/behaviour.md                   |  15 ++
     .../340-test-helper-tidies/reviews/round-1/code.md |  12 ++
     .../340-test-helper-tidies/reviews/round-1/docs.md |   8 +
     .../340-test-helper-tidies/runs/approver.sessions  |   1 +
     .../340-test-helper-tidies/runs/builder.sessions   |   1 +
     .sdlc/work/340-test-helper-tidies/runs/costs.jsonl |   5 +
     .../work/340-test-helper-tidies/runs/land-step.md  |   6 +
     .../340-test-helper-tidies/runs/land-times.jsonl   |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .sdlc/work/340-test-helper-tidies/runs/step.md     |   6 +
     tests/test_decision_alternatives.py                |   3 +-
     tests/test_findings.py                             |   2 +-
     tests/test_records_ledger.py                       |  16 +-
     25 files changed, 610 insertions(+), 4 deletions(-)
     M .sdlc/work/340-test-helper-tidies/build/land-accept.md
     M .sdlc/work/340-test-helper-tidies/runs/land-step.md
     M .sdlc/work/340-test-helper-tidies/runs/land-times.jsonl
     M .sdlc/work/340-test-helper-tidies/runs/reviewer-behaviour.sessions

### Call 2

Command:
    git diff 31851de9925d686050fd585c922bc0db05920f5c...HEAD -- tests; cat .sdlc/work/340-test-helper-tidies/decision.md; ls .sdlc/work/340-test-helper-tidies/decisions.md 2>/dev/null
Exit: 1
Output:
     def _digest(path: Path) -> str:
    DECISION: READY

    **Why:** All three outcomes in `intent.md` are built, and the reviewers' round 1 account shows them tested. The code, docs and behaviour reviewers all returned `VERDICT: PASS`, and the round gate record is green. The change touches only `te

    **Open items:** None.

    **Decisions to confirm:** None.

    **For the person at ship:**
    - Look first at `tests/test_records_ledger.py`. It has the `_rows()` change to `row.get("record", "")` and the new `test_rows_keeps_a_closes_row`, which uses the factory's own `_closes_line` writer.
    - Then look at the one-line `EVIDENCE` import in `tests/test_decision_alternatives.py`. The shared `factory_helpers.EVIDENCE` is byte-identical to the deleted local copy.
    - Then look at the new `("Docs review", "docs")` case in `tests/test_findings.py`.
    - No published interface is touched.

    - IMPACT: none — tests only, and nothing anyone receives changes.

    **Undone items:** `notes.md` doesn't exist, and the builder reported nothing left, so there are no unticked items to dispose of.

### Call 3

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest tests/test_decision_alternatives.py tests/test_records_ledger.py tests/test_findings.py -q -n auto -p no:cacheprovider
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......................................................................  [100%]
    71 passed in 51.51s

### Call 4

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest "tests/test_findings.py::test_the_note_says_whether_each_pass_ran" "tests/test_records_ledger.py::test_rows_keeps_a_closes_row" -v -p no:cacheprovider
Exit: 0
Output:
    ============================= test session starts ==============================
    platform darwin -- Python 3.12.10, pytest-9.1.1, pluggy-1.7.0 -- <path-to-clone>/.claude/worktrees/340-test-helper-tidies/.venv/bin/python
    rootdir: <path-to-clone>/.claude/worktrees/340-test-helper-tidies
    configfile: pyproject.toml
    plugins: xdist-3.8.0
    collecting ... collected 6 items

    tests/test_findings.py::test_the_note_says_whether_each_pass_ran[Security review-security] PASSED [ 16%]
    tests/test_findings.py::test_the_note_says_whether_each_pass_ran[Behaviour check-behaviour] PASSED [ 33%]
    tests/test_findings.py::test_the_note_says_whether_each_pass_ran[UI review-ui] PASSED [ 50%]
    tests/test_findings.py::test_the_note_says_whether_each_pass_ran[UX review-ux] PASSED [ 66%]
    tests/test_findings.py::test_the_note_says_whether_each_pass_ran[Docs review-docs] PASSED [ 83%]
    tests/test_records_ledger.py::test_rows_keeps_a_closes_row PASSED        [100%]

    ============================== 6 passed in 0.75s ===============================

### Call 5

Command:
    git diff --stat 31851de9925d686050fd585c922bc0db05920f5c...HEAD -- . ':!.sdlc/work' ':!tests'; grep -n "PASS_LINES\b\|DOCS_RE\b" scripts/sdlc.py; grep -n "def _closes_line" -A8 plugins/factory/scripts/factory.py; grep -n "^EVIDENCE" -A2 tests/factory_helpers.py; git status --short
Exit: 0
Output:
    1488:              "docs": DOCS_RE}  # fmt: skip
    1515:                 "fix": [], "fresh": None, "cases": None, "passes": dict.fromkeys(PASS_LINES),
    1532:    out["passes"] = {name: _note_says(text, line_re) for name, line_re in PASS_LINES.items()}
    9925:# Each pass's note lines (`PASS_LINES`), and how ship's refusal and question name each.
    4308:def _closes_line(change: str, value: str) -> str:
    4309-    """The ledger's line recording that change folder `change`'s intent closes `value`."""
    4310-    return json.dumps({"change": change, "closes": value}) + "\n"
    4311-
    4312-
    4313-def recorded_closes(folder: Path) -> list[str]:
    4314-    """Every `closes:` value the ledger recorded for change `folder`, oldest first; [] without a
    4315-    ledger. A line that won't parse is skipped. It reads the whole ledger on every call, with no
    4316-    cache: an `agent` run calls it twice (its reading's `intent_closes()` and `record_closes()`),
    117:EVIDENCE = "\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n"
    118-FULL = ["code", "security", "test", "behaviour"]
    119-
     M .sdlc/work/340-test-helper-tidies/build/land-accept.md
     M .sdlc/work/340-test-helper-tidies/runs/land-step.md
     M .sdlc/work/340-test-helper-tidies/runs/land-times.jsonl
     M .sdlc/work/340-test-helper-tidies/runs/reviewer-behaviour.sessions

