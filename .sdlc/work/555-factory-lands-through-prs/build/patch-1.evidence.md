# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0fdc467f-cf86-478b-9aae-14773e098455
Task: patch

### Call 1

Command:
    wc -c plugins/factory/skills/land/SKILL.md; ls plugins/factory/skills/land/; ls .sdlc/work/555-factory-lands-through-prs/build/; cat .sdlc/work/555-factory-lands-through-prs/build/patch-1.md 2>/dev/null; cat .sdlc/work/555-factory-lands-through-prs/decisions.md 2>/dev/null | tail -30
Exit: 0
Output:
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    # Decisions

    - [x] D1 (builder round 1, default): Let `test_a_person_step_is_never_an_acceptance_check` pin `wait` among `RUN_STEPS`? R4 says `tests/test_land.py` passes unchanged, but R10 requires `RUN_STEPS["wait"]`, which that test's fixed set reject
      - OPTION: add `wait` to the pinned set — keeps R10 as written and the test still pins every other step; one existing test changes against R4's "unchanged"
      - OPTION: leave the test as it is and run the `wait` step outside `RUN_STEPS` — R4 kept to the letter; breaks R10 and the rule that the loop runs only `RUN_STEPS`
      - WHY: R10 names `RUN_STEPS["wait"]` outright, and the pin's purpose (no person's step in the loop) still holds
      - REASON: spec
    - [x] D2 (builder round 1, finding): R16's train-side guards (the `proposing` mark and the "already proposed" branch) and R17's check of close's `land` report are only backups. In the cases tested, close's own record and the train reading t
    - [x] D3 (builder round 1, finding): R16's train-side guards (the `proposing` mark and the "already proposed" branch) and R17's check of close's `land` report are only backups. In the tested cases, close's own record and the train reading t
    - [x] D4 (code round 1, default): D1: pin `wait` in `test_a_person_step_is_never_an_acceptance_check`, as the builder assumed. Nothing is needed from the person. → settled by the approver: it is the code reviewer's restatement of D1, and th
      - OPTION: add `wait` to the pinned set — keeps R10 as written, and the test still pins every other step
      - OPTION: leave the test alone and run `wait` outside `RUN_STEPS` — keeps R4 to the letter, but breaks R10
      - WHY: R10 names `RUN_STEPS["wait"]` outright, and the pin's purpose (no person's step in the loop) still holds
    - [x] R1 (person, patch): trim plugins/factory/skills/land/SKILL.md back under its 33000-byte budget and add pr.md to the land skill's side files that test_retro's prose count expects.

### Call 2

Command:
    cat .sdlc/work/555-factory-lands-through-prs/build/patch-1.ask.md; grep -n "resume.md\|cases.md\|side files\|prose" tests/test_retro.py | head -20
