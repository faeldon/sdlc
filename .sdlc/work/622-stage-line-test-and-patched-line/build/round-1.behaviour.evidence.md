# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 96874398-27a5-4d9e-bd54-359a84562104
Task: review

### Call 1

Command:
    cd .sdlc/work/622-stage-line-test-and-patched-line && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -80 && cat build/round-1.gate.md | head -30 && cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -20
Exit: 0
Stages: 1 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 590.0s, ended 2026-12-27T03:44:30Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 501f1141d90b81620b9eb496e11f38f45cbe7a6c
    Changed: 22a887feabb521e085c0d148be3157839b890cc373d4c967cf873d9bf7aa1094
    Remote: round_remote
    Build: 33353adcae022887
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/622-stage-line-test-and-patched-line && git diff $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) --stat | tail -8; git diff $(git merge-base HEAD main) -- plugins tests | head -200
Exit: 0
Output:
    +
    +
     def _patched_at_test(root: Path, capsys, monkeypatch, slug: str) -> Path:
         """A change at `stage: test` whose patch round 1, opened on the person's words `R1`, wrote
         `patched.txt` and ended `done`, before any landing commit: the 476 bug's shape (480). The base
    diff --git a/tests/test_machine.py b/tests/test_machine.py
    index 9861bd65..937e3c73 100644
    --- a/tests/test_machine.py
    +++ b/tests/test_machine.py
    @@ -5688,7 +5688,9 @@ def test_every_captured_run_leaves_one_stage_line(tmp_path, monkeypatch, capfd,
         monkeypatch.chdir(root)
         stages = _stage_file(tmp_path)
         key = factory.evidence.stage_key
    -    stopped, exited, bare = "set -e; echo a | false", "exit 3; echo a | cat", "echo a | cat; exit 3"
    +    # The stopped call's first stage writes nothing, so it can't die of a broken pipe (exit 141)
    +    # when `false` exits first (622).
    +    stopped, exited, bare = "set -e; true | false", "exit 3; echo a | cat", "echo a | cat; exit 3"
         assert _staged_run(root, _tool(stopped), stages) == 1
         assert _staged_run(root, _tool(exited), stages) == 3
         assert _staged_run(root, _tool(bare), stages) == 3

### Call 3

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_land.py::test_a_gate_rounds_paragraph_names_the_gate_not_the_person "tests/test_machine.py::test_every_captured_run_leaves_one_stage_line" 2>&1 | tail -8; grep -n "gate\b" plugins/factory/scripts/factory.py | grep -n "def read_patch_ask" ; grep -n "def read_patch_ask" -A30 plugins/factory/scripts/*.py | grep -n "cause\|gate" | head
Exit: 0
Stages: 0 0 0
Output:
    ...                                                                      [100%]
    3 passed in 1.48s
    3:plugins/factory/scripts/factory.py-4454-    cause, gate, terms}`, `kept` each `{round, role, change}`; a round a landing train opened (581
    4:plugins/factory/scripts/factory.py-4455-    R4) has `opened` its `began` (else None), its `cause`, the red `gate` it was opened for
    12:plugins/factory/scripts/factory.py-4463-                 "opened": None, "cause": None, "gate": None, "terms": {}}  # fmt: skip
    18:plugins/factory/scripts/factory.py-4469-            out["cause"] = m.group(1)
    21:plugins/factory/scripts/factory.py-4472-            out["gate"] = {"file": m.group(1), "attempt": int(m.group(2))}

