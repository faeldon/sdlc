# Evidence: build/land-4.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e1275ce7-3708-4b04-b4b0-d51947e7c0a0
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' AGENTS.md
Exit: 0
Output:
    332:<<<<<<< HEAD
    353:=======
    375:>>>>>>> 7b7f722c (Setup tunes a host's sdlc settings from what its history shows)

### Call 2

Command:
    python3 - <<'E'
    p='AGENTS.md'
    L=open(p).read().split('\n')
    a=L.index('<<<<<<< HEAD');b=L.index('=======');c=[i for i,x in enumerate(L) if x.startswith('>>>>>>> ')][0]
    h=L[a+1:b]
    for i,x in enumerate(h):
        if x.startswith("setup stops on `update --installed`'s `restart_first`. REFERENCE.md"):
            h[i]="setup stops on `update --installed`'s `restart_first`; `/sdlc:setup tune` reads `sdlc.py tune`\n(`retro.tune()`). REFERENCE.md, *After an update*."
            break
    else: raise SystemExit('nf')
    open(p,'w',newline='\n').write('\n'.join(L[:a]+h+L[c+1:]))
    E
    grep -n 'restart_first' -A1 AGENTS.md | head; grep -c '^<<<<<<<\|^>>>>>>>' AGENTS.md
Exit: 0
Output:
    351:setup stops on `update --installed`'s `restart_first`; `/sdlc:setup tune` reads `sdlc.py tune`
    352-(`retro.tune()`). REFERENCE.md, *After an update*.
    0