Exit: 0
Output:
    184:    "prose_metrics", "_release_of", "_evidence", "_product", "COMPARED", "_stop_target",
    266:        "unmeasured", "prose", "architecture", "tests",
    773:def test_prose_counts_each_of_the_plugins_skills(tmp_path: Path, monkeypatch) -> None:
    775:    prose = _retro(root)["prose"]
    776:    assert set(prose["skills"]) == {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
    777:    retro = prose["skills"]["retro"]
    780:    ship = prose["skills"]["ship"]
    785:    assert set(ship["branches"]) == beside - {"cases.md"}
    790:    assert set(_retro(root)["prose"]["skills"]["ship"]["branches"]) == beside
    791:    setup = prose["skills"]["setup"]
    795:    assert prose["sdlc_py_lines"] > 1000
    798:def test_prose_counts_the_factory_s_skills_where_it_is_in_play(tmp_path: Path, monkeypatch) -> None:
    799:    """508 R10: `prose.factory_skills` sizes each of the factory's skills as `skills` does its
    801:    (`_factory_in_play()`), and leaves `prose.skills` as it was."""
    805:    without = _retro(root)["prose"]
    808:    prose = _retro(root)["prose"]
    809:    assert prose["skills"] == without["skills"]
    811:    assert set(prose["factory_skills"]) == {p.parent.name for p in folder.glob("*/SKILL.md")}
    812:    build = prose["factory_skills"]["build"]
    817:    assert set(prose["factory_skills"]["land"]["branches"]) == {"cases.md", "resume.md"}

### Call 3

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets" "tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play"
Exit: 1
Output:
            prose = _retro(root)["prose"]
            assert prose["skills"] == without["skills"]
            folder = ROOT / "plugins" / "factory" / "skills"
            assert set(prose["factory_skills"]) == {p.parent.name for p in folder.glob("*/SKILL.md")}
            build = prose["factory_skills"]["build"]
            assert build["bytes"] == (folder / "build" / "SKILL.md").stat().st_size
            assert build["est_tokens"] == build["bytes"] // 4 and build["script_calls"] >= 20
            assert set(build["branches"]) == {"seed.md", "patch-round.md", "hold.md", "rerun.md",
                                              "park.md", "answers.md", "words.md"}  # fmt: skip
    >       assert set(prose["factory_skills"]["land"]["branches"]) == {"cases.md", "resume.md"}
    E       AssertionError: assert {'cases.md', ..., 'resume.md'} == {'cases.md', 'resume.md'}
    E
    E         Extra items in the left set:
    E         'pr.md'
    E         Use -v to get more diff

    tests/test_retro.py:817: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play
    1 failed, 1 passed in 3.25s

### Call 4

Command:
    grep -n "budget\|past its\|FAILED\|bytes\|Tree\|Commit\|Base" .sdlc/work/555-factory-lands-through-prs/build/land-1.gate.md | head -20
Exit: 0
Output:
    15:Tree: unchanged
    24:    _______ test_the_factory_build_and_land_skills_stay_under_their_budgets ________
    27:        def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    30:            and `SKILL.md` can't regrow unseen. At the fork point build's was 90,474 bytes and land's
    34:    >           assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    35:    E           AssertionError: sdlc-factory:land's SKILL.md is 33014 bytes, past its 33000
    60:            assert build["bytes"] == (folder / "build" / "SKILL.md").stat().st_size
    61:            assert build["est_tokens"] == build["bytes"] // 4 and build["script_calls"] >= 20
    79:    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:land's SKILL.md is 33014 bytes, past its 33000
    81:    FAILED tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play - AssertionError: assert {'cases.md', ..., 'resume.md'} == {'cases.md', 'resume.md'}
    95:    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:land's SKILL.md is 33014 bytes, past its 33000
    96:    FAILED tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play - AssertionError: assert {'cases.md', ..., 'resume.md'} == {'cases.md', 'resume.md'}

### Call 5

Command:
    sed -n 72,82p plugins/factory/skills/land/SKILL.md; grep -n "pr.md" plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    lands without asking, `batch`, the most changes one landing takes, and `land.moves`, the most times
    a train follows the base branch moving under it before it stops. `sdlc-path` is the `sdlc.py`
    the landing runs; a refusal there (no `sdlc` installed, or another version) is a stop: say it.
    `train` says whether a train is **under way** (`under_way`): one is, when an earlier run
    of this skill ended before its train did. Then say so, with its `live`, `landed` and `ejected`
    changes, skip Steps 1 and 2 (its batch was approved when it began), and resume it
    (`resume.md`); a second train is refused while one is under way. A reading with `running: true` is
    a loop landing it now: say so, that `train --cancel` stops it after the step in flight, and stop. `land-check` answering only
    `refusals` is a stop too: say each. Where `[git] land` is `"pr"`, read `pr.md` too. Otherwise it lists the changes `ready` would, in its order (a change after what it
    depends on), or those named: `batch`, each with its `intent` (its `title`, `problem` and
    `outcome`, quoted from its `intent.md`), its decision, the impact its approver proposed,
    80:`refusals` is a stop too: say each. Where `[git] land` is `"pr"`, read `pr.md` too. Otherwise it lists the changes `ready` would, in its order (a change after what it

### Call 6

Command:
    sed -n 50,71p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sdlc-path && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check <NNN…> && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
    ```

    `instruct --list` reads the person's open instructions about the queue (*land 430 alone first*),
    from the supervisor ledger in the git common dir, ranked first: each line's `id`, `words`, its
    `rank` (1 at the top; none for a standing instruction), its how-to-check words (`check`) and the
    change numbers and seed ids it `names`. Run it again after a context summary, and before a step on
    a change or seed a line names, then act on what it shows: a line naming a change in the batch is
    shown with that change in Step 1, in the person's words. It records and never acts: a line that
    should stop a run does it through a hold. Whether to land now or
    wait, and the update after the train ends, are the factory's `prompts/orienting.md`
    (`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`): `Read` it at this session's first landing; the
    factory's hook prints it after a context summary.

    `config` gives `land` as the base branch holds it: `auto`, whether a batch with no risk signal

### Call 7

Command:
    sed -n 31,49p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    `factory.py train` reads the train's state (in the git common dir, never in a tree) and names
    each next step; after the yes, `factory.py train --run` takes those steps itself, in order, and
    starts the landing's agents, until the batch is landed or a stop needs the person. Each change's commit carries `Sdlc-Landed: by=person`, or `by=auto` when the
    WAIT approved itself, and no `Sdlc-Findings`, so the retrospective never reads a factory review as
    the person's. What ship asks a person for beyond its review (the acceptance checks, the skills'
    cases, each undone note's disposition, each assumed decision, `How to recover:`) the landing's
    question shows and its yes approves: the approver proposed the dispositions and the recovery, and
    `factory.py` writes only what was approved. So does each nit its reviewers weighed to file
    (`{<theme> <cost> <value>}` on a `- NIT:` line): the script weighs, the yes files.

    **Run it from the main checkout.** After the yes, this session runs nothing but the loop, in the
    background: the turn ends while the train lands, and the session is free (the supervisor's own
    included) until the harness says the loop has exited.

    **This skill's side files.** What only some runs need lives in files beside this one,
    `${CLAUDE_PLUGIN_ROOT}/skills/land/<file>`, each named below with the condition that reads it. When
    a condition holds, `Read` that file whole before the step it names: it binds as this one does.
    After a context summary, read it again when its condition holds.

### Call 8

Command:
    sed -n 268,346p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
      `commit`. When the first change is at fault
      twice in a row, the base branch's own check is the likelier fault: the train stops.
    - **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:
      each missing reviewer, started together (`agent <NNN> --task land-review --role <role>`), the
      arbiter when one asks for changes (`--task land-arbitrate`), or each role a mend names, once a
      round (`--task land-mend --role <role>`).
    - **`accept`**: the change's acceptance checks again on its commit as stacked (`accept <NNN>`),
      only while the reading clears them, read again from `checks.md` just before the run; a check
      that fails is the landing round's to read, an ejection with `cause` `review`. One only
      out of time stops there too, for the person to run again (`resume.md`).
    - **`checks`**: a `checks.md` changed since the yes whose every added or edited command passes the
      read-only list: the approver, in a fresh session, judges the changes (`agent <NNN> --task
      land-checks`), its reply filed in `.sdlc/work/NNN-slug/build/land-<n>.checks.md` under the hash
      of the file it judged; `CHECKS: HARMLESS` clears them, anything else stops at `accept`.
    - **`close`**: `land <NNN> --close`, from the main checkout: its own commits rebased onto the base
      past the `Close` commits before it, its `runs/land-train.md` and the landing's record amended
      in, and `sdlc.py close` merges, archives, removes its folder, worktree and branch, and pushes as
      `git.push` says. When the base branch moved since the train last stacked (`moved`), every change
      not landed re-stacks and is gated again, up to `land.moves` times, but past a move that touches
      only the register it rebases each change as it closes, with no new gate or review.

### Call 9

Command:
    sed -n 117,170p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    reviewer has seen, a path changed since the last review round's snapshot (or no snapshot), what
    the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing
    review kept or a carried fix, until a done patch round names it, a stopped patch round,
    each naming `/sdlc-factory:build <NNN>`, which builds them; or a running patch round, a wait; the
    landing never edits code), acceptance checks not yet `passed` on the build as it stands, a person's step (`person`, which autopilot never lands),
    skills' cases in scope (and any that failed, hit the
    environment, were inconclusive or skipped, or a host scope that didn't read), the host's probe
    refusing it or not reading (`probe`: the base branch's `[land] probe`, run by `land-check` for
    each change from a fresh checkout of the base branch, its reason in the host's words, shown under
    the change as `Host's probe:`, and which autopilot never lands), the base branch's deploy
    (`deploy`), the change's own config setting what a close runs (`commands`: `land_deploy`,
    `land_deploy_handover`, `close_cleanup`, `close_cleanup_runs`, `archive.target`,
    `archive.command`, `git.push`, `git.land` or `release.remote`, each with its base and landed values, or a
    config that won't parse; which autopilot never lands), undone notes, nits to file (and
    how many fell past the cap of 5), or `land.auto` off. A change landed with
    paths no review read says so on its commit (`Sdlc-Landed: by=person
    unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth
    passed its landing round; one `sdlc.py resolve` recorded in `conflicts.md`, once the newest
    complete build round's reviewers read its files as they now stand. The script decides both;
    report them as it words them.

### Call 10

Command:
    grep -rn "ledger protects\|Edit and Write tools\|records ledger\|read \`pr.md\`\|answering only" tests | head
Exit: 0
Output:
    tests/test_evidence_record.py:5:records ledger, and `evidence_problems()` checks the commands a reply cites against it. A reply
    tests/test_evidence_record.py:525:    """298 R4 (2026-12-05-5): `runs/unrecorded` is vouched in the records ledger; a note the
    tests/test_unrun.py:230:    """419 R9: a `runs/unrun` the records ledger doesn't vouch for (a line deleted by hand) is a
    tests/test_holding.py:560:    by the records ledger; a rerun with the same ids, approval and run changes no byte; without
    tests/test_holding.py:1050:    "unvouched": "records ledger doesn't vouch", "released": None,
    tests/test_records_ledger.py:1:"""199: the records ledger, `sdlc-factory-records.jsonl` in the git common dir, where the script
    tests/test_board.py:1581:    records ledger, its report `report` (R15: only a done round's `BUILT` lines count)."""
    tests/test_board.py:5863:    open lines, a gate or acceptance record its attempts while the records ledger vouches for it,
    tests/test_board.py:6431:    """455 R19: each round carries `gate`, its record's last verdict while the records ledger
    tests/test_board.py:7310:    """Record `rel` written in change `folder`, vouched in the records ledger as the script does."""

### Call 11

Command:
    wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       32924 plugins/factory/skills/land/SKILL.md

### Call 12

Command:
    wc -c plugins/factory/skills/land/SKILL.md && uv run --group dev pytest -q -p no:randomly tests/test_skills.py tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play
Exit: 0
Output:
       32926 plugins/factory/skills/land/SKILL.md
    ........................................................................ [ 11%]
    ........................................................................ [ 22%]
    ........................................................................ [ 33%]
    ........................................................................ [ 44%]
    ........................................................................ [ 56%]
    ........................................................................ [ 67%]
    ........................................................................ [ 78%]
    ........................................................................ [ 89%]
    .................................................................        [100%]
    641 passed in 15.11s

### Call 13

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    503 files already formatted

### Call 14

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 555
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/555-factory-lands-through-prs/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

