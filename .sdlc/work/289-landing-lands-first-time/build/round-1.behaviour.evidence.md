# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cd80fd8a-d388-4fbc-a6cc-cc194d043ee3
Task: review

### Call 1

Command:
    cd .sdlc/work/289-landing-lands-first-time && ls && cat intent.md && cat spec.md 2>/dev/null | head -80 && cat checks.md decisions.md 2>/dev/null; cat build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: FAIL
    Command: ./check.sh
    Build: e4cae998537dc9fa
    Exit: 1
    Seconds: 362.0
    Waited: 77.2
    Tree: unchanged

    Last 80 lines of its output:

        >       assert cfg == {
                    "reviewers": FULL,
                    "rounds": 3,
                    "light": {"reviewers": ["code"], "rounds": 2, "chosen": False},
                    "models": {},
                    "mode": "auto",

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/289-landing-lands-first-time && grep -n "^## Attempt\|^Verdict\|^GATE" .sdlc/work/289-landing-lands-first-time/build/round-1.gate.md; for p in "behind" "fix" "land_resolution or replay"; do :; done; uv run --group dev pytest -q -n auto tests/test_land.py tests/test_train.py -k "behind or replay or resolution or fix or rewrap" 2>&1 | tail -8
Exit: 0
Output:
    1:GATE: PASS
    3:## Attempt 1
    5:Verdict: FAIL
    96:## Attempt 2
    98:Verdict: PASS
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...................................................                      [100%]
    51 passed in 95.08s (0:01:35)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/289-landing-lands-first-time && grep -c "joins lines first" templates/checks.md plugins/factory/agents/builder.md; tr '\n' ' ' < plugins/factory/agents/reviewer-test.md | tr -s ' ' | grep -c 'a rewrap breaks it while the text is still there'; grep -nE '^behind = 20 +#' plugins/factory/README.md; grep -c 'runs/land-resolution' plugins/factory/README.md; grep -c '\[land\] behind' docs/REFERENCE.md; grep -c 'and `behind`, how' plugins/factory/scripts/factory.py; grep -c 'batch, moves or behind = a whole number' plugins/factory/scripts/factory.py; tr '\n' ' ' < plugins/factory/README.md | tr -s ' ' | grep -c '`--fix`, once for each change'; f=plugins/factory/skills/land/SKILL.md; tr '\n' ' ' < $f | tr -s ' ' | grep -c 'a fix to one change'; tr '\n' ' ' < $f | tr -s ' ' | grep -c 'a fix for one or more changes'; tr '\n' ' ' < $f | tr -s ' ' | grep -cF 'one `--fix <NNN>=R<n>` to `--begin` for each change'
Exit: 0
Output:
    templates/checks.md:1
    plugins/factory/agents/builder.md:1
    1
    671:behind = 20                                # commits behind the base branch before land-check
    1
    1
    2
    1
    1
    0
    1
    1

