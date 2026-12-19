# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 032e228c-38d4-4cf6-b099-6afd693c3524
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' docs/REFERENCE.md
Exit: 0
Output:
    1054:<<<<<<< HEAD
    1080:=======
    1089:>>>>>>> a2cf1328 (An approver's ESCALATE carries only choices: information moves to the landing's yes, and each actionable look shows its risk and offers what to do)
    1104:<<<<<<< HEAD
    1108:=======
    1112:>>>>>>> a2cf1328 (An approver's ESCALATE carries only choices: information moves to the landing's yes, and each actionable look shows its risk and offers what to do)

### Call 2

Command:
    git show a2cf1328 -- docs/REFERENCE.md | head -80
Exit: 0
Output:
     as run, verdict or decision lines, an arbiter's unread answers and the rest), a mend with two causes
     counted under each and a mend recorded before causes were (no line) as `unknown`, and `by_role`,
    -the same mends by the role mended; each commonest first. `looks`: `seen` (answered `seen`),
    -`checked` (any other answer) and `open`, with
    -`seen_share`. `overturned` has no count: no record holds an approver's settled call the person
    +the same mends by the role mended; each commonest first. `looks`: `seen` (answered `seen`,
    +the answer before 465), `checked` (words of the person's own), `accepted` (`accepted as built`),
    +`filed` (`file as …`), `fixed` (`fix: …`), `open` and `autopilot` (a look autopilot answered
    +before it stopped answering any), with `seen_share`, over every answer but `open` and
    +`autopilot`. `overturned` has no count: no record holds an approver's settled call the person
     overturned, and it is in `unmeasured`, as a factory stop that cleared with nothing changed is.
     `autopilot_overturned` counts autopilot's calls, each `D<n>` its change's `runs/autopilot.md`
     records as `decided by autopilot:` (the last line for an id), by the landed ledger's line for it:
    @@ -2401,6 +2411,21 @@ in the change's `decisions.md`.
       when first seen, and the board and `status` show `read finding D<n>` under Needs you. Only the
       person clears one, by ticking it: at `build` through `tell NNN --to D<n>`, at `test` through
       `/sdlc-factory:decide`, `seen` or their words.
    +- **What the approver shows, and what it asks.** An ESCALATE carries only choices the person makes.
    +  Information the person need only see is a `- SHOWN: <what> — <why>` line on the approver's
    +  decision, READY or ESCALATE, never a reason to escalate: an ESCALATE whose only reasons are

### Call 3

Command:
    python3 - <<'E'
    import re
    p='docs/REFERENCE.md'
    s=open(p).read()
    pat=re.compile(r'<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> a2cf1328[^\n]*\n',re.S)
    out=[];i=[0]
    def f(m):
        h=m.group(1);i[0]+=1
        if i[0]==1:
            old="a look is unacknowledged (its reconsider note's among them), a gate reason isn't\ngreen,"
            assert old in h
            h=h.replace(old,"a look is undecided, its reconsider line unanswered or answered `restart`, a gate\nreason isn't green,")
        else:
            assert "each look acknowledged" in h
            h=h.replace("each look acknowledged","each look decided")
        return h
    s=pat.sub(f,s)
    open(p,'w',newline='\n').write(s)
    E
    grep -c -E '^(<<<<<<<|=======|>>>>>>>)' docs/REFERENCE.md; sed -n 1054,1060p docs/REFERENCE.md
Exit: 0
Output:
    0
    whatever else it needs from the person (the texts `/sdlc:status`'s `■ Needs you` gives, above): a
    run that stopped or a blocking decision at `build`, an ESCALATE at `test` while its ledger holds an
    unticked line, a look is undecided, its reconsider line unanswered or answered `restart`, a gate
    reason isn't green, or it holds no decision at all, an open finding at `build` or `test` (`read finding D<n>`),
    a READY change's included, which is then in Needs you rather than Ready until the person ticks it,
    a landing that stopped, before its commit or after, and a written spec waiting on its approval.
    A card that waits on the person (under Needs you, Stalled or Ready) says so in one action row

### Call 4

Command:
    ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' docs/REFERENCE.md
Exit: 0
Output:
    (Bash completed with no output)

