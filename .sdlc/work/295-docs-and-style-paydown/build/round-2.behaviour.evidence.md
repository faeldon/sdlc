# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c77a7c83-39c5-42e2-a6e1-758f7f7800f1
Task: review

### Call 1

Command:
    ls .sdlc/work/295-docs-and-style-paydown .sdlc/work/295-docs-and-style-paydown/build .sdlc/work/295-docs-and-style-paydown/reviews/* && git status --short && git log --oneline -6
Exit: 0
Output:
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/agents/reviewer-security.md
     M plugins/factory/agents/reviewer-test.md
     M plugins/factory/agents/reviewer-ui.md
     M plugins/factory/agents/spec-writer.md
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/indicators.py
     M scripts/sdlc.py
     M skills/intent/batch.md
     M tests/test_autopilot.py
     M tests/test_train.py
    ?? .sdlc/work/295-docs-and-style-paydown/
    816bcd7a Retire 2026-12-07-24
    aff71496 Close 293-park-module-and-child-env
    aface313 The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env
    61532b4c Close 297-ship-case-graders
    5d2831f8 The ship cases' graders pass a run that did right
    dc525a39 File 2026-12-07-22

### Call 2

Command:
    git diff -- plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md; git diff -U8 -- scripts/sdlc.py
Exit: 0
Output:
                 refusals.append(f"{k} is removed with no reason: give --reason {k}=<word>")
             elif given[k] not in allowed:
    @@ -10734,16 +10737,18 @@ def update_line(running: str | None, data: dict) -> str | None:
         release found, no installs read, or sdlc here read from a folder."""
         latest = data.get("latest")
         installs = data.get("installs") or []
         if not latest or data.get("installs_reason"):
             return None
         top = most_specific(installs, "sdlc")
         if top is None or top["local_source"]:
             return None
    +    # This form also fires when the install is already updated and only the restart is missing:
    +    # /sdlc:update handles that through `update`'s `restart_first`.
         if _older(running, latest):
             return f"sdlc {latest} is out (this session runs {running}): /sdlc:update"
         stale = _stale(installs, latest)
         if not stale:
             return None
         named = ", ".join(f"{i['plugin']} {i['version']} at {i['scope']} scope" for i in stale)
         return f"sdlc {latest} is out ({named}): /sdlc:update"

### Call 3

Command:
    grep -nE 'restart_first|sdlc\.py"? update|def (update_report|installed_check)' skills/update/SKILL.md skills/setup/SKILL.md scripts/sdlc.py; grep -nE '^.{101,}' plugins/factory/skills/land/SKILL.md; grep -nE '^.{101,}' plugins/factory/skills/build/SKILL.md; grep -c 'fmt: skip' tests/test_train.py tests/test_autopilot.py
Exit: 0
Output:
    248:run is stopped, its problems and the way on, for the board and `/sdlc:status`; `build/round-<N>.files` by
    250:resolve; with a `restart`, `decision-<n>.md` and `build/round-<R>.restart.md` by `restart`. Say that the run will ask them about any blocking decision, and that every builder report
    252:ran it, which the script checks against what the session ran), or the change stops: the behaviour check runs the spec's end-to-end path, and reads `checks.md`
    286:**S2. Draft the intent** yourself, in this turn, as `/sdlc:intent` drafts one: read `<folder>/entry.md` and
    354:> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to <rounds> rounds (or <light reviewers> in
    362:> `Open <id>, <id> and <id> as Tier <t> change NNN-<slug> (NNN if still free when created), serving <O3 (Few stops)>, found here, opening its GitHub issue with this title and intent, in a new worktree and branch off <base>, set up by ru
    399:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec --revise <R1>
    460:only while the change is at `stage: plan`, then `stage build`. Then strike the open questions the spec resolved in
    488:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task reask --role <a role in reask>
    522:   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py verdicts <NNN> --head <head> --record
    586:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D1>
    623:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
    640:     `question` in its upgraded form, and on a yes run Step 3's `write-spec` and stages, only the moves still owed
    648:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task review --role <role>
    704:     told each command and asked to run what its claims rest on again), a reviewer's verdict lines that
    712:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task mend --role <a role in mend>
    759:those still assumed, each with its reason (the approver's calls, never the person's), and with any still open, that
    761:to the landing, which the landing's yes confirms as shown, or `decide` takes first); what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and
    tests/test_autopilot.py:3
    tests/test_train.py:3

### Call 4

Command:
    python3 -I -c '
    import ast, subprocess
    for f in ["scripts/sdlc.py","scripts/indicators.py","tests/test_train.py","tests/test_autopilot.py"]:
        old = subprocess.run(["git","show","HEAD:"+f],capture_output=True,encoding="utf-8").stdout
        new = open(f,encoding="utf-8").read()
        def norm(s):
            t = ast.parse(s)
            for n in ast.walk(t):
                if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef,ast.Module)) and n.body and isinstance(n.body[0],ast.Expr) and isinstance(n.body[0].value,ast.Constant):
                    n.body[0].value.value = ""
            return ast.dump(t)
        print(f, "same code" if norm(old)==norm(new) else "code differs")
    '
Exit: 0
Output:
    scripts/sdlc.py same code
    scripts/indicators.py same code
    tests/test_train.py same code
    tests/test_autopilot.py same code

### Call 5

Command:
    python3 -I -c '
    import subprocess, difflib
    for f in ["plugins/factory/skills/build/SKILL.md","plugins/factory/skills/land/SKILL.md"]:
        old = subprocess.run(["git","show","HEAD:"+f],capture_output=True,encoding="utf-8").stdout.split()
        new = open(f,encoding="utf-8").read().split()
        for op,a,b,c,d in difflib.SequenceMatcher(None,old,new,autojunk=False).get_opcodes():
            if op != "equal":
                print(f, op, " ".join(old[a:b]), "->", " ".join(new[c:d]))
    '
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md insert  -> The repo's setup command it may run can take minutes, so run it with `run_in_background` and read its JSON when it exits, before carrying on.
    plugins/factory/skills/build/SKILL.md insert  -> The host's check can take minutes, so run it with `run_in_background`, as every `agent` call runs, and read its JSON when it exits; the supervisor never waits on a gate.
    plugins/factory/skills/land/SKILL.md insert  -> A run takes minutes, so run it with the Bash tool's `run_in_background` and read its JSON when it exits, before the next step.
    plugins/factory/skills/land/SKILL.md insert  -> Each can take minutes: run it with the Bash tool's `run_in_background`, and read its JSON when it exits before the next.

### Call 6

Command:
    uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_update.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ........................................................................ [ 26%]
    ........................................................................ [ 39%]
    ........................................................................ [ 53%]
    ........................................................................ [ 66%]
    ........................................................................ [ 79%]
    ........................................................................ [ 92%]
    ......................................                                   [100%]
    542 passed in 11.02s

## Run 2

Session: 762a4586-88b8-4098-a87c-cc0e0f05bde9
Task: mend

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/295-docs-and-style-paydown/.sdlc/work/295-docs-and-style-paydown && ls . build reviews reviews/* && git -C ../../.. log --oneline -8
Exit: 0
Output:
    round-2

    reviews/round-1:
    behaviour.md
    code.md
    docs.md
    verified.md

    reviews/round-2:
    behaviour.md
    code.md
    docs.md
    816bcd7a Retire 2026-12-07-24
    aff71496 Close 293-park-module-and-child-env
    aface313 The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env
    61532b4c Close 297-ship-case-graders
    5d2831f8 The ship cases' graders pass a run that did right
    dc525a39 File 2026-12-07-22
    573a5a6c Retire 2026-10-27-10, 2026-11-19-78, 2026-11-20-60, 2026-11-21-25, 2026-11-22-18, 2026-11-22-20, 2026-12-04-38, 2026-12-07-20
    a9f99180 File 2026-12-07-21

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/295-docs-and-style-paydown
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    grep -nE 'restart_first|sdlc\.py"? update|def (update_report|installed_check)' skills/update/SKILL.md skills/setup/SKILL.md scripts/sdlc.py
Exit: 0
Output:
    skills/update/SKILL.md:11:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py update *)'
    skills/update/SKILL.md:26:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py update
    skills/update/SKILL.md:31:`installs`, the ones in other repos in `elsewhere`, `restart_first`, `cwd` (the main checkout) and
    skills/update/SKILL.md:38:  stop. When `restart_first` is true, an update already ran: restart Claude Code, then run
    skills/setup/SKILL.md:20:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py update *)'
    skills/setup/SKILL.md:39:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py update --installed
    skills/setup/SKILL.md:52:**With `restart_first` true, say `restart first: this session runs <running>, <installed> is
    scripts/sdlc.py:10746:    # /sdlc:update handles that through `update`'s `restart_first`.
    scripts/sdlc.py:10811:def installed_check(home: Path) -> dict:
    scripts/sdlc.py:10812:    """Whether this session runs an older copy than is installed here: `restart_first` true when
    scripts/sdlc.py:10816:    out |= {"restart_first": None, "reason": None}
    scripts/sdlc.py:10830:    return out | {"restart_first": _older(out["running"], top["version"])}
    scripts/sdlc.py:10833:def update_report(root: Path, home: Path) -> dict:
    scripts/sdlc.py:10845:        "restart_first": None,
    scripts/sdlc.py:10868:        report["restart_first"] = _older(running, top["version"])

### Call 4

Command:
    grep -nE '^.{101,}' plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills' cases run, its undone notes carried o
    33:starts the landing's agents, until the batch is landed or a stop needs the person. Each change's commit carries `Sdlc-Landed: by=person`, or `by=auto` when the
    62:loop landing it now: say so, that `train --cancel` stops it after the step in flight, and stop. `land-check` lists the changes `ready` would, in its order (a change after what it
    71:they were `skipped`, and the `run`), `undone` (each unticked `notes.md` item, with the `seed` title, the
    81:(each change by its title, then its acceptance checks, `Person's steps`, cases, undone notes with their dispositions, assumed
    82:decisions, `How to recover:` lines and agents' nits to file); and `clear`, true when no change in the batch has a
    90:Under each change, what the yes approves for it, each part only when it has one: each acceptance check's name and its command, as written; each person's step, as written,
    92:the skills' cases in scope and their cap (`at most $<cap_usd>`, a paid run); each undone item and its
    141:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as show
    159:person's words for it from what they typed in Other, or else ask for both as plain text. For an impact, take each
    201:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --begin <NNN…> --by <auto or person>
    231:  spec's Requirements (its `retired_nits`; an id anywhere else retires nothing), and commits with the change's composed message
    244:  every reviewer at the run's depth, and **a change in a batch that passed itself closes only once that review
    266:- **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:
    297:gone, a red build at the tip), `accept` when its acceptance checks aren't cleared (`checks.md` changed since
    299:`commit` whose `before` names what hasn't run, a refused push (the change has landed; `/sdlc:publish` pushes it), a
    305:otherwise), `ejected` (each with its `reason` and `cause`), the `undos` of the ejections it made (one
    339:  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task land-reask --role <a role in reask>`;
    354:and the base branch moved. When `ungated` is set, say that no gate ran and why, in its words. Then each change: landed (its `Close` commit and where it was
    358:excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the

### Call 5

Command:
    grep -nE '^.{101,}' plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    229:Then show the person, naming the change, after its intent as above: the spec draft and its questions, when there is one; the
    242:measuring; `runs/costs.jsonl`, each run's reported cost and tokens; with a spec draft, `runs/spec-draft.md` and
    248:run is stopped, its problems and the way on, for the board and `/sdlc:status`; `build/round-<N>.files` by
    250:resolve; with a `restart`, `decision-<n>.md` and `build/round-<R>.restart.md` by `restart`. Say that the run will ask them about any blocking decision, and that every builder report
    252:ran it, which the script checks against what the session ran), or the change stops: the behaviour check runs the spec's end-to-end path, and reads `checks.md`
    286:**S2. Draft the intent** yourself, in this turn, as `/sdlc:intent` drafts one: read `<folder>/entry.md` and
    354:> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to <rounds> rounds (or <light reviewers> in
    362:> `Open <id>, <id> and <id> as Tier <t> change NNN-<slug> (NNN if still free when created), serving <O3 (Few stops)>, found here, opening its GitHub issue with this title and intent, in a new worktree and branch off <base>, set up by ru
    399:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec --revise <R1>
    460:only while the change is at `stage: plan`, then `stage build`. Then strike the open questions the spec resolved in
    488:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task reask --role <a role in reask>
    522:   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py verdicts <NNN> --head <head> --record
    586:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D1>
    623:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
    640:     `question` in its upgraded form, and on a yes run Step 3's `write-spec` and stages, only the moves still owed
    648:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task review --role <role>
    704:     told each command and asked to run what its claims rest on again), a reviewer's verdict lines that
    712:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task mend --role <a role in mend>
    759:those still assumed, each with its reason (the approver's calls, never the person's), and with any still open, that
    761:to the landing, which the landing's yes confirms as shown, or `decide` takes first); what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and

### Call 6

Command:
    grep -c 'fmt: skip' tests/test_train.py tests/test_autopilot.py
Exit: 0
Output:
    tests/test_train.py:3
    tests/test_autopilot.py:3

### Call 7

Command:
    python3 -I -c '
    import ast, subprocess
    for f in ["scripts/sdlc.py","scripts/indicators.py","tests/test_train.py","tests/test_autopilot.py"]:
        old = subprocess.run(["git","show","HEAD:"+f],capture_output=True,encoding="utf-8").stdout
        new = open(f,encoding="utf-8").read()
        def norm(s):
            t = ast.parse(s)
            for n in ast.walk(t):
                if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef,ast.Module)) and n.body and isinstance(n.body[0],ast.Expr) and isinstance(n.body[0].value,ast.Constant):
                    n.body[0].value.value = ""
            return ast.dump(t)
        print(f, "same code" if norm(old)==norm(new) else "code differs")
    '
Exit: 0
Output:
    scripts/sdlc.py same code
    scripts/indicators.py same code
    tests/test_train.py same code
    tests/test_autopilot.py same code

### Call 8

Command:
    python3 -I -c '
    import subprocess, difflib
    for f in ["plugins/factory/skills/build/SKILL.md","plugins/factory/skills/land/SKILL.md"]:
        old = subprocess.run(["git","show","HEAD:"+f],capture_output=True,encoding="utf-8").stdout.split()
        new = open(f,encoding="utf-8").read().split()
        for op,a,b,c,d in difflib.SequenceMatcher(None,old,new,autojunk=False).get_opcodes():
            if op != "equal":
                print(f, op, " ".join(old[a:b]), "->", " ".join(new[c:d]))
    '
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md insert  -> The repo's setup command it may run can take minutes, so run it with `run_in_background` and read its JSON when it exits, before carrying on.
    plugins/factory/skills/build/SKILL.md insert  -> The host's check can take minutes, so run it with `run_in_background`, as every `agent` call runs, and read its JSON when it exits; the supervisor never waits on a gate.
    plugins/factory/skills/land/SKILL.md insert  -> A run takes minutes, so run it with the Bash tool's `run_in_background` and read its JSON when it exits, before the next step.
    plugins/factory/skills/land/SKILL.md insert  -> Each can take minutes: run it with the Bash tool's `run_in_background`, and read its JSON when it exits before the next.

### Call 9

Command:
    uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_update.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ........................................................................ [ 26%]
    ........................................................................ [ 39%]
    ........................................................................ [ 53%]
    ........................................................................ [ 66%]
    ........................................................................ [ 79%]
    ........................................................................ [ 92%]
    ......................................                                   [100%]
    542 passed in 4.63s

### Call 10

Command:
    git status --short
Exit: 0
Output:
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/approver.md
     M plugins/factory/agents/arbiter.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/agents/reviewer-security.md
     M plugins/factory/agents/reviewer-test.md
     M plugins/factory/agents/reviewer-ui.md
     M plugins/factory/agents/spec-writer.md
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/indicators.py
     M scripts/sdlc.py
     M skills/intent/batch.md
     M tests/test_autopilot.py
     M tests/test_train.py
    ?? .sdlc/work/295-docs-and-style-paydown/

### Call 11

Command:
    git diff -U1 -- plugins/factory/skills/land/SKILL.md plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    -shows. When the person declines that prompt, record the decline in these words, never theirs,
    -behind its own prompt: `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases
    +shows. A run takes minutes, so run it with the Bash tool's `run_in_background` and read its JSON
    +when it exits, before the next step. When the person declines that prompt, record the decline in
    +these words, never theirs, behind its own prompt:
    +`uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases
     <NNN> --skip "declined at landing"`. A change already `noted` is shown as it stands: the cases never
    @@ -175,7 +177,8 @@ holds, so the harness asks before each run, for each change in the batch in orde

    -The loop runs neither before a commit. After it, as stacked, the loop runs a change's acceptance
    -checks itself while its `checks.md` is the file this yes covered (`train --begin` records its
    -hash and each check); a `checks.md` changed since runs unattended only when every added or edited
    -command passes the script's read-only list and the approver judges it harmless, and otherwise
    -stops at `accept` for you.
    +Each can take minutes: run it with the Bash tool's `run_in_background`, and read its JSON when it
    +exits before the next. The loop runs neither before a commit. After it, as stacked, the loop runs a
    +change's acceptance checks itself while its `checks.md` is the file this yes covered
    +(`train --begin` records its hash and each check); a `checks.md` changed since runs unattended only
    +when every added or edited command passes the script's read-only list and the approver judges it
    +harmless, and otherwise stops at `accept` for you.

### Call 12

Command:
    grep -nF 'kept apart from `_claimed_by` on purpose' scripts/sdlc.py
Exit: 0
Output:
    8609:        # A nit's claim check is kept apart from `_claimed_by` on purpose: a nit is taken in by a

