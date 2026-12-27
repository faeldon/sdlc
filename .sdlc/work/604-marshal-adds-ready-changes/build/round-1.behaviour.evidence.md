# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 388d6311-7af5-4d88-9289-eb385ea18d77
Task: review

### Call 1

Command:
    cd .sdlc/work/604-marshal-adds-ready-changes && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 626.0s, ended 2026-12-27T02:27:16Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 0a208daec90607f936507befe55be42f041a6833
    Changed: 9bb21252c925926d82b0234954de473eee148a51d0f00de18627fb283cc60adc
    Remote: round_remote
    Build: dd378957014d8d23
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/604-marshal-adds-ready-changes && for p in "plugins/factory/agents/marshal.md|ADD: <change>" "plugins/factory/agents/marshal.md|a clear, newly ready one" "plugins/factory/README.md|ADD: <change>: <outcome>" "plugins/factory/README.md|by=auto joined=mid-train" "plugins/factory/README.md|run_records.train_next()" "plugins/factory/skills/land/resume.md|exit JSON's \`joined\`" "docs/REFERENCE.md|Sdlc-Landed: by=auto joined=mid-train" "scripts/metrics.py|carries \`joined=mid-train\` right after"; do f=${p%%|*}; s=${p#*|}; tr -s '[:space:]' ' ' < $f | grep -qF -- "$s" && echo OK $f || echo MISS $f "$s"; done
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_train.py tests/test_land.py tests/test_status.py tests/test_train_lifecycle.py -k "add or joined or joins or next or lifecycle or garbled or marshal or ruling" 2>&1 | tail -8
Exit: 0
Output:
    OK plugins/factory/agents/marshal.md
    OK plugins/factory/agents/marshal.md
    OK plugins/factory/README.md
    OK plugins/factory/README.md
    OK plugins/factory/README.md
    OK plugins/factory/skills/land/resume.md
    OK docs/REFERENCE.md
    OK scripts/metrics.py
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 86%]
    ...........                                                              [100%]
    83 passed in 89.20s (0:01:29)

