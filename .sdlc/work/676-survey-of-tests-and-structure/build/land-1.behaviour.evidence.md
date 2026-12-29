# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1983a719-e479-4e1f-b48b-4725b6e74da0
Task: land-review

### Call 1

Command:
    git diff --stat 8e3e61942ed74f90c746d7acaec6b9f4c0edf673...HEAD | tail -20; ls .sdlc/work/676-survey-of-tests-and-structure .sdlc/work/676-survey-of-tests-and-structure/build 2>/dev/null
Exit: 0
Output:
    checks.md
    decision.md
    decisions.md
    findings.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

    .sdlc/work/676-survey-of-tests-and-structure/build:
    base-shots.md
    land-1.gate.md
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md

### Call 2

Command:
    cat .sdlc/work/676-survey-of-tests-and-structure/checks.md; cat .sdlc/work/676-survey-of-tests-and-structure/build/round-1.gate.md | head -30; cat .sdlc/work/676-survey-of-tests-and-structure/build/land-1.gate.md | head -20; grep -n "survey" scripts/sdlc.py | head -30
Exit: 0
Stages: 0 0
Output:
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 470.8
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
    146:    "survey", "survey-report", "board",
    393:        # its Tests table keeps, which `survey` ranks test files by. The format, never the runner,
    12436:    "survey",
    12438:    "from git, with /sdlc:survey's question, as JSON; writes nothing and runs no host command",
    12444:def cli_survey(root: Path, home: Path, args) -> int:
    12445:    return retro.cmd_survey(root, args.tests, args.code, args.unit, args.paths)
    12449:    "survey-report",
    12450:    "a fresh path for /sdlc:survey's report under .sdlc/reports/, which ignores itself; writes "
    12453:def cli_survey_report(root: Path, home: Path, args) -> int:
    12454:    return retro.cmd_survey_report(root)

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py survey 2>&1 | head -60; echo EXIT $?; uv run --quiet --script scripts/sdlc.py survey-report 2>&1 | head; git status --short | head
    # checks
    sh -e -c "$(sed -n '/^## survey-skill-says-its-rules/,/^## pruning/p' .sdlc/work/676-survey-of-tests-and-structure/checks.md | sed -n '/^```sh/,/^```$/p' | sed '1d;$d')" >/dev/null 2>&1; echo c1 $?
    sh -e -c "$(sed -n '/^## pruning-pass-retired/,$p' .sdlc/work/676-survey-of-tests-and-structure/checks.md | sed -n '/^```sh/,/^```$/p' | sed '1d;$d')"; echo c2 $?
Exit: 0
Output:
          "later": 7,
          "path": true,
          "loads": [
            "check.sh",
            "plugins/factory/scripts/factory.py",
            "scripts/board.py",
            "scripts/sdlc.py"
          ]
        }
    EXIT 0
    {"report": ".sdlc/reports/survey-2026-12-30-1.md"}
     M .sdlc/work/676-survey-of-tests-and-structure/build/land-accept.md
     M .sdlc/work/676-survey-of-tests-and-structure/runs/land-step.md
     M .sdlc/work/676-survey-of-tests-and-structure/runs/land-times.jsonl
     M .sdlc/work/676-survey-of-tests-and-structure/runs/machine-use.jsonl
     M .sdlc/work/676-survey-of-tests-and-structure/runs/reviewer-behaviour.sessions
     M .sdlc/work/676-survey-of-tests-and-structure/runs/session-start.jsonl
    ?? .sdlc/work/676-survey-of-tests-and-structure/build/land-1.gate.md
    c1 0
    c2 0

