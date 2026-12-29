# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f47778a5-a977-45e3-b790-6f5611d81088
Task: review

### Call 1

Command:
    cd .sdlc/work/676-survey-of-tests-and-structure && ls; cat intent.md; ls build; cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null; git status --short | head; git log --oneline -5
Exit: 0
Output:
    ```sh
    grep -rlzE 'pruning[[:space:]]+pass' skills docs scripts AGENTS.md README.md .sdlc/config.toml | wc -l | grep -qx ' *0'
    grep -qzE '\|[[:space:]]+`/sdlc:survey`[[:space:]]+\|' README.md
    grep -qzE '`review-pr`,[[:space:]]+`survey`,[[:space:]]+and[[:space:]]+the[[:space:]]+factory' AGENTS.md
    ```
     M ../../config.toml
     M ../../../AGENTS.md
     M ../../../README.md
     M ../../../docs/FEATURES.md
     M ../../../docs/PROCESS.md
     M ../../../docs/REFERENCE.md
     M ../../../scripts/indicators.py
     M ../../../scripts/retro.py
     M ../../../scripts/sdlc.py
     M ../../../skills/retro/SKILL.md
    487fccec Close 674-retro-figures-name-code-and-keep-test-time
    32ba7f70 The retrospective's figures name code and keep test time
    9314e063 Close 675-seed-filters-say-where-each-seed-is
    e737146d The board's seed filters say where each seed has got to
    e25975c3 Close 672-close-and-retro-read-committed-text-once

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/676-survey-of-tests-and-structure && grep -n "survey" scripts/sdlc.py | head -30; grep -n -iE "^#|R1:|R2:|R3:|R5" .sdlc/work/676-*/spec.md | head -60
Exit: 0
Stages: 0 0
Output:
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
    9:# 676 — A survey of tests and structure the retrospective points at · spec
    16:## Requirements
    68:5. R5. **The script words the question and the preview.** `question` names the clusters, whether
    169:## Design
    262:## Contracts touched
    316:## Alternatives rejected
    378:## Verification

### Call 3

Command:
    sed -n 16,120p .sdlc/work/676-*/spec.md; sed -n 378,420p .sdlc/work/676-*/spec.md
Exit: 0
Output:
      - `git status` is unchanged afterwards.

      With `--unit lines`, three `scripts/…::…` units are ranked, each with its `paid_by` and
      co-change files.
    - `uv run --quiet --script scripts/sdlc.py survey-report` prints a fresh
      `.sdlc/reports/survey-<today>-1.md`, and `git status --ignored` shows `.sdlc/reports/` as
      ignored.
    - `factory.py accept 676` (or ship's rerun) passes the `checks.md` sections
      `survey-skill-says-its-rules` and `pruning-pass-retired`.
    - **The person's:** one real run of `/sdlc:survey` in a session. It costs about 15 agent runs at
      the default size, a paid model call each. It confirms three things:
      - `Agent(Explore)` in the skill's `allowed-tools` spawns without a prompt, since Claude Code's
        docs give no `Agent(<type>)` form for that list. Read the docs page alongside the run.
      - Each checker's verdicts and corrected figures reach the report.
      - The `/sdlc:idea` lines print and nothing is filed.

      After the next retrospective commits a Tests table and the `test processes` rows, a run with
      `--unit "test processes"` should read `_changed_with_fork` and `_config_at` among its units.
      That is the person's to run, and its result is evidence for the next retrospective, not a
      check here.

### Call 4

Command:
    git status --short >/tmp/before.txt; S="uv run --quiet --script scripts/sdlc.py"; $S survey | head -c 3500; echo; echo ---; $S survey --unit lines | head -c 3000; echo ---; $S survey-report; git status --short > /tmp/after.txt; diff /tmp/before.txt /tmp/after.txt && echo same; git status --ignored --short | grep reports; ls .sdlc/reports 2>/dev/null; rm -f .sdlc/reports/survey-2026-12-30-1.md
Exit: 0
Output:
    (eval):1: no such file or directory: uv run --quiet --script scripts/sdlc.py

    ---
    (eval):1: no such file or directory: uv run --quiet --script scripts/sdlc.py
    ---
    (eval):1: no such file or directory: uv run --quiet --script scripts/sdlc.py
    same
    !! .sdlc/reports/
    notes.md
    shots

### Call 5

Command:
    S() { uv run --quiet --script scripts/sdlc.py "$@"; }; S survey | head -c 3500; echo; echo ---; S survey --unit lines | head -c 3500; echo ---; S survey-report; echo exit $?; git status --short > /tmp/after.txt; diff /tmp/before.txt /tmp/after.txt && echo same; ls .sdlc/reports
Exit: 0
Output:
          "symbol": "loop_state",
          "changes": 2,
          "lines_changed": 51,
          "lines": 809,
          "co_change": [],
          "paid_by": []
        }
      ],
      "units": [
        {
          "unit": "commits",
          "rows": 96
        },
        {
          "uni---
    {"report": ".sdlc/reports/survey-2026-12-30-1.md"}
    exit 0
    same
    notes.md
    shots

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py survey --unit lines | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['cost'],d['runs'],d['question'],d['ranked_by']);print(d['preview'][:600])"; git status --short | diff - /tmp/before.txt && echo clean; ls <path-to-clone>/.sdlc/reports | head; wc -c skills/survey/SKILL.md; sh -c 'set -e; cd .; '"$(sed -n '/^```sh/,/^```/p' .sdlc/work/676-*/checks.md | sed '/^```/d' | sed -n 1,17p | tr '\n' ';')" ; echo grepexit $?
Exit: 0
Output:
    {'tests': 'unmeasured: the last report holds no Tests table, so the test files are the drifted ones; set retro.test_times to time them', 'code': 'rows'} 14 Survey 3 test files (tests/test_defaults.py, tests/test_train_lifecycle.py, tests/te
    Report: .sdlc/retros/2026-12-24.md, 2026-12-24, 6 days old
    Test files, drifted:
    - tests/test_defaults.py: drifted since 652-checks-written-to-run-unattended, in 11 later changes; loads plugins/factory/scripts/factory.py, scripts/sdlc.py
    - tests/test_train_lifecycle.py: drifted since 651-reviews-run-where-they-catch, in 8 later changes; loads check.sh, plugins/factory/scripts/factory.py, plugins/factory/scripts/landing.py, plugins/factory/scripts/patch_round.py, plugins/fac
    - tests/test_
    clean
    autopilot
    bugs-2026-12-04-batch.md
    bugs-2026-12-04-train.md
    cases-2026-11-13-1
    cases-2026-11-13-10
    cases-2026-11-13-2
    cases-2026-11-13-3
    cases-2026-11-13-4
    cases-2026-11-13-5
    cases-2026-11-13-6
        5667 skills/survey/SKILL.md
    grepexit 0

