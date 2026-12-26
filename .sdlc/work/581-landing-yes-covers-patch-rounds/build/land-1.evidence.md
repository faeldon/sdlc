# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ca51efa8-7cc9-46cf-967a-eb21e92782c4
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' AGENTS.md plugins/factory/README.md plugins/factory/scripts/factory.py
Exit: 0
Output:
    AGENTS.md:337:<<<<<<< HEAD
    AGENTS.md:350:=======
    AGENTS.md:371:>>>>>>> 3ef233fb (The landing's yes covers its patch rounds)
    plugins/factory/README.md:1381:<<<<<<< HEAD
    plugins/factory/README.md:1390:=======
    plugins/factory/README.md:1394:>>>>>>> 3ef233fb (The landing's yes covers its patch rounds)
    plugins/factory/scripts/factory.py:11515:<<<<<<< HEAD
    plugins/factory/scripts/factory.py:11519:=======
    plugins/factory/scripts/factory.py:11523:>>>>>>> 3ef233fb (The landing's yes covers its patch rounds)

### Call 2

Command:
    git show 9e9206fef5f4d7a70e0c95db740dbf8afea46c45 --stat | head -30
Exit: 0
Output:
        - `SKILL.md` is now 31,481 bytes against its 31,500 budget, after the builder tightened the hold paragraph. — the next edit to that file will hit the limit.

        Refs #592
        Sdlc-Landed: by=person

     .../build/round-1.behaviour.evidence.md            | 122 +++
     .../build/round-1.evidence.md                      | 996 +++++++++++++++++++++
     .../592-offer-hold-and-build/build/round-1.files   |   5 +
     .../592-offer-hold-and-build/build/round-1.gate.md |  18 +
     .../work/592-offer-hold-and-build/build/round-1.md |  56 ++
     .../build/round-1.panel.md                         |   1 +
     .sdlc/work/592-offer-hold-and-build/decision.md    |  34 +
     .sdlc/work/592-offer-hold-and-build/decisions.md   |  12 +
     .sdlc/work/592-offer-hold-and-build/findings.md    |  38 +
     .sdlc/work/592-offer-hold-and-build/intent.md      |  89 ++
     .sdlc/work/592-offer-hold-and-build/plan.md        |  45 +
     .../reviews/round-1/behaviour.md                   |  23 +
     .../reviews/round-1/code.md                        |  12 +
     .../reviews/round-1/docs.md                        |  18 +
     .../runs/approver.sessions                         |   1 +

### Call 3

Command:
    git show 9e9206fef5f4d7a70e0c95db740dbf8afea46c45 -- AGENTS.md plugins/factory/README.md plugins/factory/scripts/factory.py
Exit: 0
Output:
     (or a seed's drafts) names, for the person to confirm, with a measure of each shared file: the
     lines it changes, and whether it is the same code (a function, symbol or section the intent or
     spec names, whose lines the open change edits), layout only, or only mentioned. On a change no
    -builder has started, the question's first answer is `yes, build once <numbers> land`
    -only for a `depends_on:` wait (or a path git couldn't read; the rule is `waits_on()`'s docstring).
    -An overlap, the same code included, is shown with its measure, but `yes` comes first: the
    -landing train absorbs it, and the hold is taken only when typed. The question says when an
    -overlap is in the same code, so a real clash (two changes giving one function different
    -meanings) can still be held by typing the hold. That answer approves the run the question's details name (the
    +builder has started, a `depends_on:` wait (or a path git couldn't read; the rule is
    +`waits_on()`'s docstring) holds it: the question's first answer is `yes, build once <numbers>
    +land`.
    +An overlap, the same code included, is shown with its measure, and holds nothing unless the
    +hold is chosen: the landing train absorbs it. The question offers both `yes` and the hold, and
    +recommends one (`hold.recommended`): the hold, first, when an overlap is in the same code, so a
    +real clash (two changes giving one function different meanings) is one click to hold; `yes`,
    +first, when they only share files. The hold's answer approves the run the question's details name (the
     gate, each depth's reviewers and rounds, every role's model, `max_runs`, the mode), to start once
     those changes land, with no second question. It opens the change, for a seed through `open-seed`
     and for a Tier 2 through `write-spec` and `stage design`. It then runs `hold <NNN> --on <numbers>

### Call 4

Command:
    git show 3ef233fb -- AGENTS.md
Exit: 0
Output:
     *Your own skills' cases*). A host's run is trusted for its last line alone, the `Skill evals:` note.
     `tests/test_evals.py` builds every fixture and runs `vet --strict` on it, so a script change that
    -breaks one fails the gate, not a paid run.
    -CONTRIBUTING.md, *The skills' cases*.
    +breaks one fails the gate, not a paid run. CONTRIBUTING.md, *The skills' cases*.

     **The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
     and `factory.py`'s docstring describe it. `sdlc`'s cached copy carries the folder but never loads it
    @@ -442,8 +441,9 @@ its own: `Sdlc-Landed: by=autopilot`, a third value beside `auto` and `person` t
     into either, `→ decided by autopilot:` on the ledger (`DECIDED_AUTOPILOT`, never `DECIDED`), and
     `opened_by: autopilot` on an intent. It never upgrades a change, moves, changes or drops a
     requirement, runs cases, reasks an agent, starts a session on Fable, opens or steps a patch
    -round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only list refuses.
    -It holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
    +round (`NO_PATCH_AUTOPILOT`: a person's or an auto train patches in place, halting on a fourth
    +round, a loop or changed terms, 581), marks a change urgent or runs a check the read-only list
    +refuses. It holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
     irreversible` and `sensitive`) or the running plugin's own code whatever `guards` says
     (`own_paths()`), and ends a run whose own code changes under it (`code_changed()`). Its budgets,
     its limits and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`. Its docstring and

### Call 5

Command:
    python3 - <<'E'
    import re
    p='AGENTS.md'
    s=open(p).read()
    m=re.search(r'<<<<<<< HEAD\n(.*?)=======\n.*?>>>>>>> [^\n]*\n',s,re.S)
    h=m.group(1)
    old="steps a patch round (`NO_PATCH_AUTOPILOT`), marks"
    assert old in h
    h=h.replace(old,"steps a patch round (`NO_PATCH_AUTOPILOT`: a person's or an auto train patches in place, halting on a fourth round, a loop or changed terms, 581), marks")
    open(p,'w',newline='\n').write(s[:m.start()]+h+s[m.end():])

    p='plugins/factory/README.md'
    s=open(p).read()
    m=re.search(r'<<<<<<< HEAD\n(.*?)=======\n.*?>>>>>>> [^\n]*\n',s,re.S)
    h=m.group(1)
    old="refusal or\n                                stop)"
    assert old in h
    h=h.replace(old,"refusal,\n                                stop or patch)")
    open(p,'w',newline='\n').write(s[:m.start()]+h+s[m.end():])

    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    m=re.search(r'<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n',s,re.S)
    open(p,'w',newline='\n').write(s[:m.start()]+m.group(1)+m.group(2)+s[m.end():])
    E
    grep -n "steps a patch\|^round (\`NO" AGENTS.md; grep -c '<<<<<<<\|>>>>>>>' AGENTS.md plugins/factory/README.md plugins/factory/scripts/factory.py
Exit: 0
Output:
    345:steps a patch round (`NO_PATCH_AUTOPILOT`: a person's or an auto train patches in place, halting on a fourth round, a loop or changed terms, 581), marks a change urgent or runs a check the read-only
    AGENTS.md:0
    plugins/factory/README.md:0
    plugins/factory/scripts/factory.py:0

### Call 6

Command:
    python3 -m py_compile plugins/factory/scripts/factory.py && echo ok; ls tests | grep -i -E "factory|agents" | head
Exit: 0
Output:
    ok
    factory_helpers.py
    test_factory_agent.py
    test_factory_decisions.py
    test_factory_depth.py
    test_factory_docs.py
    test_factory_edits.py
    test_factory_eval.py
    test_factory_gate.py
    test_factory_loop.py
    test_factory_park.py

### Call 7

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_docs.py tests/test_factory_agent.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 32%]
    ........................................................................ [ 65%]
    ........................................................................ [ 98%]
    ....                                                                     [100%]
    220 passed in 14.87s

### Call 8

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_docs.py tests/test_factory_agent.py; ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' AGENTS.md plugins/factory/README.md plugins/factory/scripts/factory.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 32%]
    ........................................................................ [ 65%]
    ........................................................................ [ 98%]
    ....                                                                     [100%]
    220 passed in 12.07s

