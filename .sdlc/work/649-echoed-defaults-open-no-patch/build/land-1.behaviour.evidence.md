# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d59c476d-f8e5-4f87-ac91-bba52317bcad
Task: land-review

### Call 1

Command:
    ls .sdlc/work/649-echoed-defaults-open-no-patch .sdlc/work/649-echoed-defaults-open-no-patch/build; cat .sdlc/work/649-echoed-defaults-open-no-patch/intent.md; cat .sdlc/work/649-echoed-defaults-open-no-patch/checks.md; git diff --stat 7188b0c2a39be2db11b34827b319a0b3cfab9437...HEAD
Exit: 0
Output:
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   5 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  42 ++
     .../runs/machine-waits.jsonl                       |   1 +
     .../649-echoed-defaults-open-no-patch/runs/owed.md |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .../649-echoed-defaults-open-no-patch/runs/step.md |   6 +
     plugins/factory/README.md                          |   6 +-
     plugins/factory/scripts/factory.py                 |  43 +-
     plugins/factory/skills/decide/SKILL.md             |   3 +-
     scripts/run_records.py                             |  35 +-
     tests/test_factory_decisions.py                    | 107 ++++
     tests/test_modules.py                              |  19 +
     33 files changed, 1306 insertions(+), 11 deletions(-)

### Call 2

Command:
    git diff 7188b0c2a39be2db11b34827b319a0b3cfab9437...HEAD -- scripts plugins/factory/scripts plugins/factory/skills; cat .sdlc/work/649-echoed-defaults-open-no-patch/build/round-1.gate.md; timeout 600 uv run --group dev pytest tests/test_factory_decisions.py tests/test_modules.py -q -n 2 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: f161d0f929ceb6eb2b28abed8a6ee0859006e789
    Changed: 5f3291200f767f45cce5d147d41d6124a9fedd06bcbde6176e0fd8ac0a7c9d15
    Build: 28672c7268181a81
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 493.5s, ended 2026-12-28T02:51:56Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    ........................................................................ [ 52%]
    ........................................................................ [ 69%]
    ........................................................................ [ 86%]
    .......................................................                  [100%]
    415 passed in 36.12s

### Call 3

Command:
    SDLC_CPUS=2 timeout 600 uv run --group dev pytest tests/test_factory_decisions.py tests/test_modules.py -q -n 2 2>&1 | tail -4; cat .sdlc/work/649-echoed-defaults-open-no-patch/decisions.md | head -20
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 69%]
    ........................................................................ [ 86%]
    .......................................................                  [100%]
    415 passed in 44.61s
    # Decisions

    - [x] D1 (builder round 1, default): A reviewer default naming a builder line whose answer changed reads unbuilt, even after that changed answer was built. Going ahead with this unless told otherwise. → settled by the approver: The intent's
      - OPTION: unbuilt — follows the Outcome ("names one whose answer changed what was built, reads as today"). Confirming the reviewer's restatement of the old default conflicts with the new answer, so a builder should look.
      - OPTION: built once the builder line is built — follows the Approach's "or one built after its raise"; fewer patch rounds, but it can hide a reviewer line that contradicts the person's answer.
      - WHY: the Outcome and the Approach disagree here, and the Outcome is the safer reading.
      - REASON: spec
    - [x] D2 (builder round 1, default): A reviewer default naming a builder line that is still open reads `kept`, as today. Going ahead with this unless told otherwise. → settled by the approver: The Outcome counts only builder lines that were
      - OPTION: kept — only kept, confirmed or settled builder lines count, as the Outcome lists; `ask` says `decide` while any line is open anyway.
      - OPTION: built — the code already is the open default; but the person's later answer could change it.
      - WHY: the Outcome names only decided or settled builder lines.
      - REASON: spec

