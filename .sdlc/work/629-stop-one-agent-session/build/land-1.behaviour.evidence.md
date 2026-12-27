# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d4236338-01d2-4ba9-89d3-05c7b9cb6925
Task: land-review

### Call 1

Command:
    ls .sdlc/work/629-stop-one-agent-session .sdlc/work/629-stop-one-agent-session/build; cat .sdlc/work/629-stop-one-agent-session/intent.md; git diff b23e2cffbd1fd90de6f7bc24ad40ba74ea329105...HEAD --stat
Exit: 0
Output:
     .sdlc/work/629-stop-one-agent-session/runs/step.md |    6 +
     .sdlc/work/629-stop-one-agent-session/spec.md      |  127 +
     plugins/factory/README.md                          |   35 +-
     plugins/factory/scripts/autopilot.py               |    4 +-
     plugins/factory/scripts/factory.py                 |  442 ++-
     plugins/factory/scripts/run_state.py               |   28 +-
     plugins/factory/skills/build/SKILL.md              |   15 +-
     plugins/factory/skills/build/rerun.md              |   21 +-
     plugins/factory/skills/build/words.md              |   20 +-
     scripts/run_records.py                             |    6 +
     tests/factory_helpers.py                           |   19 +
     tests/in_process.py                                |   16 +-
     tests/test_autopilot.py                            |    8 +
     tests/test_factory_agent.py                        |    7 +-
     tests/test_factory_stop.py                         |  628 ++++
     tests/test_machine.py                              |    7 +
     tests/test_modules.py                              |    6 +-
     tests/test_skills.py                               |   22 +-
     tests/test_stage_lifecycle.py                      |    2 +-
     65 files changed, 6521 insertions(+), 62 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/629-stop-one-agent-session/.sdlc/work/629-stop-one-agent-session && cat spec.md checks.md build/round-1.gate.md build/land-1.gate.md; cat reviews/round-1/behaviour.md decisions.md
Exit: 0
Output:
    kind: spec
    created: 2026-12-27
    updated: 2026-12-27
    ---

    # 629 — Stop one running agent session · spec

    > Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
    > list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    R1. `factory.py stop <NNN> [--role <role>]` ends the one live agent session it names on that change. It writes a stop request for that session. The running `factory.py agent` checks for that request at least once every `STOP_POLL` (1 s) and

    R2. The stopped `agent` exits 1. Its JSON names the change, task, role and session, and its `problem` begins with `stopped by the person` (`PERSON_STOPPED`). On exit its machine hold, its busy lock, its session record and its stop request a

    ...
    </persisted-output>

### Call 3

Command:
    cat build/land-1.gate.md build/round-1.gate.md; cat checks.md; cat reviews/round-1/behaviour.md; sed -n 1,60p spec.md | cut -c1-600
