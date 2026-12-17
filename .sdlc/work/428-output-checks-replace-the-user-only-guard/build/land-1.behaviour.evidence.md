# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c32e10b8-e431-4a0f-960e-38fc051b5c34
Task: land-review

### Call 1

Command:
    ls .sdlc/work/428-output-checks-replace-the-user-only-guard/ && cat .sdlc/work/428-output-checks-replace-the-user-only-guard/intent.md | head -60 && git diff b79177860c7d6e91fd816b56f852c1afe6c8e45a...HEAD --stat
Exit: 0
Output:
     tests/test_folder_ignores.py                       |   7 +-
     tests/test_guard.py                                | 662 ---------------------
     tests/test_host_cases.py                           |   6 +-
     tests/test_land.py                                 |   3 +-
     tests/test_metrics.py                              |  97 ++-
     tests/test_output_checks.py                        | 478 +++++++++++++++
     tests/test_push.py                                 |   3 +-
     tests/test_readiness.py                            |  20 +
     tests/test_register_lands.py                       |   5 +-
     tests/test_resolve.py                              |   5 +-
     tests/test_retro.py                                |  62 ++
     tests/test_sdlc.py                                 |  34 +-
     tests/test_setup_lifecycle.py                      |  15 +
     tests/test_ship_ledger.py                          |   6 +-
     tests/test_ship_marker.py                          |   6 +-
     tests/test_ship_rounds.py                          |   6 +-
     tests/test_skills.py                               |  16 +-
     tests/test_train.py                                |   8 +-
     tests/test_windows.py                              |   1 -
     86 files changed, 3754 insertions(+), 1462 deletions(-)

### Call 2

Command:
    D=.sdlc/work/428-output-checks-replace-the-user-only-guard; cat $D/checks.md; sed -n 1,200p $D/spec.md | head -170; head -30 $D/build/round-1.gate.md; cat hooks/hooks.json
Exit: 0
Output:
    cat: .sdlc/work/428-output-checks-replace-the-user-only-guard/checks.md: No such file or directory
    sed: .sdlc/work/428-output-checks-replace-the-user-only-guard/spec.md: No such file or directory
    head: .sdlc/work/428-output-checks-replace-the-user-only-guard/build/round-1.gate.md: No such file or directory
    {
      "description": "One hook. At a session's start, says once when a newer sdlc release is out than this repo runs, else when this repo's setup has something to draft: advisory, it updates nothing, checks the network at most once a day, and p
      "hooks": {
        "SessionStart": [
          {
            "matcher": "startup",
            "hooks": [
              {
                "type": "command",
                "command": "uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/sdlc.py update --hook",
                "timeout": 30
              }
            ]
          }
        ]
      }
    }

### Call 3

Command:
    D=.sdlc/work/428-output-checks-replace-the-user-only-guard; cat $D/checks.md; sed -n 1,166p $D/spec.md; head -20 $D/build/round-1.gate.md
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 755c040db02178a2
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 447.1
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish

### Call 4

Command:
    test ! -e scripts/guard.py && test ! -e tests/test_guard.py && ! grep -q PreToolUse hooks/hooks.json && ! git grep -n -e 'guard\.py' -e 'user-only guard' -- ':!.sdlc/work' ':!.sdlc/retros'; echo rc=$?
Exit: 0
Output:
    rc=0

### Call 5

Command:
    tr -s '[:space:]' ' ' < guide/process.md | grep -qF "A plain request is the person's consent to the step it names" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '**Output checks.** A plain request is your consent' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'The plugin ships one hook' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '**Output checks: `artifact_gaps()`.**' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "The plugin's one hook is in" && grep -qF '**`output checks`**' docs/FEATURES.md && grep -qF '**`Sdlc-ByHand`**' docs/FEATURES.md && ! grep -q 'scripts/guard.py' docs/CONTRIBUTING.md && tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF 'the script checks what each step publishes or commits'; echo rc=$?
Exit: 0
Output:
    rc=0

### Call 6

Command:
    uv run --group dev pytest tests/test_output_checks.py -q -n "${SDLC_CPUS:-2}" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......................................                                  [100%]
    39 passed in 37.49s

### Call 7

Command:
    S=$(mktemp -d) && cd $S && git init -q . && git commit -q --allow-empty -m i && mkdir -p .sdlc/work/001-x docs && printf -- '---\nid: 001\nslug: x\ntier: 1\nstage: intent\n---\n\n# 001 — x\n\n## Problem\n\nP\n\n## Outcome\n\nO\n\n## Approach\n\nA\n' > .sdlc/work/001-x/intent.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/428-output-checks-replace-the-user-only-guard/scripts/sdlc.py sync 001-x; echo rc=$?
Exit: none (PreToolUse:Bash hook error: `sdlc.py sync` is a step of /sdlc:intent or /sdlc:ship or /sdlc:spec or /sdlc:triage, a skill only the person starts. Ask the person to start /sdlc:intent or /sdlc:ship or /sdlc:spec or /sdlc:triage themselves; n)
Output:
    PreToolUse:Bash hook error: `sdlc.py sync` is a step of /sdlc:intent or /sdlc:ship or /sdlc:spec or /sdlc:triage, a skill only the person starts. Ask the person to start /sdlc:intent or /sdlc:ship or /sdlc:spec or /sdlc:triage themselves; n

