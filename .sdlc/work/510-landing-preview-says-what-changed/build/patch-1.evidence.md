# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b8e3ff8d-e9c5-4492-aa0a-88dbcac94ac7
Task: patch

### Call 1

Command:
    awk '/^\*\*Writes before a WAIT\.\*\*/,/^$/' AGENTS.md | grep -c "land-check"; grep -n "Writes before a WAIT.\*\* Eight" AGENTS.md; ls .sdlc/work/510-landing-preview-says-what-changed/build/
Exit: 0
Output:
    0
    123:**Writes before a WAIT.** Eight, each a named exception to confirm-before-writing: ship's `base` and
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md
    round-3.behaviour.evidence.md
    round-3.evidence.md
    round-3.files
    round-3.gate.md
    round-3.md

### Call 2

Command:
    ! awk '/^\*\*Writes before a WAIT\.\*\*/,/^$/' AGENTS.md | grep -q "land-check"
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    grep -q "Writes before a WAIT.\*\* Eight" AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

