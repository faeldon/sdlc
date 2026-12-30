# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ea30b0b8-509f-4785-88f7-af39986864f8
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/718-workflow-agents-are-counted-in-what-a-session-cost; D=.sdlc/work/718-workflow-agents-are-counted-in-what-a-session-cost; cat $D/intent.md; ls $D $D/build; cat $D/checks.md; git diff --stat f88a156c8c51189eb849fde0bb9f3cdb1702b29f...HEAD; ls $D/build/*gate* | head
Exit: 0
Stages: 0 0
Output:
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   5 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  52 ++
     .../runs/machine-waits.jsonl                       |  11 +
     .../runs/owed.md                                   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .../runs/step.md                                   |   6 +
     docs/REFERENCE.md                                  |   9 +-
     plugins/factory/README.md                          |   4 +-
     scripts/metrics.py                                 |  96 ++-
     tests/test_metrics.py                              |  97 +++
     30 files changed, 1629 insertions(+), 33 deletions(-)
    .sdlc/work/718-workflow-agents-are-counted-in-what-a-session-cost/build/land-1.gate.md
    .sdlc/work/718-workflow-agents-are-counted-in-what-a-session-cost/build/round-1.gate.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/718-*; D=.sdlc/work/718-*; cat $D/build/land-1.gate.md; git diff f88a156c8c51189eb849fde0bb9f3cdb1702b29f...HEAD -- scripts/metrics.py docs plugins/factory/README.md; uv run --group dev pytest tests/test_metrics.py -q -k "workflow" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
         session did before it moved onto the branch, or after it left, is the base branch's."""
         start = datetime.fromisoformat(since.replace("Z", "+00:00"))
         sessions, elapsed, agent = 0, 0.0, 0.0
    @@ -1881,13 +1927,7 @@ def branch_figures(dirs: list[Path], branch: str, since: str) -> dict | None:
                     for block in content if isinstance(content, list) else []:
                         if isinstance(block, dict) and block.get("type") == "tool_use":
                             started.add(str(block.get("id")))
    -            for sub in sorted((folder / path.stem / "subagents").glob("agent-*.jsonl")):
    -                try:
    -                    meta = json.loads(sub.with_suffix(".meta.json").read_text(encoding="utf-8"))
    -                except (OSError, ValueError):
    -                    continue
    -                if not isinstance(meta, dict) or str(meta.get("toolUseId")) not in started:
    -                    continue
    +            for sub in _agent_transcripts(folder / path.stem, counted, started):
                     entries = _lines(sub) or []
                     times = [t for t in (_ts(e) for e in entries) if t]
                     if times:
    ...                                                                      [100%]
    3 passed, 299 deselected in 0.24s

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/718-*; cat .sdlc/work/718-*/build/land-1.gate.md; uv run --group dev pytest tests/test_metrics.py -q -n 2 2>&1 | tail -3; uv run --quiet --script scripts/sdlc.py branch-figures 718-workflow-agents-are-counted-in-what-a-session-cost --since 2026-12-30T00:00Z 2>&1 | head -20
Exit: 0
Stages: 0 0
Output:
        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    ........................................................................ [ 95%]
    ..............                                                           [100%]
    302 passed in 3.82s
    {
      "branch": "718-workflow-agents-are-counted-in-what-a-session-cost",
      "since": "2026-12-30T00:00Z",
      "figures": {
        "sessions": 6,
        "elapsed": 23,
        "agent": 0,
        "in": 122,
        "cache_create": 225584,
        "cache_read": 3590716,
        "out": 34061
      },
      "why": null
    }

