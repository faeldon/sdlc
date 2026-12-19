# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c70de093-5dd5-4af4-9c96-b1fdeef59ee5
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/README.md
Exit: 0
Output:
    396:<<<<<<< HEAD
    401:=======
    404:>>>>>>> a8e3712a (The factory stops reading `gate_jobs`, so the next release can be cut)

### Call 2

Command:
    git show a8e3712a1130742a89fb6a0d7be539da13ddb096 -- plugins/factory/README.md
Exit: 0
Output:
    @@ -1157,10 +1157,6 @@ rounds = 3                                 # review rounds before the approver d
     mode = "auto"                              # the permission mode agent sessions run in, read from
                                                # the base branch; one of acceptEdits, auto,
                                                # bypassPermissions, manual, dontAsk, plan
    -# gate_jobs = 1                            # deprecated: the most gates on their fixed weight at
    -                                           # once inside the pool, still read until 1.16.0, a
    -                                           # top-level key, kept above [light]; its warning
    -                                           # names the line, and /sdlc:setup proposes removing it

     [light]                                    # the depth a diff touching no sensitive path gets
     reviewers = ["code"]                       # unset, "behaviour" is added, and "test" for a Tier 2,
    @@ -1255,7 +1251,7 @@ timeout = 60                               # seconds the server gets to answer
     # fixture = "fixtures/demo"                # data in the checkout serve is given, as {fixture}
     ```

    -`mode`, `gate_jobs`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[effort]`, `[land]`,
    +`mode`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[effort]`, `[land]`,
     `[autopilot]` and `[ui]` are read from the base branch's copy of the file, never a change's own, so
     a change can't widen what its agents may do unasked, give its own steps more of the machine, give
     its own park a longer deadline, turn its own records' redaction

### Call 3

Command:
    ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

