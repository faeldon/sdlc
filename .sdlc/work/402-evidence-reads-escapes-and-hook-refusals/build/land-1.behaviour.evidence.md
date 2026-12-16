# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9f34cf80-2fbb-4737-b937-252e06936c53
Task: land-review

### Call 1

Command:
    cd .sdlc/work/402-evidence-reads-escapes-and-hook-refusals && ls . build reviews 2>/dev/null; cat intent.md; git diff --stat 05243c0198196f3505dcafcc6200a463e9082249...HEAD
Exit: 0
Output:
     .../runs/land-step.md                              |   6 +
     .../runs/machine-use.jsonl                         |  59 ++
     .../runs/machine-waits.jsonl                       |  58 ++
     .../runs/mend-causes                               |   1 +
     .../runs/mended                                    |   1 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/step.md                                   |   6 +
     plugins/factory/agents/builder.md                  |  12 +-
     plugins/factory/agents/resolver.md                 |  11 +-
     plugins/factory/agents/reviewer-behaviour.md       |  11 +-
     plugins/factory/scripts/evidence.py                |  66 +-
     plugins/factory/scripts/factory.py                 |   3 +-
     scripts/factory_records.py                         |   2 +-
     tests/fixtures/stream-hook-refusal.jsonl           |   6 +
     tests/test_evidence_record.py                      | 100 ++-
     tests/test_factory_agent.py                        |   5 +
     tests/test_skills.py                               |   5 +-
     36 files changed, 1803 insertions(+), 18 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/402-evidence-reads-escapes-and-hook-refusals && git diff 05243c0198196f3505dcafcc6200a463e9082249...HEAD -- plugins/factory/scripts plugins/factory/agents scripts/factory_records.py; tail -5 .sdlc/work/402-evidence-reads-escapes-and-hook-refusals/build/round-1.gate.md; ls .sdlc/work/402-evidence-reads-escapes-and-hook-refusals/checks.md
Exit: 1
Output:
         (evidence.CITED_RED_RUN, "red-run"),
    diff --git a/scripts/factory_records.py b/scripts/factory_records.py
    index 75d08908..4d122b87 100644
    --- a/scripts/factory_records.py
    +++ b/scripts/factory_records.py
    @@ -70,7 +70,7 @@ MEND_CAUSES = Path("runs") / "mend-causes"
     MEND_CAUSE_NAMES = (
         "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
         "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers",
    -    "refused", "copied", "other",
    +    "refused", "copied", "hook-refused", "other",
     )  # fmt: skip
     BUILDER_SESSIONS = Path("runs") / "builder.sessions"
     SESSIONS = ".sessions"
        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    (eval):1: no matches found: .sdlc/work/402-evidence-reads-escapes-and-hook-refusals/checks.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/402-evidence-reads-escapes-and-hook-refusals && uv run --group dev pytest -q -n 2 tests/test_evidence_record.py tests/test_factory_agent.py -k "evidence or hook or backslash or mend" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 63%]
    .........................................                                [100%]
    113 passed in 49.38s

