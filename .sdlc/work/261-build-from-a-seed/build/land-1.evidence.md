# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a028d37a-e67f-495e-ac81-261a0ab67837
Task: train-resolve

### Call 1

Command:
    grep -n -B3 -A22 '^<<<<<<<' AGENTS.md; git show 29f6ab9 e45bed8 8a11faf a9c2a9c -- AGENTS.md | head -150
Exit: 0
Output:
    256-`review_rounds_of()`), are the three writes made with no WAIT outside the six above, since each is
    257-state like the main lock, not an artifact, and dirties no checkout; on a deep diff a round also
    258-keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes.
    259-`status` reads only the update cache (`update_nudge()`),
    260-=======
    261-by `ship`, read by `shipping_of()` for the board and `status`), are the three writes made with no
    262-WAIT outside the seven above, since each is state like the main lock, not an artifact, and dirties
    263-no checkout. `status` reads only the update cache (`update_nudge()`),
    264->>>>>>> 8cbdfb6 (Build from a seed in one answer: the intent, a Tier 2's spec and the run behind one yes)
    265-and reaches the tracker for CI at most once in `CI_EVERY` per tip; a copy read in place
    266-(`in_place()`, its root has `.git`) is never checked or told. `update` writes and reaches the
    267-network, so it is not in `READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the script
    268-lists behind its WAIT, and setup stops on `update --installed`'s `restart_first`.
    269-REFERENCE.md, *After an update*.
    270-
    271-**Ship.** Context docs are checked at ship, not close: `sdlc.py context` lists them, and ship
    272-shows an edit with its findings and commits it with the change; close has no `Edit`. Ship reads a
    273-change through one read-only `preflight` call and asks the question `preflight --question` words
    274-(`ship_question()`), never one worded by hand. A new list ship needs is a new part of
    275-`cmd_preflight()`, not a new command in the skill; what only some runs need is a side file

### Call 2

Command:
    python3 - <<'E'
    p='AGENTS.md'
    s=open(p).read()
    a=s.index('<<<<<<< HEAD\n');b=s.index('=======\n');c=s.index('>>>>>>> 8cbdfb6');d=s.index('\n',c)+1
    head=s[a+13:b].replace('outside the six above','outside the seven above')
    open(p,'w').write(s[:a]+head+s[d:])
    E
    grep -n 'outside the seven\|<<<<\|>>>>' AGENTS.md
Exit: 0
Output:
    255:`review_rounds_of()`), are the three writes made with no WAIT outside the seven above, since each is

