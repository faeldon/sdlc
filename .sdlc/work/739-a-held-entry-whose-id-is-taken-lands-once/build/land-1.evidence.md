# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 692bd4a5-64e0-4813-83d8-38324256ce1c
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' docs/REFERENCE.md
Exit: 0
Output:
    1565:<<<<<<< HEAD
    1575:=======
    1581:>>>>>>> 4993c770 (An entry a change holds is filed once, under a free id, however the change lands)

### Call 2

Command:
    git show 8364c625 -- docs/REFERENCE.md | head -60
Exit: 0
Stages: 0 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    python3 - <<'E'
    p='docs/REFERENCE.md'
    s=open(p).read()
    a=s.index('<<<<<<< HEAD\n');b=s.index('=======\n',a);c=s.index('>>>>>>> 4993c770');ce=s.index('\n',c)+1
    head=s[a+13:b]
    head=head.replace("one retire. A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other\n","one retire. Each id close gives a held entry in place of its own is recorded there too, before its\nfirst write, so a rerun files under that id and `next-entry` never gives it again; a rerun on a\nclone without the record finds the entry by its text.\nA reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other\n")
    open(p,'w',newline='').write(s[:a]+head+s[ce:])
    E
    grep -c '^<<<<<<<\|^>>>>>>>' docs/REFERENCE.md; sed -n 1563,1582p docs/REFERENCE.md
Exit: 0
Output:
    Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`
    and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A
    write recorded as sent is skipped only when its issue shows it: the listing first, and the issue
    read directly when the listing disagrees, as it does while GitHub's listing lags a write. So an
    edit another clone or someone on GitHub made since is written over, a label taken off by hand is
    put back, and notes or a verdict set back to earlier text are posted again. When that issue can't
    be read, the write fails, saying which and why, and a rerun finishes it. A run with nothing in
    dispute reads no issue more. A value an edit replaced is no longer recorded as sent, so setting an
    entry back to it writes it again. A move posts the entry on its new issue before it marks the old
    comment moved, so a move stopped between the two and run again ends on one issue; an entry an
    earlier stop left held twice with the same text is cleared by one retire. Each id close gives a held entry in place of its own is recorded there too, before its
    first write, so a rerun files under that id and `next-entry` never gives it again; a rerun on a
    clone without the record finds the entry by its text.
    A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other
    readers that only show read GitHub again at most every five minutes, and the board never asks,
    showing the copy as `status` last read it. Offline, `status` says how old the copy it shows is and
    why GitHub couldn't be reached, a write refuses, writing nothing, and `next-entry` gives no id. The
    issues filed this way are the register's, never intake's: triage passes over every one. When the
    base branch's `.sdlc/work/inbox.md` still holds entries, `status` and `vet` say how many and the
    way on, a move: set `backend` back to `"file"` there, then run `/sdlc:setup register`. They are

