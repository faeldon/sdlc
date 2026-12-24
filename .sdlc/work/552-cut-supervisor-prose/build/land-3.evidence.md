# Evidence: build/land-3.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1537b53e-c011-4921-a2bf-42016eafb160
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    178:<<<<<<< HEAD
    207:=======
    214:>>>>>>> f925cc80 (The supervisor's prose is cut to a goal and the facts the scripts print)

### Call 2

Command:
    git show ad11180b7f49636b2c0cee3165d4c7adecd1b017 -- plugins/factory/skills/build/SKILL.md; git show 5bb04dd26ccf0c5f8b6c97e8cc519d6b285e1b69 -- plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
        - D2: Step 1 no longer says to show the permission mode or `[ui]`'s `serve` and `paths`, and `start`'s `preview` prints neither. They appear only under `show the details`, so a yes can approve a dev server that was never on screen. The
        - `SKILL.md` is 31,466 bytes against a ceiling of 31,500, so it has almost no room to regrow. The build skill's eight files total 58,167 against 62,500, and `orienting.md` is 2,521 against 6,000.
        - The round 2 code reviewer ran no tests and saw no `git diff`, because memory was short. The test reviewer ran the four new and changed tests, and all passed. The behaviour reviewer ran 149 tests, which passed.

        Findings seen:
        - D2 (behaviour round 1): Step 1 no longer tells the supervisor to show the permission mode or `[ui]`'s `serve` and `paths`, and `start`'s `preview` (`build_preview()`) prints neither. They now appear only in `details`, which the person

        Refs #552
        Sdlc-Landed: by=person

    diff --git a/plugins/factory/skills/build/SKILL.md b/plugins/factory/skills/build/SKILL.md
    index 240570d9..17a83629 100644
    --- a/plugins/factory/skills/build/SKILL.md
    +++ b/plugins/factory/skills/build/SKILL.md
    @@ -41,50 +41,25 @@ disable-model-invocation: true

     # Factory build — the supervisor runs a change's agents

    ...
    </persisted-output>

### Call 3

Command:
    for c in ad11180b 9271c69e a092ff56; do echo == $c; git show $c -- plugins/factory/skills/build/SKILL.md | head -80; done; git show 5bb04dd26ccf -- plugins/factory/skills/build/SKILL.md | grep -n 'Then show' 
Exit: 0
Output:
    == ad11180b
    == 9271c69e
    == a092ff56
    302:-Then show the person, naming the change, after its intent as above: the spec draft and its
    330:+Then show, after the change's own words: the spec draft and its questions, when there is one, with

### Call 4

Command:
    git show 5bb04dd26ccf -- plugins/factory/skills/build/SKILL.md | sed -n 295,340p; git log --oneline -8 -- plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    -prompt.
    +Then show, after the change's own words: the spec draft and its questions, when there is one, with
    +the path and line count of the `notes` its writer was given; and what `fresh` did, its state,
    +`from` → `head` and its `undo`, or, when it `held`, that the run resumes `<behind>` (`behind`)
    +commits behind `<base>`. Then the run, as `start`'s `preview` prints it, and what that leaves out:
    +its `mode`, and `ui`'s `serve` and `paths` when set. Say that it writes the code and this change's
    +folder, and commits nothing.

     ## Step 2 — WAIT for explicit approval

    @@ -437,16 +308,13 @@ uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> d
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> build
    b29025d6 The behaviour check's evidence is what its session ran, not how it cites it
    26742d96 The evidence check matches a citation by what ran, not by how it is worded
    e1be1073 Seed notes written when an idea or bug is filed
    23500ff9 An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out
    617d5e96 Retire `sdlc-factory:spec`, and let a factory build change or drop a requirement on the person's answer
    81bb84e0 The supervisor reads less: a new order of picks, orienting.md printed by its hook, and build and land split into a core and side files
    0dc83ad4 Approval questions are short and plain, with the full terms one answer away
    7a07b768 The supervisor may word a direction more clearly, for the person to approve

### Call 5

Command:
    git show b29025d6 --stat | head -20; grep -rn "Evidence" plugins/factory/skills/build/*.md | head
Exit: 0
Output:
    Date:   Fri Dec 25 11:35:56 2026 +0800

        The behaviour check's evidence is what its session ran, not how it cites it

        The behaviour reviewer is the one reviewer that owes evidence (`RUNS_THE_CHANGE` in `plugins/factory/scripts/evidence.py`), and `_judged()` holds its reply to the same citation rules as the builder's: every `$ <command>` line in its `##

        Shown at landing:
        - The code reviewer didn't check the one-off replay over history's vouched behaviour records, which the plan puts in the builder's report. The committed 560 and 561 fixtures are covered by tests, and the behaviour reviewer ran the 293 t
        - README line 720: the "A citation is matched by what ran…" sentence now follows the behaviour-check sentence. A reader may take it to cover the behaviour check, but it covers only builder and resolver citations. — a docs nit only, not

        Refs #563
        Sdlc-Landed: by=person gate=full

     .../build/land-1.behaviour.evidence.md             |  146 ++
     .../build/land-1.gate.md                           |   95 ++
     .../build/round-1.behaviour.evidence.md            |  117 ++
     .../build/round-1.evidence.md                      | 1494 ++++++++++++++++++++
     .../build/round-1.files                            |   19 +
    plugins/factory/skills/build/SKILL.md:203:report must end with its `## Evidence` (each command its claims rest on, checked against what the
    plugins/factory/skills/build/SKILL.md:487:     names: a missing `## Evidence`, a cited command that doesn't hold, a reviewer's verdict lines

### Call 6

Command:
    python3 - <<'E'
    p='plugins/factory/skills/build/SKILL.md'
    L=open(p,encoding='utf-8').read().split('\n')
    a=next(i for i,l in enumerate(L) if l.startswith('<<<<<<<'))
    m=next(i for i,l in enumerate(L) if l=='=======')
    z=next(i for i,l in enumerate(L) if l.startswith('>>>>>>>'))
    L=L[:a]+L[m+1:z]+L[z+1:]
    open(p,'w',encoding='utf-8',newline='\n').write('\n'.join(L))
    E
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' plugins/factory/skills/build/SKILL.md; sed -n 174,190p plugins/factory/skills/build/SKILL.md; wc -c plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    ```

    `spec.md` is not written yet: the draft is only in `runs/`, an uncommitted run record.

    Then show, after the change's own words: the spec draft and its questions, when there is one, with
    the path and line count of the `notes` its writer was given; and what `fresh` did, its state,
    `from` → `head` and its `undo`, or, when it `held`, that the run resumes `<behind>` (`behind`)
    commits behind `<base>`. Then the run, as `start`'s `preview` prints it, and what that leaves out:
    its `mode`, and `ui`'s `serve` and `paths` when set. Say that it writes the code and this change's
    folder, and commits nothing.

    ## Step 2 — WAIT for explicit approval

    Ask `start`'s `question` literally, as printed; never word your own. The script words it in the
    form this run takes (a spec draft, none, a `restart`, `upgraded`, a `patch` round), so what the
    yes approves is what the run does. It is the short form: one line saying what the yes does, a `⚠ `
    line for each fact on this run that needs the person's eye (no gate, a role on Fable, a reask's
       31466 plugins/factory/skills/build/SKILL.md

### Call 7

Command:
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_skills.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 69%]
    ........................................................................ [ 81%]
    ........................................................................ [ 93%]
    ..........................................                               [100%]
    618 passed in 12.84s

