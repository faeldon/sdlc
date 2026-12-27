# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5eff963a-df6f-4507-95fe-0e95a3c541fb
Task: patch

### Call 1

Command:
    ls .sdlc/work/630-bg-sessions-as-measured/build/; cat .sdlc/work/630-bg-sessions-as-measured/build/patch-1.md 2>/dev/null; grep -n "BUILT\|^- \[" .sdlc/work/630-bg-sessions-as-measured/decisions.md 2>/dev/null | head
Exit: 0
Stages: 0 0
Output:
    land-accept.md
    patch-1.ask.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    3:- [x] R1 (person, patch): in plugins/factory/README.md change "On a one-word prompt" to "On a short prompt asking for a one-word reply"; nothing else

### Call 2

Command:
    cat .sdlc/work/630-bg-sessions-as-measured/build/patch-1.ask.md | head -30; sed -n 1262,1280p plugins/factory/README.md | awk 'length($0) > 100 {print "LONG"}'
Exit: 0
Stages: 0 0
Output:
    DIRECTION: R1
    BASE-TREE: 6d04e8cd72738a93ba43c48f19fff26eb0b99e5e

### Call 3

Command:
    cat .sdlc/work/630-bg-sessions-as-measured/decisions.md; uv run --quiet --script scripts/sdlc.py accept 630 | grep -E '"passed"|warnings'
Exit: 0
Stages: 0 0
Output:
    # Decisions

    - [x] R1 (person, patch): in plugins/factory/README.md change "On a one-word prompt" to "On a short prompt asking for a one-word reply"; nothing else
          "passed": true,
          "passed": true,
          "passed": true,
      "passed": true,
      "warnings": []

## Run 2

Session: 5eff963a-df6f-4507-95fe-0e95a3c541fb
Task: patch-mend

### Call 1

Command:
    uv run --quiet --script scripts/sdlc.py accept 630 | grep -E '"passed"|warnings'
Exit: 0
Stages: 0 0
Output:
          "passed": true,
          "passed": true,
          "passed": true,
      "passed": true,
      "warnings": []

