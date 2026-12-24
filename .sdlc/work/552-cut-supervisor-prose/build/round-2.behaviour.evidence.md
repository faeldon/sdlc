# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ada70844-0a19-4519-bacc-cad9a7a9542f
Task: review

### Call 1

Command:
    cd .sdlc/work/552-cut-supervisor-prose && ls -R . && cat intent.md checks.md decisions.md build/round-2.gate.md; cat spec.md
Exit: 75
Output:
    552-cut-supervisor-prose: memory held outside the factory stayed short for 303.7s, so the command didn't run

### Call 2

Command:
    git log --oneline -8; git status --short; git diff --stat main...HEAD
Exit: 75
Output:
    552-cut-supervisor-prose: memory held outside the factory stayed short for 303.8s, so the command didn't run

### Call 3

Command:
    cd .sdlc/work/552-cut-supervisor-prose && ls -R . && cat intent.md checks.md decisions.md build/round-2.gate.md; cat spec.md
Exit: 75
Output:
    552-cut-supervisor-prose: memory held outside the factory stayed short for 302.9s, so the command didn't run

### Call 4

Command:
    cat .sdlc/work/552-cut-supervisor-prose/decisions.md .sdlc/work/552-cut-supervisor-prose/build/round-2.gate.md; git status --short; git diff --stat $(git merge-base main HEAD); wc -c plugins/factory/prompts/orienting.md plugins/factory/skills/build/*.md
Exit: 75
Output:
    552-cut-supervisor-prose: memory held outside the factory stayed short for 304.5s, so the command didn't run

## Run 2

Session: c559bb83-4304-44f1-abb4-28b3643608fe
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose/.sdlc/work/552-cut-supervisor-prose && ls -R . && cat intent.md spec.md checks.md decisions.md build/round-2.gate.md; cat reviews/round-1/behaviour.md
Exit: 75
Output:
    552-cut-supervisor-prose: memory held outside the factory stayed short for 301.9s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose/.sdlc/work/552-cut-supervisor-prose && ls -R . && cat intent.md spec.md checks.md
Exit: 75
Output:
    552-cut-supervisor-prose: memory held outside the factory stayed short for 305.1s, so the command didn't run

### Call 3

Command:
    wc -c plugins/factory/prompts/orienting.md plugins/factory/skills/build/*.md && uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook
Exit: 75
Output:
    552-cut-supervisor-prose: memory held outside the factory stayed short for 301.9s, so the command didn't run

### Call 4

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook
Exit: 75
Output:
    552-cut-supervisor-prose: memory held outside the factory stayed short for 304.9s, so the command didn't run

## Run 3

Session: c559bb83-4304-44f1-abb4-28b3643608fe
Task: mend
Replaced: 73443d9ebe528cd6

### Call 1

Command:
    wc -c plugins/factory/prompts/orienting.md plugins/factory/skills/build/*.md; git merge-base main HEAD; git status --short; git diff --stat main...HEAD; cat .sdlc/work/552-cut-supervisor-prose/decisions.md; uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/build/answers.md
     M plugins/factory/skills/build/hold.md
     M plugins/factory/skills/build/park.md
     M plugins/factory/skills/build/patch-round.md
     M plugins/factory/skills/build/rerun.md
     M plugins/factory/skills/build/seed.md
     M plugins/factory/skills/build/words.md
     M tests/test_skills.py
    ?? .sdlc/work/552-cut-supervisor-prose/
    # Decisions

    - [ ] D1 (builder round 1, default): Compare the two diff-based checks with `"$SDLC_BASE"` instead of the `git diff --merge-base main` the spec's Verification names? Going ahead with `"$SDLC_BASE"` unless told otherwise.
      - OPTION: `"$SDLC_BASE"` — stays correct when a landing train stacks this change on another; `$` is off the read-only list, so `precheck` holds the checks and the landing runs them
      - OPTION: `git diff --merge-base main` — `precheck` can run that comparison unattended, though the other checks would need rewriting without `$` too; it can fail as stacked, because it takes in the change below
      - WHY: `docs/REFERENCE.md` says a check that compares with where the change began names `"$SDLC_BASE"`, and a false failure in a train costs more than a held check
      - REASON: spec
    - [ ] D2 (behaviour round 1, finding): Step 1 no longer tells the supervisor to show the permission mode or `[ui]`'s `serve` and `paths`, and `start`'s `preview` (`build_preview()`) prints neither. They now appear only in `details`, which t

### Call 2

Command:
    uv run --group dev pytest tests/test_skills.py tests/test_supervisor.py -q -p no:cacheprovider -k "supervisor or guards or same_commands or budgets or orienting or hook or wait" 2>&1 | tail -15; git diff main -- plugins/factory/README.md docs/FEATURES.md plugins/factory/skills/build/seed.md plugins/factory/skills/build/SKILL.md; git status --short
Exit: 0
Output:
    <persisted-output>
    Output too large (73KB). Full output saved to: <home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-552-cut-supervisor-prose/c559bb83-4304-44f1-abb4-28b3643608fe/tool-results/bxnaz5kqd.txt

    Preview (first 2KB):
    ........................................................................ [ 48%]
    ........................................................................ [ 96%]
    .....                                                                    [100%]
    149 passed, 534 deselected in 72.22s (0:01:12)
    diff --git a/docs/FEATURES.md b/docs/FEATURES.md
    index 06b9ceb4..0ca268f4 100644
    --- a/docs/FEATURES.md
    +++ b/docs/FEATURES.md
    @@ -83,7 +83,7 @@ graph LR
     - **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it stops for the person.
     - **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a finding an agent raised (`- FINDING:`).
    ...
    </persisted-output>

### Call 3

Command:
    git diff main -- plugins/factory/README.md docs/FEATURES.md plugins/factory/skills/build/seed.md
Exit: 0
Output:
    -and the group on its `idea:`, `fixes:` and `closes:` lines, moves a Tier 2's spec draft into the
    -change's `runs/` with the scaffold's frontmatter, and the spec-writer's run records and
    -`decisions.md` with it, records its `closes:`, syncs the issue, removes the design notes filed with
    -the group once the change has them (`notes_failed` names any it couldn't) and removes the seed
    -folder. It gives
    -`change`, its `worktree`, `head`, the `issue` it opened and `setup` (its `command`, `exit` and
    -`output`'s tail, or `skipped` on a rerun after it ran) with `setup_ok`: show the setup's result, and
    -a failed one with its exit and output, then carry on, as intent does; a failed `sync` is reported,
    -not a stop either. A stop part way is finished by running it again, which never runs `new` twice.
    -From here the change is `<NNN>`, `change`'s number: carry on with `SKILL.md`'s Step 3, from its spec
    -draft's `write-spec`, as for a change with a spec draft (Tier 2) or without one (Tier 1), with
    -`open-seed`'s `head` as every `verdicts`'s `--head`, and with the yes's words, if any, written into
    -the change's `decisions.md` now.
    +When it refuses, show the refusal and stop. Otherwise show the setup's result, and a failed one
    +(`setup_ok` false) with its exit and output, then carry on; a failed `sync` and any `notes_failed`
    +are reported, not a stop either. A stop part way is finished by running it again. From here the
    +change is `<NNN>`, `change`'s number: carry on with `SKILL.md`'s Step 3, from its spec draft's
    +`write-spec`, as for a change with a spec draft (Tier 2) or without one (Tier 1), with `open-seed`'s
    +`head` as every `verdicts`'s `--head`, and with the yes's words, if any, written into the change's
    +`decisions.md` now.

### Call 4

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook; echo "exit $?"; cat plugins/factory/prompts/orienting.md; export SDLC_BASE=$(git merge-base main HEAD); git diff --name-only $SDLC_BASE -- tests scripts plugins/factory/scripts skills/status plugins/factory/skills/land; git diff -U0 $SDLC_BASE -- tests/test_skills.py | grep '^-'; grep -nE '^#+ ' plugins/factory/prompts/orienting.md; grep -c 'one change or several' plugins/factory/README.md docs/FEATURES.md; grep -n 'prompts/orienting.md' plugins/factory/README.md docs/FEATURES.md
Exit: 0
Output:
      waits or stalls.
    - A design conversation waiting on the person's word is one of their next steps. What it settles is
      written to the seed's `notes.md`, or proposed through `/sdlc:idea`, as soon as it is settled, so a
      context summary can't lose it.
    - A ranked instruction orders the items within a pick, and never lifts one to a higher pick.
    - Anything read outside the scripts says where and when it was read.
    - A command only the person can run carries `!` before it, as they'd type it.
    - A version note or the `■ Setup` line is said once a session.
    tests/test_skills.py
    --- a/tests/test_skills.py
    -FACTORY_BUDGETS = {"sdlc-factory:build": 51_000, "sdlc-factory:land": 33_000}
    1:# Keeping the person oriented
    7:## The goal
    12:## The reads
    25:## The update
    37:## What only this session knows
    plugins/factory/README.md:0
    docs/FEATURES.md:0
    plugins/factory/README.md:977:**The supervisor keeps you oriented.** `plugins/factory/prompts/orienting.md` is the first prompt a
    docs/FEATURES.md:86:- **`orienting`**: the supervisor's own prompt, `plugins/factory/prompts/orienting.md`, which the build and land skills name and no agent is sent: its goal, the reads that start each update, the update after every turn t

### Call 5

Command:
    grep -n -A22 '^## Step 1\|^### Step 1' plugins/factory/skills/build/SKILL.md; grep -n '^#' plugins/factory/skills/build/SKILL.md; grep -n -A30 '^def seed_preview\|^def build_short\|^def build_preview' plugins/factory/scripts/factory.py; grep -n 'more lines' plugins/factory/scripts/factory.py; grep -n -A3 '^FACTORY_BUDGETS' tests/test_skills.py
Exit: 0
Output:
    12569-        (spec, "## Requirements"),
    12570-    ):
    12571-        if text is not None:
    12572-            lines += ["", heading, "", _section(text, heading).strip("\n")]
    12573-    # A Tier 1's nits taken in are on its Approach, which the preview shows no more of (371 R13);
    12574-    # a Tier 2's are on the Requirements above.
    12575-    if start.get("tier") == 1 and (taken := taken_lines(_section(intent, "## Approach"))):
    12576-        lines += ["", f"Nits taken in: {' '.join(taken.split())}"]
    12577-    if setup:
    12578-        lines += ["", f"Worktree setup: {setup}"]
    12579-    if notes and notes["exists"]:
    12580-        lines += ["", f"Design notes: {notes['path']} ({notes['lines']} lines), read by the "
    12581-                      "spec-writer and kept, ignored, in the change's worktree"]  # fmt: skip
    12582-    lines += ["", build_preview(start, check, sensitive=sensitive)]
    12583-    return _preview_cut("\n".join(lines), None)
    12584-
    1620:FACTORY_BUDGETS = {"sdlc-factory:build": 31_500, "sdlc-factory:land": 33_000}
    1621-
    1622-
    1623-def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:

### Call 6

Command:
    sed -n 160,184p plugins/factory/skills/build/SKILL.md; grep -n -A14 '^def _preview_cut' plugins/factory/scripts/factory.py; sed -n 2449,2500p plugins/factory/scripts/factory.py; grep -n -B3 -A25 '^def seed_question\|^def seed_short\|^def seed_ask' plugins/factory/scripts/factory.py; git diff main -- plugins/factory/skills/build/SKILL.md | sed -n '/## Step 0/,+140p'
Exit: 0
Output:
    12527-    (`run_eye()`), each nit taken in beyond the group, and the `setup` command its yes runs."""
    12528-    seeds = _listed(start.get("ids") or [start["seed"]])
    12529-    issue = " and its GitHub issue" if ids_from == "github" else ""
    12530-    where = f"in a new worktree and branch off {start['base']}"
    12531-    if start["tier"] == 2 and start.get("hold_only"):
    12532-        does = f"{where}, with no spec yet"
    12533-    elif start["tier"] == 2:
    12534-        does = f"{where}, writes this spec and builds it"
    12535-    else:
    12536-        does = f"{where}, and builds it"
    12537-    opening = f"Yes opens {seeds} as Tier {start['tier']} change NNN-{start['slug']}{issue} {does}."
    12538-    eye = run_eye(start, check)
    12539-    eye += [f"Takes nit {n} in from the register." for n in start.get("nits_beyond") or []]
    12540-    if setup:
    12541-        eye.append(f"Runs `{setup}` from the main checkout to set up its worktree.")
    12542-    return opening, eye
    12543-
    12544-
    12545-def _frontmatter_lines(text: str) -> list[str]:
    12546-    """The lines inside `text`'s `---` block, as written."""

## Run 4

Session: 28f5b488-f5bf-41d6-b52f-e099f0a11e02
Task: reask
Replaced: 8ba4a47c1d9b8b41

### Call 1

Command:
    echo "SDLC_BASE=$SDLC_BASE"; uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook; cat plugins/factory/prompts/orienting.md; git diff --name-only $SDLC_BASE -- tests scripts plugins/factory/scripts skills/status plugins/factory/skills/land; git diff -U0 $SDLC_BASE -- tests/test_skills.py | grep '^-'; grep -nE '^#+ ' plugins/factory/prompts/orienting.md; grep -c 'one change or several' plugins/factory/README.md docs/FEATURES.md
Exit: 0
Output:
    - A background task this session started is an item too, in progress until it ends, blocked once it
      waits or stalls.
    - A design conversation waiting on the person's word is one of their next steps. What it settles is
      written to the seed's `notes.md`, or proposed through `/sdlc:idea`, as soon as it is settled, so a
      context summary can't lose it.
    - A ranked instruction orders the items within a pick, and never lifts one to a higher pick.
    - Anything read outside the scripts says where and when it was read.
    - A command only the person can run carries `!` before it, as they'd type it.
    - A version note or the `■ Setup` line is said once a session.
    tests/test_skills.py
    --- a/tests/test_skills.py
    -FACTORY_BUDGETS = {"sdlc-factory:build": 51_000, "sdlc-factory:land": 33_000}
    1:# Keeping the person oriented
    7:## The goal
    12:## The reads
    25:## The update
    37:## What only this session knows
    plugins/factory/README.md:0
    docs/FEATURES.md:0

### Call 2

Command:
    uv run --group dev pytest tests/test_skills.py tests/test_supervisor.py -q -p no:cacheprovider -k "supervisor or guards or same_commands or budgets or orienting or hook or wait" 2>&1 | tail -15; git diff main -- plugins/factory/README.md docs/FEATURES.md plugins/factory/skills/build/seed.md plugins/factory/skills/build/SKILL.md; git status --short
Exit: 0
Output:
    <persisted-output>
    Output too large (73KB). Full output saved to: <home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-552-cut-supervisor-prose/28f5b488-f5bf-41d6-b52f-e099f0a11e02/tool-results/b0gqhosov.txt

    Preview (first 2KB):
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 20ms
    ........................................................................ [ 48%]
    ........................................................................ [ 96%]
    .....                                                                    [100%]
    149 passed, 534 deselected in 16.41s
    diff --git a/docs/FEATURES.md b/docs/FEATURES.md
    index 06b9ceb4..0ca268f4 100644
    --- a/docs/FEATURES.md
    +++ b/docs/FEATURES.md
    @@ -83,7 +83,7 @@ graph LR
     - **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it stops for the person.
     - **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a finding an agent raised (`- FINDING:`).
    ...
    </persisted-output>

### Call 3

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    grep -n -A22 '^## Step 1' plugins/factory/skills/build/SKILL.md; grep -n -A30 '^def seed_preview\|^def build_short\|^def build_preview' plugins/factory/scripts/factory.py; grep -n -A3 '^FACTORY_BUDGETS' tests/test_skills.py
Exit: 0
Output:
    12569-        (spec, "## Requirements"),
    12570-    ):
    12571-        if text is not None:
    12572-            lines += ["", heading, "", _section(text, heading).strip("\n")]
    12573-    # A Tier 1's nits taken in are on its Approach, which the preview shows no more of (371 R13);
    12574-    # a Tier 2's are on the Requirements above.
    12575-    if start.get("tier") == 1 and (taken := taken_lines(_section(intent, "## Approach"))):
    12576-        lines += ["", f"Nits taken in: {' '.join(taken.split())}"]
    12577-    if setup:
    12578-        lines += ["", f"Worktree setup: {setup}"]
    12579-    if notes and notes["exists"]:
    12580-        lines += ["", f"Design notes: {notes['path']} ({notes['lines']} lines), read by the "
    12581-                      "spec-writer and kept, ignored, in the change's worktree"]  # fmt: skip
    12582-    lines += ["", build_preview(start, check, sensitive=sensitive)]
    12583-    return _preview_cut("\n".join(lines), None)
    12584-
    1620:FACTORY_BUDGETS = {"sdlc-factory:build": 31_500, "sdlc-factory:land": 33_000}
    1621-
    1622-
    1623-def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:

### Call 5

Command:
    B=$(git merge-base main HEAD); git diff --name-only $B -- tests scripts plugins/factory/scripts skills/status plugins/factory/skills/land; git status --short | head
Exit: 0
Output:
    tests/test_skills.py
     M docs/FEATURES.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/build/answers.md
     M plugins/factory/skills/build/hold.md
     M plugins/factory/skills/build/park.md
     M plugins/factory/skills/build/patch-round.md
     M plugins/factory/skills/build/rerun.md
     M plugins/factory/skills/build/seed.md

