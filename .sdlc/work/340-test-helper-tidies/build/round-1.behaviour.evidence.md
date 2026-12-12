# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7d7a6c85-cc57-4c3c-b2f6-80cb6c273647
Task: review

### Call 1

Command:
    cd .sdlc/work/340-test-helper-tidies && ls . build reviews 2>/dev/null; cat intent.md; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Seconds: 16.6
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/340-test-helper-tidies && git diff $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) --stat -- . ':!.sdlc'; git diff HEAD~1 -- tests | head -80
Exit: 0
Output:
         if not path.is_file():
             return []
         rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    -    return [row for row in rows if not row["record"].endswith(".evidence.md")]
    +    return [row for row in rows if not row.get("record", "").endswith(".evidence.md")]
    +
    +
    +def test_rows_keeps_a_closes_row(tmp_path) -> None:
    +    """340: a `closes` row has no `record`, so `_rows()` keeps it, and drops only evidence."""
    +    root = _change(tmp_path)
    +    evidence = {"change": NAME, "record": "build/round-1.evidence.md", "sha256": "0"}
    +    _ledger(root).write_text(
    +        json.dumps(evidence) + "\n" + factory._closes_line(NAME, "[12]"),
    +        encoding="utf-8",
    +        newline="\n",
    +    )
    +    assert _rows(root) == [{"change": NAME, "closes": "[12]"}]


     def _digest(path: Path) -> str:

### Call 3

Command:
    uv run --group dev pytest tests/test_decision_alternatives.py tests/test_records_ledger.py tests/test_findings.py -q -n 0 2>&1 | tail -5
Exit: 0
Output:
    .......................................................................  [100%]
    71 passed in 19.76s

### Call 4

Command:
    grep -q '^from factory_helpers import EVIDENCE$' tests/test_decision_alternatives.py && ! grep -q '^EVIDENCE = ' tests/test_decision_alternatives.py; echo $?
Exit: 0
Output:
    0

