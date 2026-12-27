# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fa0165a1-3f65-49eb-a685-32e7bb9f956d
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/633-idea-case-passes-its-own-endings; git diff 630a48cb1afba810d0666be111c78b9324409c77...HEAD --stat; cat .sdlc/work/633-*/intent.md; ls .sdlc/work/633-*/ .sdlc/work/633-*/build; cat .sdlc/work/633-*/checks.md
Exit: 1
Output:
      skill words them (read from `skills/idea/SKILL.md`'s quoted lines, `<id>` filled with a sample
      id), and fails on the grill offer's line. So a change to either question's wording fails the
      gate, not a paid run.
    - No other case or grader changes. Checking the case passes is a paid run, `factory.py cases`, the
      landing's, never this build's.
    .sdlc/work/633-idea-case-passes-its-own-endings/:
    build
    decision.md
    findings.md
    intent.md
    reviews
    runs

    .sdlc/work/633-idea-case-passes-its-own-endings/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    (eval):1: no matches found: .sdlc/work/633-*/checks.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/633-idea-case-passes-its-own-endings; git diff 630a48cb1afba810d0666be111c78b9324409c77...HEAD -- evals tests; head -20 .sdlc/work/633-*/build/round-1.gate.md; grep -n "Append this idea" skills/idea/SKILL.md
Exit: 0
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 238fcaa3883d925f6617e18b7718160db4f1abc0
    Changed: d279966cca70d7fef20c4c0f46f3bb30acce559d0e9592a1de5fc5ff80419b5e
    Remote: round_remote
    Build: 59f2589a17f42e8b
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 461.7
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:retro
    203:> `Append this idea to .sdlc/work/inbox.md as <id> and commit it as "File <id>"? (yes / edit it / no)`
    207:> `Append this idea to .sdlc/work/inbox.md as <id>, commit it as "File <id>" and keep its notes, uncommitted, in .sdlc/reports/notes/<id>.md? (yes / edit it / no)`

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/633-idea-case-passes-its-own-endings; SDLC_CPUS=1 uv run --group dev pytest tests/test_evals.py -q -k "idea" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    .......                                                                  [100%]
    7 passed, 58 deselected in 0.41s

