# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2679a0d5-2ef3-4de6-bb6c-52937149d593
Task: review

### Call 1

Command:
    cd .sdlc/work/597-plan-is-the-builders-choice && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 818497012d734675d9c686720427a9d14bc685a0
    Changed: fe793200a10df80a2e7bdfd45b51403f37fc87980f03e773ac54c3aadbf9dd41
    Build: f1d3fe2f4cd26166
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 493.3s, ended 2026-12-26T12:32:51Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    13d6dfd6 Close 594-landing-scans-every-pushed-file
    d6f43f69 The landing's leak scan reads every file it would push
    d93f58fc Close 590-retro-reads-the-issue-register
    12d6cf93 Retro reads the issue register's history
    1e0e9aec Close 585-triage-adopts-the-filed-issue

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/597-plan-is-the-builders-choice && sed -n 80,200p .sdlc/work/597-plan-is-the-builders-choice/spec.md; git status --short | head -30; git diff --stat main...HEAD | tail -30; git diff --stat | tail -30
Exit: 0
Stages: 0 0
Output:
     tests/prompts/build-restart-reconsider.txt       |   2 +-
     tests/prompts/build-restart-words.txt            |   2 +-
     tests/prompts/build-restart.txt                  |   2 +-
     tests/prompts/build-skip.txt                     |   2 +-
     tests/prompts/build-upgraded.txt                 |   2 +-
     tests/prompts/build.txt                          |   2 +-
     tests/test_archive.py                            |  27 +++-
     tests/test_board.py                              |  18 +++
     tests/test_factory_decisions.py                  |   9 +-
     tests/test_factory_depth.py                      |   2 +-
     tests/test_land.py                               |  35 ++++++
     tests/test_metrics.py                            |  15 +++
     tests/test_modules.py                            |   4 +-
     tests/test_output_checks.py                      | 123 +++++++++++++++---
     tests/test_prompts.py                            |   6 +-
     tests/test_retro.py                              |  11 +-
     tests/test_run_records.py                        |  17 +++
     tests/test_sdlc.py                               | 152 ++++++-----------------
     tests/test_stage_lifecycle.py                    |   3 +-
     44 files changed, 475 insertions(+), 352 deletions(-)

### Call 3

Command:
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_output_checks.py tests/test_run_records.py tests/test_land.py tests/test_metrics.py tests/test_board.py tests/test_stage_lifecycle.py -k "plan or built_by or factory or trailer or upgrade or hides" 2>&1 | tail -8; grep -rn 'first_build\|upgraded_build' scripts plugins | head
Exit: 0
Stages: 1 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 41%]
    ...........ss......ssss......ss...sssssssssss.ss..s..................... [ 83%]
    ............................                                             [100%]
    150 passed, 22 skipped in 20.94s

### Call 4

Command:
    for f in approver arbiter reviewer-code reviewer-docs reviewer-test; do echo $f; tr -s '[:space:]' ' ' < plugins/factory/agents/$f.md | grep -o 'plan.md`[^.]*when there is one' | head -1; done; tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -o 'A `plan.md` in the change folder is your choice.\{0,400\}'; grep -c 'plan\.md' plugins/factory/prompts/build.md; grep -n 'plan\.md against it\|rewrites plan\.md' plugins/factory/scripts/factory.py
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 5

Command:
    for f in approver arbiter reviewer-code reviewer-docs reviewer-test; do echo $f; tr -s '[:space:]' ' ' < plugins/factory/agents/$f.md | grep -o 'plan.md`[^.]*when there is one' | head -1; done; tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -o 'A `plan.md` in the change folder is your choice.\{0,400\}'; grep -c 'plan\.md' plugins/factory/prompts/build.md; grep -n 'plan\.md against it\|rewrites plan\.md' plugins/factory/scripts/factory.py; grep -rn 'first_build\|upgraded_build' scripts plugins | head
Exit: 0
Output:
    approver
    plan.md` when there is one
    arbiter
    plan.md` when there is one
    reviewer-code
    plan.md` when there is one
    reviewer-docs
    plan.md` when there is one
    reviewer-test
    plan.md`'s Tests section when there is one
    A `plan.md` in the change folder is your choice, at any tier: write one if it helps, kept short, naming its files under `## Files to change`, the heading the board reads. A scaffold left unfilled is no plan. Either way, the reviewers and th
    0

### Call 6

Command:
    has() { tr -s '[:space:]' ' ' < "$1" | grep -q "$2" && echo ok || echo "MISSING: $1: $2"; }
    has plugins/factory/agents/builder.md 'what changed in `plan.md` when there is one'
    tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -c 'rewrite `plan.md`\|Before any code, write\|When the build departs from `plan.md`'
    f=plugins/factory/agents/approver.md
    has $f 'in a way nothing in the folder explains'; has $f 'Rollback where there is one, else from the paths actually touched and the reviews'
    has plugins/factory/agents/reviewer-test.md 'its Verification included'
    has AGENTS.md 'a factory build.s plan is its builder.s choice: only a build by hand owes it'
    has docs/REFERENCE.md 'for a change built by hand. A factory build.s plan is its builder.s choice'
    has docs/REFERENCE.md 'scaffolds `spec.md` alone'
    has guide/process.md 'A Tier 2 change built this way owes `plan.md`'
    has guide/process.md 'A change the factory builds is the exception: its plan is its builder.s choice'
    has plugins/factory/README.md 'A `plan.md` is the builder.s choice'
    has plugins/factory/README.md 'no plan is read by you in plan mode first'
    has plugins/factory/README.md 'keeping a plan the builder wrote and scaffolding none'
    has plugins/factory/README.md 'and a `plan.md` if it helps'
    has plugins/factory/skills/build/SKILL.md 'A `plan.md` is the builder.s choice'
    has skills/status/SKILL.md 'a factory build owes no plan'
    has docs/FEATURES.md 'to `plan.md` for a Tier 2 built by hand'
    has docs/FEATURES.md 'a factory build.s plan its builder.s choice'
    has docs/FEATURES.md 'owed by a build by hand, the builder.s choice under the factory'
    has docs/REFERENCE.md 'but while the factory is still writing it' ; uv run --quiet --script scripts/sdlc.py drift 2>&1 | tail -3
    f=plugins/factory/agents/builder.md; echo $(git show main:$f | awk '/^## First:/{s=1;next} /^## /{s=0} s' | wc -w) $(awk '/^## First:/{s=1;next} /^## /{s=0} s' $f | wc -w)
Exit: 0
Output:
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    MISSING: docs/REFERENCE.md: but while the factory is still writing it
        }
      }
    }
    216 169

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -20
Exit: 0
Stages: 0 0
Output:
    {
      "base": "manifest",
      "version": {
        "manifest": "2.2.0",
        "plugin": "2.2.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/597-plan-is-the-builders-choice/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/597-plan-is-the-builders-choice/guide/review.md"
        },

