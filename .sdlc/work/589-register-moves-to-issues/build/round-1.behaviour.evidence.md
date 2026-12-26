# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ef4ae74e-3f5f-49d7-bf10-b07ff0a96468
Task: review

### Call 1

Command:
    cd .sdlc/work/589-register-moves-to-issues && ls; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
    1e0e9aec Close 585-triage-adopts-the-filed-issue
    912a2297 Triage on the issue register adopts the filed issue, never copies it
    8470496b File 2026-12-26-37
    568d2257 Close 606-real-skip-review-cases
     AGENTS.md                      |  14 +-
     docs/FEATURES.md               |   2 +-
     docs/PROCESS.md                |  28 ++-
     docs/REFERENCE.md              |  26 ++-
     scripts/closing.py             |  84 +++++++--
     scripts/register_github.py     |  99 ++++++++++-
     scripts/run_records.py         |  28 ++-
     scripts/sdlc.py                | 395 +++++++++++++++++++++++++++++++++++++++--
     skills/setup/SKILL.md          |  16 +-
     tests/test_factory_seed.py     |   3 +
     tests/test_modules.py          |  11 +-
     tests/test_record_lifecycle.py |  18 +-
     tests/test_register_github.py  |   4 +-
     tests/test_retro.py            |   2 +-
     tests/test_skills.py           |   4 +-
     15 files changed, 673 insertions(+), 61 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/589-register-moves-to-issues && git status --short | head; ls tests | grep -i move; ls skills/setup; grep -n "register" scripts/sdlc.py | grep -n "add_parser\|cmd_register\b" | head
Exit: 0
Stages: 0 1 0
Output:
     M AGENTS.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/register_github.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/setup/SKILL.md
     M tests/test_factory_seed.py
    test_register_move.py
    drafts.md
    pull-request.md
    register.md
    SKILL.md
    tune.md

### Call 3

Command:
    uv run --group dev pytest tests/test_register_move.py -q -n ${SDLC_CPUS:-2} 2>&1 | tail -15; cat skills/setup/register.md | head -40; uv run --quiet --script scripts/sdlc.py register --to github --check 2>&1 | head -20
Exit: 0
Stages: 1 0
Output:
    ## After the yes

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py register --to github --approved <approves>
    {
      "subject": "Move the register to GitHub issues",
      "land": "local",
      "entries": [],
      "already": [],
      "notes": [],
      "config": "",
      "refusals": [
        "run it from the main checkout (<path-to-clone>), not a change's worktree"
      ],
      "question": null,
      "preview": null,
      "approves": null,
      "sha": null
    }

### Call 4

Command:
    f(){ tr -s '[:space:]' ' ' < "$1" | grep -qF "$2" && echo ok || echo "MISSING: $2"; }
    f skills/setup/register.md 'sdlc.py register --to github --check'
    f skills/setup/register.md 'sdlc.py register --to github --approved <approves>'
    f skills/setup/SKILL.md '"${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py register *)'
    f skills/setup/SKILL.md 'register.md'
    f skills/setup/SKILL.md 'the argument `tune` or `register`'
    sed -n '/^READ_ONLY = (/,/^)/p' scripts/sdlc.py | grep -cF '"register"'
    f docs/REFERENCE.md 'Moving a register to GitHub issues: `/sdlc:setup register`.'
    f docs/REFERENCE.md '`Move the register to GitHub issues`'
    f docs/REFERENCE.md '`sdlc-register-<hex7>`, through a pull request'
    f docs/REFERENCE.md 'stay local: the move posts none'
    f AGENTS.md "a setup refresh's or a register move's own branch alone"
    f AGENTS.md 'sets the backend and removes the file together'
Exit: 0
Output:
    ok
    ok
    ok
    ok
    ok
    0
    ok
    ok
    ok
    ok
    ok
    ok

