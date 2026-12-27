# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0ecaf45f-3555-4290-ac8a-aadc4bada424
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/616-factory-tunes-its-settings; ls .sdlc/work/616-factory-tunes-its-settings .sdlc/work/616-factory-tunes-its-settings/build; cat .sdlc/work/616-factory-tunes-its-settings/spec.md | head -120; git diff --stat 1ea9d32dee7ac9f631e78b2fb220368703fa36ff...HEAD
Exit: 0
Output:
     .../616-factory-tunes-its-settings/runs/step.md    |    6 +
     .sdlc/work/616-factory-tunes-its-settings/spec.md  |  210 ++
     AGENTS.md                                          |   20 +-
     docs/CONTRIBUTING.md                               |    1 +
     docs/FEATURES.md                                   |    1 +
     docs/PROCESS.md                                    |    2 +
     plugins/factory/MACHINE.md                         |    3 +
     plugins/factory/README.md                          |   32 +-
     plugins/factory/scripts/factory.py                 |   73 +-
     plugins/factory/scripts/tuning.py                  |  418 +++
     plugins/factory/skills/tune/SKILL.md               |  103 +
     plugins/factory/skills/tune/pr.md                  |   34 +
     scripts/retro.py                                   |    1 +
     scripts/run_records.py                             |    5 +-
     tests/test_factory_tune.py                         |  560 ++++
     tests/test_modules.py                              |   23 +-
     tests/test_retro.py                                |   14 +
     tests/test_skills.py                               |    5 +-
     tests/test_windows.py                              |    1 +
     59 files changed, 5362 insertions(+), 20 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/616-factory-tunes-its-settings; cat .sdlc/work/616-factory-tunes-its-settings/checks.md; sed -n 1,40p .sdlc/work/616-factory-tunes-its-settings/build/round-1.gate.md; cat .sdlc/work/616-factory-tunes-its-settings/build/land-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    Seconds: 653.5
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/616-factory-tunes-its-settings; uv run --quiet --script plugins/factory/scripts/factory.py tune 2>&1 | head -c 3000; echo EXIT ${PIPESTATUS[0]}; git status --porcelain | head
Exit: 0
Stages: 0 0
Output:
    {"window": {"changes": 30, "of": 30, "factory": 29, "by_hand": 1, "first": "606-real-skip-review-cases", "last": "623-newest-notes-and-ready-at-begin"},
    "keys": [
    {"key": "reviewers", "value": ["code", "security", "test", "behaviour"], "default": ["code", "security", "test", "behaviour"], "set": false, "guards_review": true, "figures": [{"figure": "code: CHANGE lines asked for, dropped and kept", "va
    {"key": "rounds", "value": 3, "default": 3, "set": false, "guards_review": true, "figures": [{"figure": "review rounds per change", "value": {"median": 1, "p85": 2}, "n": 19, "of": "changes"}, {"figure": "changes that reached the rounds set
     M .sdlc/work/616-factory-tunes-its-settings/build/land-accept.md
     M .sdlc/work/616-factory-tunes-its-settings/runs/land-step.md
     M .sdlc/work/616-factory-tunes-its-settings/runs/land-times.jsonl
     M .sdlc/work/616-factory-tunes-its-settings/runs/machine-use.jsonl
     M .sdlc/work/616-factory-tunes-its-settings/runs/reviewer-behaviour.sessions
     M .sdlc/work/616-factory-tunes-its-settings/runs/session-start.jsonl
    ?? .sdlc/work/616-factory-tunes-its-settings/build/land-1.gate.md

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/616-factory-tunes-its-settings; SDLC_FACTORY_AGENT_SESSION=1 uv run --quiet --script plugins/factory/scripts/factory.py tune --commit --check; echo EXIT $?; uv run --quiet --script plugins/factory/scripts/factory.py tune | python3 -c "
    import sys,json;d=json.loads(sys.stdin.read());print(len(d['keys']),d['max_runs'],d['warnings']);print([k['key'] for k in d['keys']][:60]);print([ (k['key'],k.get('note')) for k in d['keys'] if k.get('note')]);print(d['overall'])" | head -c 2500; cat plugins/factory/skills/tune/SKILL.md plugins/factory/skills/tune/pr.md
Exit: 0
Output:
    ## Step 3

    After the `Edit`, run the commit with that key, never one from an earlier question or one nobody
    answered:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tune --commit --approved <approves>
    ```

    - Exit 0 with `state` `proposed`: the pull request is open and waiting, and the file here is as the
      base branch has it again.
    - Exit 0 with `state` `merged`: it is in the base branch here, and nothing was committed.
    - Exit 1: a step refused, with `done` saying what was. A rerun goes on from there.

    ## Step 4

    Give `pr.url`, its approvals and checks, and `then` as printed, in place of the commit's `sha`.
    With `auto_merge` `false`, give `why`, and that a person merges it on GitHub with *Rebase and
    merge*. Say the edit reaches every factory run once it has merged and `/sdlc:setup` has run again.

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/616-factory-tunes-its-settings; r=$(tr -s '[:space:]' ' ' < plugins/factory/README.md); m=$(tr -s '[:space:]' ' ' < plugins/factory/MACHINE.md); printf '%s' "$r" | grep -c '### Tuning the settings'; printf '%s' "$r" | sed -n 's/.*### Tuning the settings\(.*\)## Autopilot.*/\1/p' | grep -oF -e '`/sdlc-factory:tune`' -e '`factory.py tune`' -e '--commit`' | sort -u; printf '%s' "$m" | grep -cF '`/sdlc-factory:tune` puts `[machine] slots`'; uv run --quiet --script plugins/factory/scripts/factory.py tune --commit --check; echo EXIT $?
Exit: 0
Output:
    1
    --commit`
    `/sdlc-factory:tune`
    `factory.py tune`
    1
    {
      "refusals": [
        "tune --commit is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"
      ]
    }
    EXIT 1

