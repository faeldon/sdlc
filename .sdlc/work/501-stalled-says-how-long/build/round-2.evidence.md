# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3ede5d55-db91-417a-96ac-4a9e7f37ec29
Task: rework

### Call 1

Command:
    git grep -n -e "since HH:MM" -e "UTC" -- skills agents prompts plugins/factory/skills plugins/factory/agents 2>/dev/null | grep -i "stall\|since HH" ; sed -n 58,62p skills/status/SKILL.md
Exit: 0
Output:
    skills/status/SKILL.md:60:supervisor owes, with nothing running on it, and under it `stalled at <step> since HH:MM UTC:

    **`■ Stalled`, when it shows, sits just above it**: each factory change left idle at a step its
    supervisor owes, with nothing running on it, and under it `stalled at <step> since HH:MM UTC:
    /sdlc-factory:build NNN`, the command that takes the step. Quote it as it is.

### Call 2

Command:
    ! git grep -n -e "since HH:MM" -e "Stalled at arbitrate since" -e "deployed cleared it" -- . ':!.sdlc/work' ':!CHANGELOG.md'
Exit: 1
Output:
    docs/REFERENCE.md:1044:for a park past its deadline, and `stopped: mending the <role> since HH:MM with no reply: rerun
    tests/test_board.py:6155:    assert "deployed cleared it" not in script

### Call 3

Command:
    ! git grep -n -e "stalled at <step> since" -e "Stalled at arbitrate since" -e "deployed cleared it\." -- . ':!.sdlc/work' ':!CHANGELOG.md'
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n "${SDLC_CPUS:-2}" tests/test_skills.py tests/test_stalled.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 23%]
    ........................................................................ [ 35%]
    ........................................................................ [ 47%]
    ........................................................................ [ 59%]
    ........................................................................ [ 71%]
    ........................................................................ [ 83%]
    ........................................................................ [ 95%]
    .........................                                                [100%]
    601 passed in 5.92s

