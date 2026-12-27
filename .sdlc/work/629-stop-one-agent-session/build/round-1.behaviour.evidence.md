# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7c3dd9c4-e4f4-4745-858d-ec86b47ab6ff
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/629-stop-one-agent-session/.sdlc/work/629-stop-one-agent-session && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    ```
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 4e19caa2396b8d76e925fd0e4ccc2782dc7c56bb
    Untracked: 1
    Changed: 11386e19e5a502b16a1ccb8823325f05d5fad10d98e0c35ef73c1e404a84db9f
    Build: 63cf34508157961f
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 513.2s, ended 2026-12-27T07:30:42Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/629-stop-one-agent-session && ls tests | grep -i stop; echo $SDLC_CPUS; uv run --group dev pytest -q tests/test_factory_stop.py -p no:cacheprovider 2>&1 | tail -15; uv run --group dev pytest -q tests/test_skills.py -k stop 2>&1 | tail -3; uv run --group dev pytest -q -m portable -k stop 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    test_factory_stop.py
    1
    .................                                                        [100%]
    17 passed in 9.60s
    ...............................                                          [100%]
    31 passed, 678 deselected in 0.15s
    ........................................................................ [ 87%]
    .....................                                                    [100%]
    160 passed, 5 skipped, 10905 deselected in 20.36s

### Call 3

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py stop 629 2>&1 | head; echo "exit $?"; d=plugins/factory/skills/build; grep -n "Words to stop" $d/words.md; grep -n "stopped" $d/SKILL.md | head -3; grep -n "factory.py rerun" $d/rerun.md; grep -n "stop <NNN>\|rerun <NNN>\|stopped-by-person\|sdlc-factory-session\|sdlc-factory-stop" plugins/factory/README.md | head; grep -n "never spends a person" plugins/factory/README.md
Exit: 0
Output:
    {
      "refusals": [
        "stop is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"
      ]
    }
    exit 0
    48:## Words to stop a change's agent
    89:`stopped` or `fable`,** read `rerun.md`: it says how that run starts, is shown and is run, from Step
    299:`stage`; after the yes on a rerun whose `start` gave `reask` or `stopped`, or a `parked` with
    451:   - **`stop`**: report its `problems` for the change, with the way on that `runs/stopped.md` words,
    79:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py rerun <NNN>
    1454:  runs/stopped-by-person.md     ROLE:, TASK:, ROUND:, SESSION: and AT: of a session you stopped
    2006:Your stop of one running agent session (629) is `stop <NNN> [--role <role>]`, which no skill's
    2008:lock in the git common dir, `sdlc-factory-session-<change>.<token>.json` (its role, task, round
    2010:session it names, `sdlc-factory-stop-<change>.<token>.json`, and waits up to 30 seconds for its
    2016:`runs/stopped-by-person.md` (`ROLE:`, `TASK:`, `ROUND:`, `SESSION:`, `AT:`), which `verdicts`
    2018:question names the step, and after its yes `rerun <NNN>` spends the record with a vouched

### Call 4

Command:
    d=plugins/factory/skills/build; w=$(tr -s '[:space:]' ' ' < $d/words.md); for p in 'run `factory.py stop <NNN> [--role <role>]`' 'No rule of this skill grants it, so the harness asks the person before it runs' 'Never run it on your own reading of a session' 'read the script once (step 2) so the stop is recorded as the person' 'reaches the stopped role at its next step'; do printf '%s' "$w" | grep -cF "$p"; done; s=$(tr -s '[:space:]' ' ' < $d/SKILL.md); printf '%s' "$s" | grep -cF '`reask`, `stopped` or `fable`,** read `rerun.md`'; st=$(awk '/^## Step 3/{f=1} f' $d/rerun.md | tr -s '[:space:]' ' '); printf '%s' "$st" | grep -cF 'gave `stopped`,** the yes approved running the stopped step again: after the yes and before step 2'; printf '%s' "$st" | grep -cF '/scripts/factory.py rerun <NNN> ``` '; awk '/^```/{f=!f; next} f && /factory\.py stop/{bad=1} END{print bad+0}' $d/words.md
    r=plugins/factory/README.md; m=$(awk '/^## Mechanism/{f=1; next} /^## /{f=0} f' $r | tr -s '[:space:]' ' '); for p in '`stop <NNN> [--role <role>]`' '`rerun <NNN>` spends the record' 'a session record beside its busy lock in the git common dir' '`sdlc-factory-session-<change>.<token>.json`' '`sdlc-factory-stop-<change>.<token>.json`' '`runs/stopped-by-person.md`'; do printf '%s' "$m" | grep -cF "$p"; done; awk '/^## Autopilot/{f=1; next} /^## /{f=0} f' $r | tr -s '[:space:]' ' ' | grep -cF 'Autopilot never spends a person'
Exit: 0
Output:
    1
    1
    1
    1
    1
    1
    1
    1
    0
    1
    1
    1
    1
    1
    1
    1

