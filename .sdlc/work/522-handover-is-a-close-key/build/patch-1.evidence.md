# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cf28c960-cda8-4bb8-9875-c170cb879a25
Task: patch

### Call 1

Command:
    M=<path-to-clone>/plugins/factory/skills/land/SKILL.md; wc -c $M plugins/factory/skills/land/SKILL.md; diff $M plugins/factory/skills/land/SKILL.md; ls -R .sdlc/work/522-handover-is-a-close-key; cat .sdlc/work/522-handover-is-a-close-key/decisions.md
Exit: 75
Output:
    522-handover-is-a-close-key: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 2

Command:
    cat -n plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    <persisted-output>
    Output too large (34.9KB). Full output saved to: <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-522-handover-is-a-close-key/cf28c960-cda8-4bb8-9875-c170cb879a25/tool-results/b32w06zhs.txt

    Preview (first 2KB):
         1	---
         2	name: land
         3	description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills' cases run, its undone notes carr
         4	argument-hint: "[NNN… — the ready changes to land; every one when none is named]"
         5	allowed-tools:
         6	  - Read
         7	  - AskUserQuestion
         8	  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
         9	  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sdlc-path *)'
        10	  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check *)'
    ...
    </persisted-output>

### Call 3

Command:
    M=<path-to-clone>/plugins/factory/skills/land/SKILL.md; wc -c $M plugins/factory/skills/land/SKILL.md; diff $M plugins/factory/skills/land/SKILL.md; ls -R .sdlc/work/522-handover-is-a-close-key; cat .sdlc/work/522-handover-is-a-close-key/decisions.md
Exit: 0
Output:
    builder.sessions
    costs.jsonl
    ejections.jsonl
    land-step.md
    land-times.jsonl
    land-train.md
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    ready-waits.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    session-start.jsonl
    step.md
    # Decisions

    - [x] R1 (person, patch): the landing gate failed because, combined with 519 on main, plugins/factory/skills/land/SKILL.md is 33003 bytes, past test_skills.py's 33000 budget. Main's copy (git show main:plugins/factory/skills/land/SKILL.md)

### Call 4

Command:
    grep -rnE "as binding as|context summary is read again|cleared by the build|needs no|what the person said about|Read. that file whole|lives in files beside" tests plugins/factory/skills skills | cut -c1-220; grep -n "FACTORY_BUDGETS" -A6 tests/test_skills.py | head -20; cat .sdlc/work/522-handover-is-a-close-key/build/patch-1.ask.md | head -30
