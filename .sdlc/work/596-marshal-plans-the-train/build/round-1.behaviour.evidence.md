# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 570520ea-99ec-4bed-be9d-8260cef0c0ae
Task: review

### Call 1

Command:
    cd .sdlc/work/596-marshal-plans-the-train && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
        the train stops, or lands a different order or set than a train with no marshal.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: f8f37803f2309c7c6fd3363260794f5bb2459a6a
    Untracked: 4
    Changed: ba6ca723444e9495dbcc5669acaf3c817f303c6b12645421ac424cc19d3c6019
    Build: f1e51d26177e7879
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 560.3s, ended 2026-12-26T14:09:30Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/596-marshal-plans-the-train && sed -n 150,400p .sdlc/work/596-marshal-plans-the-train/spec.md; echo ======; cat .sdlc/work/596-marshal-plans-the-train/checks.md; git status --short | head -30
Exit: 0
Output:
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/resume.md
     M scripts/retro.py
     M scripts/run_records.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_patch_lifecycle.py
     M tests/test_patch_round.py
     M tests/test_prompts.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
     M tests/train_driver.py
    ?? .sdlc/work/596-marshal-plans-the-train/
    ?? plugins/factory/agents/marshal.md
    ?? plugins/factory/prompts/marshal.md
    ?? tests/prompts/marshal-fault.txt
    ?? tests/prompts/marshal-plan.txt

### Call 3

Command:
    f=plugins/factory/agents/marshal.md && t=$(tr -s '[:space:]' ' ' < "$f"); for s in "Land every change the person's yes covers that can land on its terms." "Put back, with why, what can't." "Stop for the person when the call is theirs." "Never land the batch at any cost" "You never edit a file, commit, push or run a step." "checks it before acting on it"; do printf '%s' "$t" | grep -qF "$s" && echo ok || echo "MISSING $s"; done
    r=$(tr -s '[:space:]' ' ' < plugins/factory/README.md); for x in '| `marshal` |' 'the marshal runs on opus, since a train acts on its rulings with no question' 'the `marshal`, a read-only agent, rules where a fixed rule' '`agent --task marshal`, the loop'"'"'s step `marshal`' 'runs/marshal-<k>.md' 'runs/marshal-<k>.checked.md'; do printf '%s' "$r" | grep -qF "$x" && echo ok || echo "README MISSING $x"; done
    s=$(tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md); m=$(tr -s '[:space:]' ' ' < plugins/factory/skills/land/resume.md); step3=${s#*"## Step 3"}; step3=${step3%%"## Step 4"*}; step4=${s#*"## Step 4"}
    printf '%s' "$step3" | grep -qF '**`marshal`**' && echo ok3a; printf '%s' "$step3" | grep -qF '`cause` `marshal`' && echo ok3b; printf '%s' "$step4" | grep -qF '`marshal`' && echo ok4; printf '%s' "$m" | grep -qF 'step `marshal`' && echo okm1; printf '%s' "$m" | grep -qF '`cause` `marshal`, which the loop makes itself' && echo okm2
    d=$(awk '/^def _round_diffs\(/{on=1} on{print} on&&/"""$/{exit}' plugins/factory/scripts/train.py | tr -s '[:space:]' ' ')
    printf '%s' "$d" | grep -qF "by 581's D1, in place of R15's diff from the first train round's \`BASE-TREE\` to the stacked tip" && echo d1; printf '%s' "$d" | grep -qF "so a change below it, or a move of the base, isn't carried with it" && echo d2; ! printf '%s' "$d" | grep -qF "(581 R15)" && echo d3
Exit: 0
Output:
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok3a
    ok3b
    ok4
    okm1
    okm2
    d1
    d2
    d3

### Call 4

Command:
    timeout 800 uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_train.py -k "marshal or fault or ruling or loop or resolution or autopilots_train or before_the_marshal or cancel_during" 2>&1 | tail -25
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    .................................................                        [100%]
    49 passed in 196.48s (0:03:16)

### Call 5

Command:
    timeout 800 uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_land.py tests/test_metrics.py tests/test_retro.py tests/test_patch_round.py -k "marshal or second_train_round or round_remote" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....                                                                    [100%]
    5 passed in 11.82s

