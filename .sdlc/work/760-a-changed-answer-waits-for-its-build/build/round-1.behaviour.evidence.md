# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ea71bc2d-cb8a-4c6e-9613-50a10d01744b
Task: review

### Call 1

Command:
    cd .sdlc/work/760-a-changed-answer-waits-for-its-build && ls . build; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git diff --stat 363ac61e1b20bcc8e7046bd1fac377361e8eadd5 HEAD | tail -20
Exit: 0
Stages: 0 0
Output:
       before it, and after its rebuild; and a restart record without the new line. Change what
       `test_unbuilt_answers_reads_both_halves_from_disk` pins only where the rule above changes it.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: f7070699b9dcb8df476b0366964acd07b1472757
    Changed: 54cabe078e948000fb8aceede72c67f229600d8646a01a6b8b33df5a5503d9d3
    Build: 10cefad8a5fb7854
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 373.1s, ended 2026-12-30T23:35:37Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/760-a-changed-answer-waits-for-its-build && git diff 363ac61e HEAD --stat | tail -12; git status --short | head; git diff 363ac61e -- plugins/factory/scripts/factory.py scripts/run_records.py | head -400
Exit: 0
Stages: 0 0
Output:
    -        if _built_after_raise(folder, m.group(2), source, m.group(4), rest.strip()):
    -            continue
    +        if m.group(4) == "default" and why == "changed":
    +            # A `BUILT` line may say the default was built, not the answer (760).
    +            if m.group(2) in patched and m.group(2) in to_patch:
    +                continue
    +            restarts = _restart_answers(folder, ledger) if restarts is None else restarts
    +            if any(m.group(2) in ids and rounds.get(m.group(2), 0) >= r for r, ids in restarts):
    +                continue
    +        else:
    +            raised = re.search(r"round (\d+)$", source)
    +            if rounds.get(m.group(2), 0) > (int(raised.group(1)) if raised else 0):
    +                continue
    +            if m.group(2) in patched:
    +                continue
    +            if _built_after_raise(folder, m.group(2), source, m.group(4), rest.strip()):
    +                continue
             if why == "changed":
                 sent = _sent_answers(folder, ledger) if sent is None else sent
                 if m.group(2) in sent:

### Call 3

Command:
    grep -n "to_patch\|^PATCH_ANSWER_RE" scripts/run_records.py | head; git diff --stat | tail -8; uv run --group dev pytest -q -n 2 tests/test_factory_decisions.py tests/test_modules.py tests/test_board.py -k "unbuilt or restart or built" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    1244:PATCH_ANSWER_RE = re.compile(r"^ANSWER: (D\d+)\s*$")
    1540:    to_patch: set[str] = set()
    1544:        to_patch.update((builds or {}).get("answers") or [])
    1576:            if not (m.group(2) in patched and m.group(2) in to_patch):
    1591:            if m.group(2) in patched and m.group(2) in to_patch:
     plugins/factory/README.md          |  11 +++-
     plugins/factory/scripts/factory.py |  67 ++++++++++++++++++---
     scripts/run_records.py             |  44 +++++++++++---
     tests/test_board.py                |   6 +-
     tests/test_factory_decisions.py    | 118 ++++++++++++++++++++++++++++++++++++-
     tests/test_modules.py              |  45 +++++++++++++-
     6 files changed, 266 insertions(+), 25 deletions(-)
    bringing up nodes...
    bringing up nodes...

    ......................................................................   [100%]
    70 passed in 9.01s