Exit: 0
Output:
    skills/ship/conflict.md:73:`conflicts.md`, so `findings.md` needs no line about it.
    skills/ship/SKILL.md:76:like the CI cache, never in a checkout, and not one of those writes. `current` needs no mention. `fast-forwarded` or `rebased`: say so, with `behind` (the
    skills/ship/SKILL.md:324:stays, and needs no mention.
    1419:FACTORY_BUDGETS = {"sdlc-factory:build": 51_000, "sdlc-factory:land": 33_000}
    1420-
    1421-
    1422-def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    1423-    """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
    1424-    supervisor runs them many times a session, so what only some runs need goes in a side file
    1425-    and `SKILL.md` can't regrow unseen. At the fork point build's was 90,474 bytes and land's
    --
    1427:    for name, ceiling in FACTORY_BUDGETS.items():
    1428-        size = BY_ID[name].stat().st_size
    1429-        assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    1430-
    1431-
    1432-def test_ship_skill_names_untracked_and_add() -> None:
    1433-    """246 R6: Step 0 asks about each path `preflight`'s `untracked` part names, and Step 6 turns
    DIRECTION: R1
    BASE-TREE: 5ff61d258bbd5cb5773f20a7cac32671edfbbcfd

### Call 5

Command:
    D=$(mktemp -d) && cat > "$D/trim.py" <<'EOF'
    import sys
    from pathlib import Path
    MINE = Path("plugins/factory/skills/land/SKILL.md")
    MAIN = Path("<path-to-clone>/plugins/factory/skills/land/SKILL.md")
    CUTS = [
    ("""a condition holds, `Read` that file whole before the step it names: what it says is part of this
    skill, as binding as what is written here. A file read before a context summary is read again when
    its condition holds after the summary.
    """, """a condition holds, `Read` that file whole before the step it names: it binds as this one does.
    After a context summary, read it again when its condition holds.
    """),
    ("""`passed`, true when its acceptance checks already
    passed on the build as it stands, cleared by the build's `precheck`)""",
    """`passed`, true when its `precheck` passed them on
    the build as it stands)"""),
    ("""(a change whose checks passed before the yes needs no
      run here: the train runs them again as stacked)""",
    """(`passed` ones need no run here: the train runs
      them again as stacked)"""),
    ("""saying it may start: it is what the person said about that change. A""", """saying it may start. A"""),
    ]
    def cut(s):
        for a, b in CUTS:
            assert s.count(a) == 1, a
            s = s.replace(a, b)
        return s
    mine = MINE.read_text("utf-8")
    new = cut(mine)
    main = cut(MAIN.read_text("utf-8"))
    a = """`close_cleanup`, `close_cleanup_runs`, `archive.target`, `archive.command`, `git.push` or
    `release.remote`, each named with its value on the base and once it lands, or a config that won't
    parse; which autopilot never lands), undone notes, nits to file (and how many fell past the cap of
    5), or `land.auto` off. A
    change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
    """
    i = new.index("`land_deploy_handover`, `close_cleanup`")
    j = new.index("unreviewed=<n>`)")
    assert main.count(a) == 1
    merged = main.replace(a, new[i:j])
    MINE.write_text(new, encoding="utf-8", newline="\n")
    (Path(sys.argv[1]) / "SKILL.md").write_text(merged, encoding="utf-8", newline="\n")
    print("mine", len(new.encode()), "merged", len(merged.encode()))
    EOF
    python3 "$D/trim.py" "$D"; echo "$D"; sed -n 45,49p plugins/factory/skills/land/SKILL.md; sed -n 80,88p plugins/factory/skills/land/SKILL.md; sed -n 216,226p plugins/factory/skills/land/SKILL.md; diff plugins/factory/skills/land/SKILL.md "$D/SKILL.md"
Exit: 2
Output:
    depends on), or those named: `batch`, each with its `intent` (its `title`, `problem` and
    `outcome`, quoted from its `intent.md`), its decision, the impact its approver proposed,
    the others it `overlaps`, its `signals`, and what the yes approves for it: `checks` (each
    acceptance check's `name` and `command`, and `passed`, true when its acceptance checks already
    passed on the build as it stands, cleared by the build's `precheck`), `person` (each person's step its builder reports
    name, `- PERSON:`, for the person to run or confirm, never a check and never run by the loop),
    `cases` (the skills' cases in `scope`, with `cap_usd`,
    the ceiling of its own run, `unread`, why a host's `[cases]` scope didn't read, when it didn't, whether its note says anything of them yet, `noted`, and from that note

    ## Step 3 — The train, unattended

    **First, what the yes approved running**, each command named here and never in a rule this skill
    holds, so the harness asks before each run, for each change in the batch in order:

    - for a change with `checks` not `passed` (a change whose checks passed before the yes needs no
      run here: the train runs them again as stacked), its acceptance checks, through `sdlc.py
      accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
      `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`
    - for a change whose skills' cases are in scope, or a host's scope `unread`, and still not
    diff: <tmp>/tmp.uhZUgTP68r/SKILL.md: No such file or directory

### Call 6

Command:
    D=<tmp>/tmp.uhZUgTP68r; python3 - "$D/trim.py" <<'EOF'
    import sys,re
    p=sys.argv[1]; s=open(p).read()
    s=re.sub(r'write_text\((\w+), encoding="utf-8", newline="\\n"\)', r'write_bytes(\1.encode("utf-8"))', s)
    open(p,'w').write(s)
    EOF
    python3 "$D/trim.py" "$D"; sed -n 45,48p plugins/factory/skills/land/SKILL.md; sed -n 82,86p plugins/factory/skills/land/SKILL.md; grep -n "not .passed. (" -A2 plugins/factory/skills/land/SKILL.md; grep -n "saying it may start" -B2 -A1 plugins/factory/skills/land/SKILL.md; diff plugins/factory/skills/land/SKILL.md "$D/SKILL.md"
Exit: 0
Output:
    the others it `overlaps`, its `signals`, and what the yes approves for it: `checks` (each
    acceptance check's `name` and `command`, and `passed`, true when its `precheck` passed them on
    the build as it stands), `person` (each person's step its builder reports
    name, `- PERSON:`, for the person to run or confirm, never a check and never run by the loop),
    `cases` (the skills' cases in `scope`, with `cap_usd`,
    221:- for a change with `checks` not `passed` (`passed` ones need no run here: the train runs
    222-  them again as stacked), its acceptance checks, through `sdlc.py
    223-  accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
    377-whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks. When an
    378-item's `instructions` names a line, show its `id` and `words` with the released change before
    379:saying it may start. A `released_problem` is said
    380-as it is worded.
    151,153c151,153
    < review kept, a fix carried from a landing before the patch round, or a patch round that stopped,
    < each naming `/sdlc-factory:build <NNN>`, whose patch round builds them; the landing never edits
    < code), acceptance checks not yet `passed` on the build as it stands, a person's step (`person`, which autopilot never lands),
    ---
    > review kept or a carried fix, until a done patch round names it, a stopped patch round,
    > each naming `/sdlc-factory:build <NNN>`, which builds them; or a running patch round, a wait; the
    > landing never edits code), acceptance checks not yet `passed` on the build as it stands, a person's step (`person`, which autopilot never lands),

