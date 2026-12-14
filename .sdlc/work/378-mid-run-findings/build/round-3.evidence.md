# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f148fc23-136f-43e7-8f2c-0c55501366bf
Task: rework

### Call 1

Command:
    grep -n "an open or assumed decision" plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 2

Command:
    sed -n 203,216p plugins/factory/README.md
Exit: 0
Output:
      `yes, with a change` and name a change and one of `major`, `minor`, `patch` or `none`, and it
      ships with that impact in place of its approver's (`train --begin --impact <NNN>=<part>`), its
      commit saying whose it is (`Sdlc-Landed: by=person impact=<yours> proposed=<theirs>`); an
      approver's `impact: major` is still a signal, whatever you give. A path changed after
      the last review round any other way is a signal, and the commit says so (`unreviewed=<n>`).
      One approval covers the batch, and it **passes itself when no change in it carries a risk
      signal** (a sensitive or irreversible path, `impact: major`, an ESCALATE, an open or assumed
      decision, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
      has seen, a path no review read, a fix made while landing, changes the last landing review
      kept, acceptance checks not already
      passed on the build as it stands, skills' cases in
      scope (and any that failed, hit the sandbox, were inconclusive or skipped, or a host scope
      that didn't read), your `[land] probe` refusing it or not reading, undone notes, nits to file, a
      hold autopilot recorded in its `runs/autopilot.md`),

### Call 3

Command:
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'an open or assumed decision, a finding no person has read, a default the approver settled'
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_docs.py
Exit: 0
Output:
    ....................................                                     [100%]
    36 passed in 3.86s

