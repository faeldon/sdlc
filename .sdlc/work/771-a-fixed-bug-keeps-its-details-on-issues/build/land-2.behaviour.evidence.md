# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: dccd5343-4e34-4311-b2c5-ff7f25bfc859
Task: land-review

### Call 1

Command:
    ls .sdlc/work/771-a-fixed-bug-keeps-its-details-on-issues/ && cat .sdlc/work/771-a-fixed-bug-keeps-its-details-on-issues/intent.md && cat .sdlc/work/771-a-fixed-bug-keeps-its-details-on-issues/spec.md 2>/dev/null | head -80; cat .sdlc/work/771-a-fixed-bug-keeps-its-details-on-issues/checks.md; git diff --stat 7a2ba37843a0c31c37b051b11007ac84805c08f4...HEAD; ls .sdlc/work/771-a-fixed-bug-keeps-its-details-on-issues/build
Exit: 0
Output:
     .../runs/step.md                                   |    6 +
     docs/REFERENCE.md                                  |   11 +-
     scripts/closing.py                                 |   64 +-
     scripts/land_change.py                             |    2 +-
     scripts/register_github.py                         |   30 +
     scripts/retro.py                                   |   73 +-
     skills/close/SKILL.md                              |    3 +-
     skills/retro/SKILL.md                              |    4 +-
     tests/test_bugs.py                                 |   68 +
     tests/test_register_github.py                      |  127 +-
     46 files changed, 2996 insertions(+), 32 deletions(-)
    land-1.gate.md
    land-2.gate.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.finished
    round-1.gate.md
    round-1.md
    round-1.panel.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/771-a-fixed-bug-keeps-its-details-on-issues/.sdlc/work/771-a-fixed-bug-keeps-its-details-on-issues/ && cat build/land-2.gate.md | head -30; cat reviews/round-1/behaviour.md; git diff 7a2ba37843a0c31c37b051b11007ac84805c08f4...HEAD -- ../../../scripts | head -400
Exit: 0
Stages: 0 0
Output:
         fixed = []
         for rec in changes:
             for bug_id, f in ((rec.get("metrics") or {}).get("fixes") or {}).items():
    @@ -6445,6 +6511,7 @@ def bugs_retro(
             d for f in fixed if (d := sdlc._days_between(f.get("reported", ""), f["date"])) is not None
         )
         history = {c["name"]: c for c in sdlc.closed_changes(home, None, trunk, read=True)}
    +    fixed_bugs(home, list(history.values()))
         reviews: dict[str, dict] = {}
         # Each `Introduced by:` value's change in history, worked out once however many bugs name it.
         introducers: dict[str, str | None] = {}
    @@ -6673,6 +6740,8 @@ def bugs_retro(
             ),
             "escapes": [{"change": n, **row} for n, row in sorted(escapes.items())],
             "unattributed": unattributed,
    +        # On issues alone (771): a file register's figures are as they were.
    +        **({"unknown_details": unknown} if unknown is not None else {}),
             "rate": {
                 "window": now,
                 "previous": before,

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/771-a-fixed-bug-keeps-its-details-on-issues && uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_bugs.py tests/test_register_github.py 2>&1 | tail -5; git diff 7a2ba37843a0c31c37b051b11007ac84805c08f4...HEAD --stat -- tests | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 25%]
    ........................................................................ [ 51%]
    ........................................................................ [ 77%]
    .............................................................            [100%]
    277 passed in 138.45s (0:02:18)
     tests/test_bugs.py            |  68 ++++++++++++++++++++++
     tests/test_register_github.py | 127 ++++++++++++++++++++++++++++++++++++++++--
     2 files changed, 189 insertions(+), 6 deletions(-)