### Call 7

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_nothing_local.py tests/test_modules.py::test_close_keys_are_config_keys
Exit: 0
Output:
    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 38%]
    ........................................................................ [ 50%]
    ........................................................................ [ 63%]
    ........................................................................ [ 76%]
    ........................................................................ [ 89%]
    ..............................................................           [100%]
    566 passed in 7.43s

### Call 8

Command:
    python3 -c "import os; n = os.path.getsize('<tmp>/tmp.uhZUgTP68r/SKILL.md'); print(n); assert n <= 33000 - 150"
Exit: 0
Output:
    32806

### Call 9

Command:
    grep -rn "BUILT" scripts/run_records.py plugins/factory/scripts/*.py | head -20; grep -rln "skills/land\|sdlc-factory:land" tests
Exit: 0
Output:
    scripts/run_records.py:1300:        elif seen and (b := BUILT_RE.match(line)) and b.group(1) == did:
    plugins/factory/scripts/autopilot.py:988:    holds a `- BUILT: D<n>` line for it, outside a code fence (`run_records.unfenced_lines()`,
    plugins/factory/scripts/autopilot.py:998:            if b := factory.run_records.BUILT_RE.match(line):
    plugins/factory/scripts/autopilot.py:1004:        # A source naming no round (a supervisor's) reads as round 0: any `- BUILT:` line counts.
    plugins/factory/scripts/factory.py:4231:    """Every unfenced `- BUILT: D<n>` line the builder wrote (`unfenced_lines()`): by id, the newest
    plugins/factory/scripts/factory.py:4245:            if b := run_records.BUILT_RE.match(line):
    plugins/factory/scripts/factory.py:4255:    round (456 R28): the round's report, `build/round-<N>.md`, holds an unfenced `- BUILT: D<n>`
    plugins/factory/scripts/factory.py:4272:        elif seen and (b := run_records.BUILT_RE.match(line)) and b.group(1) == d["id"]:
    plugins/factory/scripts/factory.py:4295:    `- BUILT: D<n>` line for it, or, for a line the builder raised, its own round's report after
    plugins/factory/scripts/factory.py:4299:    answer a builder was sent in the loop, which is how a run from before the `BUILT` rule reads
    plugins/factory/scripts/factory.py:4327:        # A source naming no round (a supervisor's) reads as round 0: any `- BUILT:` line counts.
    tests/test_train.py
    tests/test_metrics.py
    tests/test_status.py
    tests/test_holding.py
    tests/test_board.py
    tests/test_deploy.py
    tests/test_skills.py
    tests/test_feature_map.py
    tests/test_land.py

### Call 10

Command:
    grep -nE "\"land\" / \"SKILL|skills/land|land/SKILL" tests/*.py | grep -v "^tests/test_skills" | cut -c1-200
Exit: 0
Output:
    tests/test_factory_loop.py:2073:    land = (plugin / "skills" / "land" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_holding.py:1331:    skill = (PLUGIN / "plugins/factory/skills/land/SKILL.md").read_text(encoding="utf-8")
    tests/test_land.py:1842:LAND_SKILL = ROOT / "plugins" / "factory" / "skills" / "land" / "SKILL.md"

### Call 11

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_deploy.py tests/test_train.py tests/test_holding.py -k "skill or map or feature"
Exit: 0
Output:
    ..................                                                       [100%]
    18 passed, 470 deselected in 35.67s

### Call 12

Command:
    grep -n "LAND_SKILL" tests/test_land.py; for f in test_factory_loop:2073 test_holding:1331; do n=${f#*:}; head -$n tests/${f%:*}.py | grep "^def test" | tail -1; done; awk '/^def test/{t=$2} /LAND_SKILL/{print t}' tests/test_land.py | sort -u
Exit: 0
Output:
    1842:LAND_SKILL = ROOT / "plugins" / "factory" / "skills" / "land" / "SKILL.md"
    1849:    text = LAND_SKILL.read_text(encoding="utf-8")
    3036:    text = LAND_SKILL.read_text(encoding="utf-8")
    def test_the_person_line_is_documented() -> None:
    def test_the_land_skill_reports_released_holds() -> None:
    test_a_changed_impact_never_clears_a_batch(tmp_path,
    test_the_land_skill_passes_a_changed_impact_by_value()
    test_the_land_skill_runs_accept_only_for_checks_not_passed()

### Call 13

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py tests/test_holding.py tests/test_land.py -k "the_person_line_is_documented or the_land_skill"
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 601 deselected in 0.71s

