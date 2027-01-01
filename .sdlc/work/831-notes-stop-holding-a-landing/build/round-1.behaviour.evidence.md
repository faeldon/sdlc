# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 90df2363-0ae6-468f-adfe-433e776e0314
Task: review

### Call 1

Command:
    cd .sdlc/work/831-notes-stop-holding-a-landing && ls; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git diff --stat 0ac45beebe717e899eea696a9f7d4bf0cbc33283 | tail -20
Exit: 0
Stages: 0 0
Output:
        its output went to the session that ran the check
     docs/REFERENCE.md                      |  21 +++---
     plugins/factory/README.md              |  14 ++--
     plugins/factory/agents/approver.md     |  22 +++---
     plugins/factory/prompts/mend.md        |   2 +-
     plugins/factory/scripts/landing.py     |  82 +++++++++++++++-------
     plugins/factory/scripts/run_state.py   |   6 +-
     plugins/factory/scripts/train.py       |  32 +++++++--
     plugins/factory/skills/decide/SKILL.md |   2 +-
     plugins/factory/skills/land/SKILL.md   |  15 ++--
     scripts/run_records.py                 |  32 +++++++--
     tests/prompts/mend-reason.txt          |   2 +-
     tests/test_autopilot.py                |  64 ++++++++++++-----
     tests/test_factory_decisions.py        |  53 +++++++++++++--
     tests/test_land_question.py            | 121 ++++++++++++++++++++++++---------
     tests/test_modules.py                  |   2 +
     tests/test_train.py                    |  50 +++++++++++++-
     tests/test_train_lifecycle.py          |   2 +
     tests/test_train_marshal.py            |  11 ++-
     18 files changed, 404 insertions(+), 129 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/831-notes-stop-holding-a-landing && uv run --group dev pytest -q tests/test_land_question.py tests/test_factory_decisions.py tests/test_train.py tests/test_autopilot.py -n ${SDLC_CPUS:-2} --dist worksteal 2>&1 | tail -8; cat plugins/factory/agents/approver.md | grep -n -i -B1 -A2 'unchecked'; grep -n -i 'unchecked\|notes' plugins/factory/skills/land/SKILL.md; git grep -n -e 'Shown at landing' -e 'notes to see at landing' -- plugins docs scripts; grep -n 'UNCHECKED:' plugins/factory/README.md docs/REFERENCE.md | head; grep -n "Approver's notes:" plugins/factory/README.md docs/REFERENCE.md
Exit: 0
Output:
    170:    `- UNCHECKED:`.
    171-- **A check only the person runs** that the builder's reports didn't name, one line each:
    172-  `- PERSON: <what, who runs it>`. The landing shows it among the person's steps, never as a look.
    3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills' cases run, its undone notes carried o
    90:they were `skipped`, whether a host's run was `inconclusive`, and the `run`), `undone` (each unticked `notes.md` item, with the `seed` title, the
    102:(each change by its title, then its acceptance checks, `Person's steps`, cases, undone notes with their dispositions, assumed
    103:decisions, `How to recover:` lines, agents' nits to file, the approver's notes, its `unchecked`
    104:and `shown` parts (`- UNCHECKED:` and `- SHOWN:` lines, information it gives the person to see,
    105:each kind under its own head, the unchecked first), which the yes records as seen and the commit
    115:`clear`, true when no change in the batch has a signal (of the approver's notes, only an
    116:unchecked one makes a change ask: its `shown` signal, `notes on what went unchecked: <n>`).
    169:config that won't parse; which autopilot never lands), undone notes, nits to file (and
    199:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when
    309:`notes`, a change no person's yes covered, under its change: its `unchecked` notes as unchecked,
    310:then its `shown` ones as the approver's notes.
    plugins/factory/README.md:182:  reviewer checked (`- UNCHECKED:`) is listed under `Approver's notes on what went unchecked:` and
    plugins/factory/README.md:2117:`- UNCHECKED:` notes landed as its call. A look and a reconsider line are yours alone: autopilot never answers
    docs/REFERENCE.md:4035:  `- UNCHECKED: <what no reviewer checked> — <why>` line for what a reviewer didn't read, run or
    plugins/factory/README.md:180:  nothing here: a plain note (`- SHOWN:`) is listed under `Approver's notes:` and lets a clear
    docs/REFERENCE.md:4038:  unchecked:` and then `Approver's notes:`, and its question says `its approver's notes seen as

### Call 3

Command:
    grep -n -i -B2 -A2 'never a look\|reason to escalate' plugins/factory/agents/approver.md | head -30; sed -n 305,311p plugins/factory/skills/land/SKILL.md; python3 - <<'E'
    import re,glob,os
    for root in ('plugins','docs','scripts'):
        for dp,_,fs in os.walk(root):
            for f in fs:
                if f.endswith(('.py','.md','.toml')):
                    t=open(os.path.join(dp,f),errors='ignore').read()
                    if re.search(r'Shown\s+at\s+landing|notes\s+to\s+see\s+at\s+landing',t): print('OLD',dp,f)
    t=open('plugins/factory/skills/land/SKILL.md').read()
    print(len(re.findall(r'notes\s+on\s+what\s+went\s+unchecked',t)))
    E
Exit: 0
Output:
    --
    82-look the person decides, to accept as built, file in the register or send back for a fix. A check
    83-only the person can run is a `- PERSON:` line (below), shown by the landing as a person's step,
    84:never a look. What escalates still escalates: an open Critical or High finding, a disagreement, a
    85-departure from the spec, a requirement with no test that would fail without it, a destructive
    86-operation, a secret, or a published interface the person hasn't approved.
    --
    161-  sentence, so make that sentence the one the person most needs to read.
    162-- **What the person should see at the landing**, on either decision, one line each, of two kinds.
    163:  Both are information only, never a reason to escalate, never an `- ESCALATED:` line, never a
    164-  look and never an open finding; the landing shows both, and the commit keeps them:
    165-  - `- SHOWN: <what> — <why it is worth seeing>`, a plain note, which lets the landing go ahead
    excluded, or not reached. For a landed change, each acceptance check and its result, passed, failed or timed out (and again as stacked), the
    cases' score or why they were skipped (run before any stack), each undone item's disposition and
    where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
    what was pushed, or that nothing was, and that nothing was tagged. List each item of the loop's
    `notes`, a change no person's yes covered, under its change: its `unchecked` notes as unchecked,
    then its `shown` ones as the approver's notes.

    1