Exit: 0
Stages: 0 0
Output:
    R9. Nothing else is stopped. A `gate`, `check` or `precheck` holding the change's busy lock has no session record, so `stop` refuses and the step runs on. Another change's session runs on. With two reviewers running, `stop --role <one>` end

    R10. `stop` signals no process. It runs no subprocess, calls no `os.kill`, `killpg` or `claude stop`, and reads no pid. Only the `agent` that started the `claude` child ends it. Test: a source scan of `cmd_stop()` and what it calls in `fact

    R11. The agent ends its child the same way on every platform. On POSIX it sends `SIGINT` to the `claude` child, waits `STOP_GRACE`, then calls `kill()`. On Windows it calls `terminate()`. Either way it reads the stream written so far. `sign

    R12. The three-hour timeout behaves as before, now checked inside the same poll: past `run_records.AGENT_TIMEOUT` the child is killed and `_claude()` returns exit 124 with the same problem text and no figures. Test: `AGENT_TIMEOUT` patched

    R13. No skill grants the stop. No skill's `allowed-tools` holds a rule matching `factory.py stop`. The build skill's allowed-tools hold `factory.py rerun *`, which `rerun.md` uses. Test: in `tests/test_skills.py`, on the shape of `test_setu

    R14. When `_busy()` sweeps a change's dead locks older than `BUSY_STALE`, it also removes session records and stop requests whose token's lock is gone, and never one whose lock is held. Test: a dead and a held token side by side.

    R15. The build skill says how the person's stop is run and spent: `checks.md` section `## The build skill runs the person's stop on their word`. It checks four things:
    - `words.md` has a section for the person's words to stop a change's agent. It names `factory.py stop <NNN> [--role <role>]` in prose, never in a bash block, and says no rule grants it, so the harness asks them first. It says the supervisor
    - `SKILL.md`'s pointer to `rerun.md` names `stopped`.
    - `rerun.md`'s Step 3 runs `factory.py rerun <NNN>` after a yes on a `start` that gave `stopped`, before step 2.
    - `words.md` says a direction told before the rerun reaches the stopped role at its next step.

    R16. The factory README covers the stop: `checks.md` section `## The factory README names the stop`. *Mechanism* names `stop` and `rerun`, the session record and stop request in the git common dir, and `runs/stopped-by-person.md`. *Autopilo

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/629-stop-one-agent-session && echo $SDLC_CPUS; uv run --group dev pytest tests/test_factory_stop.py -q -p no:cacheprovider 2>&1 | tail -5; uv run --group dev pytest tests/test_skills.py -k stop -q 2>&1 | tail -3; uv run --quiet --script plugins/factory/scripts/factory.py stop 629 2>&1 | tail -3; echo exit $?
    # checks mimic read-only (grep only)
    d=plugins/factory/skills/build; grep -c 'Words to stop a change' $d/words.md; grep -c 'Autopilot never spends a person' plugins/factory/README.md
Exit: 0
Output:
    1
    ...................                                                      [100%]
    19 passed in 13.11s
    ...............................                                          [100%]
    31 passed, 677 deselected in 0.30s
        "stop is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"
      ]
    }
    exit 0
    1
    0

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/629-stop-one-agent-session && r=plugins/factory/README.md; auto=$(awk '/^## Autopilot/{f=1; next} /^## /{f=0} f' "$r" | tr -s '[:space:]' ' '); printf '%s' "$auto" | grep -cF 'Autopilot never spends a person'; mech=$(awk '/^## Mechanism/{f=1; next} /^## /{f=0} f' "$r" | tr -s '[:space:]' ' '); for p in '`stop <NNN> [--role <role>]`' '`rerun <NNN>` spends the record' 'a session record beside its busy lock in the git common dir' '`sdlc-factory-session-<change>.<token>.json`' '`sdlc-factory-stop-<change>.<token>.json`' '`runs/stopped-by-person.md`'; do printf '%s' "$mech" | grep -cF "$p"; done
    d=plugins/factory/skills/build; words=$(tr -s '[:space:]' ' ' < $d/words.md); for p in '## Words to stop a change' 'run `factory.py stop <NNN> [--role <role>]`' 'No rule of this skill grants it, so the harness asks the person before it runs' 'Never run it on your own reading of a session' 'read the script once (step 2) so the stop is recorded as the person' 'reaches the stopped role at its next step'; do printf '%s' "$words" | grep -cF "$p"; done
    skill=$(tr -s '[:space:]' ' ' < $d/SKILL.md); printf '%s' "$skill" | grep -cF '`reask`, `stopped` or `fable`,** read `rerun.md`'
    step3=$(awk '/^## Step 3/{f=1} f' $d/rerun.md | tr -s '[:space:]' ' '); printf '%s' "$step3" | grep -cF 'gave `stopped`,** the yes approved running the stopped step again: after the yes and before step 2'; printf '%s' "$step3" | grep -cF '/scripts/factory.py rerun <NNN> ``` '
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
    1
    1
    1
    1
    1
    1
    1
    1

