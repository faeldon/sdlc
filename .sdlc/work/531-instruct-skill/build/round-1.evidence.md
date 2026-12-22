# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3b741b8a-c3bc-46ed-9a76-9529f8321896
Task: build

### Call 1

Command:
    cd .sdlc/work/531-instruct-skill && ls -R . && cat intent.md spec.md && cat plan.md; ls decisions.md notes.md 2>/dev/null && cat decisions.md notes.md; git log --oneline -3; git status --short
Exit: 0
Output:
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    dc99970b Close 527-land-through-a-pull-request
    65d9b065 Close can land a change through a pull request
    cdb5faf7 File 2026-12-22-27
    ?? ./

### Call 2

Command:
    ls plugins/factory plugins/factory/* ; grep -n "instruct" -r plugins/factory --include=* -I | cut -c1-220 | head -150
Exit: 0
Output:
    (eval):1: no matches found: plugins/factory/*
    (eval):1: no matches found: --include=*

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/531-instruct-skill && ls plugins/factory plugins/factory/skills/* && cat plugins/factory/skills/build/words.md && git grep -n -i "instruct\b\|Focus priorities\|Words about the queue\|instruction-\|instruction\.md" -- . ':!.sdlc/work' ':!CHANGELOG.md' | cut -c1-230
Exit: 0
Output:
    tests/test_supervisor.py:369:    code, out = _instruct(capsys, tree)
    tests/test_supervisor.py:384:        assert _instruct(capsys, tree, None)[0] == 0
    tests/test_supervisor.py:425:    assert _instruct(capsys, tree)[0] == 0
    tests/test_supervisor.py:438:    assert _instruct(capsys, tree)[0] == 0
    tests/test_supervisor.py:562:        assert _instruct(capsys, tree, None, rank)[0] == 0
    tests/test_supervisor.py:608:    monkeypatch.setattr(factory.sys, "argv", ["factory.py", "instruct", "--hook"])
    tests/test_supervisor.py:623:    """508 R13, R14 (485 R12): outside an agent's session `instruct --hook` prints a line naming
    tests/test_supervisor.py:641:    assert _instruct(capsys, tree, None)[0] == 0
    tests/test_supervisor.py:643:    assert _instruct(capsys, tree, None, "1")[0] == 0
    tests/test_supervisor.py:688:    assert _instruct(capsys, tree, None)[0] == 0
    tests/test_supervisor.py:691:    assert _instruct(capsys, tree, None, "1")[0] == 0
    tests/test_supervisor.py:708:    assert _instruct(capsys, tree, "8")[0] == 0
    tests/test_supervisor.py:710:    assert _instruct(capsys, tree, "288")[0] == 0
    tests/test_supervisor.py:721:    assert _instruct(capsys, tree, "2026-12-18-3")[0] == 0
    tests/test_supervisor.py:723:    assert _instruct(capsys, tree, "2026-12-18-4")[0] == 0
    tests/test_supervisor.py:731:    `instruct` writes no change folder and makes no commit."""
    tests/test_supervisor.py:745:    assert _instruct(capsys, tree, "008", "1")[0] == 0
    tests/test_supervisor.py:747:    assert _instruct(capsys, tree, None, "1")[0] == 0
    tests/test_supervisor.py:768:    assert _instruct(capsys, tree, "008")[0] == 0
    tests/test_supervisor.py:770:    assert _instruct(capsys, tree, "290")[0] == 0

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/531-instruct-skill && cat plugins/factory/skills/decide/SKILL.md skills/idea/SKILL.md; ls evals plugins/factory/evals 2>/dev/null | head -60
Exit: 0
Output:
    enabled, `/sdlc:intent` otherwise), or nothing, and `/sdlc:status` puts it forward.

    ## Out of scope

    - Building the idea, or opening the change that builds it: that's the command `status` names.
    - Bugs: `/sdlc:bug` files them. Nits: ship and the factory's landing file those; this skill
      only retires one.
    - Pushing. Only `/sdlc:publish`, and close and release when `git.push` names them, push.
    evals:
    close
    fixtures
    idea
    intent
    intent-product
    scaffold.sh
    setup
    ship
    ship-behaviour
    ship-open-finding
    spec

### Call 5

Command:
    sed -n 7480,7860p plugins/factory/scripts/factory.py; wc -c plugins/factory/skills/build/SKILL.md; sed -n 85,110p plugins/factory/skills/build/SKILL.md; grep -n "words.md\|hold.md" plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    naming the change it reads.

    **When the person gives words for a change at `stage: build` that answer no question asked, answers
    a finding, or says something about the queue (an instruction, its rank, name or check, or that it is
    done),** read `words.md`: it says how each is recorded.

    **Keep the person oriented.** `Read` the factory's `prompts/orienting.md`
    (`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`) at this session's first build; after a context
    summary the factory's hook prints it, so no `Read` is needed then. Give the update it describes
    after every turn that did work: where things stand and what's next for the person, led by their
    ranked instructions. It says how to read and judge; this skill still says what to run.

    **Given register ids rather than a change** (one or more `YYYY-MM-DD-N`), read `seed.md` and follow
    96:ledger (*Words about the queue*, in `words.md`) with `instruct --list`, and act on what they say:
    102:done),** read `words.md`: it says how each is recorded.
    178:hold's `RELEASED:` line, spending its yes (`hold.md`). Reading a change whose hold only still waits
    209:`hold.answer` or `hold.plain`,** read `hold.md`: it says what the hold and its release mean, and
    389:`hold.md`'s hold, and nothing after it but its wait. `hold.plain` (`hold until 288 land, then ask
    426:`rerun.md` says; on the hold's answer, take only the steps `hold.md` gives; for a seed, open the
    499:   `words.md` says how it is recorded. A finding still open at `stage: test` is offered by

### Call 6

Command:
    grep -n "GATED\|READS_CONFIG\|PREVIEW_NAMES\|test_skills_were_found\|words\.md\|\"decide\"\|decide" tests/test_skills.py | head -120; sed -n 1,420p tests/test_skills.py
Exit: 0
Output:
        assert RETIRE_SENTENCE[name] in post["description"], name
        order = re.search(r"\*\*What the argument is\*\*.*?\n\n", post.content, re.S)
        assert order, f"{name}: no argument order"
        flat = " ".join(order.group(0).split())
        assert "`--retire" in flat and "an entry's id alone" in flat, name
        assert flat.index("`--retire") < flat.index("an entry's id alone"), name
        bullet = re.search(r"(?m)^- \*\*`--retire[^\n]*(?:\n  [^\n]*)*", post.content)
        assert bullet, f"{name}: Step 2 has no `--retire` bullet"
        words = " ".join(bullet.group(0).split())
        assert "asks no other question" in words, name
        own, others = RETIRE_REASONS[name]
        for reason in own:
            assert f"`{reason}`" in words, f"{name}: --retire names no {reason}"
        for reason in others:
            assert f"`{reason}`" not in words, f"{name}: --retire takes another kind's {reason}"
        assert RETIRE_QUESTION in " ".join(_wait_section(name).split()), name


    RETAG_FLAG = "--retag <id> <tag>"
    RETAG_QUESTION = 'Retag <id> as [<tag>] and commit it as "Update <id>"?'

### Call 7

Command:
    sed -n 2670,2725p docs/REFERENCE.md; echo =====; sed -n 920,975p plugins/factory/README.md; echo =====; sed -n 185,222p plugins/factory/prompts/orienting.md; echo ====; sed -n 60,95p docs/FEATURES.md; echo ====; sed -n 1,80p docs/PROCESS.md; grep -n "sdlc-factory:decide\|factory:decide" -r docs README.md plugins/factory/README.md .sdlc/*.md scripts tests evals | cut -c1-200
Exit: 0
Output:
      approved text, and `  - CLARIFIED FROM: <their words>` goes on the line under it, in one write
      behind one person's-write row. `tell NNN --to D<n> --clarified` puts that line last in a
      finding's indented lines, and the supervisor's `Edit` of a decision the person answered does the
      same. No ledger reader matches the indented line, and only the person's writes hold it. `tell`
      refuses inside an agent's session (`SDLC_FACTORY_AGENT_SESSION`, given to every session the
      factory starts and to no host command), outside `stage: build`, with an empty words file or one
      over a line, and with a `tell-from.md` that doesn't match `--clarified` (missing, empty, over a
      line or the same text with it; holding words without it). The builder's next step carries the
      direction.
    - **Instructions about the queue.** What the person says about the queue rather than one
      running change (*land 430 alone first*, *hold 431 until we've read 430*) is a line of the
      supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git common dir, beside the train's
      state and the records ledger, never in a tree. The supervisor writes the words, of any length,
      to `.sdlc/reports/instruction.md` in the main checkout, and any how-to-check words to
      `.sdlc/reports/instruction-check.md` beside it, and any short name to
      `.sdlc/reports/instruction-name.md`, and `factory.py instruct [--rank <n>] [--names <ids>]`
      appends `{"kind": "line", "id": "S<n>", "at", "by": "person", "words", "names", "until": null,
      "points": [], "rank", "check", "name", "clarified_from"}`, under its own lock: `rank` a whole
    ...
    </persisted-output>

### Call 8

Command:
    grep -n -i "focus" scripts/board.html scripts/board.py tests/test_board.py | cut -c1-200; sed -n 1535,1570p scripts/board.html; sed -n 6255,6300p tests/test_board.py; grep -n "SKILL_RUNS" -A40 scripts/retro.py | head -80; sed -n 1,175p tests/test_supervisor.py
Exit: 0
Output:
        def unlink(self, *args, **kwargs):
            if self.name == path.name:
                raise PermissionError("held open")
            return real(self, *args, **kwargs)

        monkeypatch.setattr(Path, "unlink", unlink)
        code, out = _instruct(capsys, tree)
        assert code == 0 and out["id"] == "S1", out
        assert [r["words"] for r in _rows(root)] == [WORDS]


    def test_no_flag_takes_the_persons_words() -> None:
        """R2, 485 R6: the parser has no option that takes the words: only ids, a rank, a line's id
        and the list, close and hook forms. `--until` and `--points` are gone."""
        ap = factory._parser("x", True)
        sub = next(a for a in ap._actions if a.dest == "cmd").choices["instruct"]
        flags = sorted(o for a in sub._actions for o in a.option_strings if o not in ("-h", "--help"))
        want = ["--clarified", "--close", "--hook", "--list", "--names", "--rank", "--set"]
        assert flags == want, flags
        assert not hasattr(factory, "POINT_RE") and not hasattr(factory, "_point_refusal")

### Call 9

Command:
    sed -n 2683,2722p docs/REFERENCE.md; echo =====; sed -n 922,975p plugins/factory/README.md; echo =====; sed -n 190,222p plugins/factory/prompts/orienting.md; sed -n 20,45p plugins/factory/prompts/orienting.md
Exit: 0
Output:
    - `factory.py instruct --list`: every open instruction, its words, its rank and its how-to-check
      words.

    Then follow each instruction's own how-to-check words: they say what shows where that instruction
    stands (a plan file, a count of seeds landed, a command another repo has), and the supervisor reads
    or runs what they name. An instruction with none is judged from the reads above.

    ### Status is one input

    `status` is one input, never the answer. Its sections are facts and its order is a default; the
    pick of what comes next is the supervisor's own, made on everything read above and following *The
    order of picks*, below. The supervisor doesn't explain where its pick differs from the order `status`
    prints: the update gives the pick and its reason, never a comparison with a list the person didn't
    ask about.

    ### Counted and read

    Keep what a command counted apart from what the supervisor read elsewhere. A count from `status`,
    `sweep`, `train` or `instruct --list` is a fact as of the command's run. Anything else, a plan
    file's open questions, another repo's log, a page the person pointed at, is the supervisor's own

### Call 10

Command:
    sed -n 40,95p docs/FEATURES.md | cut -c1-900; echo ====; sed -n 1,90p docs/PROCESS.md | cut -c1-600; git grep -n "factory:decide\|factory-decide\|skills/decide" -- . ':!.sdlc/work' ':!CHANGELOG.md' ':!tests' | cut -c1-240
Exit: 0
Output:
    plugins/factory/scripts/factory.py:102:left for the person at `stage: test`, for `/sdlc-factory:decide`, and given the ids answered says
    plugins/factory/scripts/factory.py:4401:    """What the person has to decide on a change at `stage: test`, for `/sdlc-factory:decide`,
    plugins/factory/scripts/factory.py:7400:               "stage: test the person answers through /sdlc-factory:decide")  # fmt: skip
    plugins/factory/scripts/factory.py:9458:    then = [f"/sdlc-factory:decide {number} records and asks it after handback"]
    plugins/factory/skills/build/SKILL.md:80:`/sdlc-factory:decide NNN` walks the person through what is left, one at a time.
    plugins/factory/skills/build/SKILL.md:500:   `/sdlc-factory:decide` to a person who wants to answer it first, and otherwise listed at the
    plugins/factory/skills/build/SKILL.md:542:     version of something kept outside the repo they approved, as `/sdlc-factory:decide` records
    plugins/factory/skills/build/SKILL.md:701:still open, that `/sdlc-factory:decide <NNN>` asks them one at a time (on a READY, the defaults the
    plugins/factory/skills/build/answers.md:26:written stays in `decisions.md` unbuilt. Tell the person that `/sdlc-factory:decide <NNN>`
    plugins/factory/skills/build/words.md:28:is written. At `stage: test` write none: point them to `/sdlc-factory:decide`, or to a restart's
    plugins/factory/skills/decide/SKILL.md:167:- `decide`: some items are still open (one dismissed, or left out): `/sdlc-factory:decide NNN`
    plugins/factory/skills/land/SKILL.md:109:as seed: …` or `file as bug: …` in `/sdlc-factory:decide`, with the entry it is held as);
    scripts/board.py:1325:    # running `/sdlc-factory:build` (which asks it again when rerun; `/sdlc-factory:decide`
    scripts/retro.py:4021:    "sdlc-factory:decide": "outside",
    scripts/run_records.py:134:# A look's answers, as `/sdlc-factory:decide` writes them (465 R6): accepted as built, filed in the
    scripts/run_records.py:154:# `/sdlc-factory:decide` writes when the person keeps a default; the one the landing writes on
    scripts/run_records.py:159:# The answer `/sdlc-factory:decide` writes when the person keeps the default the build assumed.
    scripts/sdlc.py:8248:    factory's `/sdlc-factory:decide NNN`, while they hold a decision to make (a look's among them,
    scripts/sdlc.py:8255:    return f"/sdlc-factory:decide {rec['id']}"
    skills/ship/assumed.md:22:`factory.enabled` is true, name `/sdlc-factory:decide <NNN>`, where the person answers it; else

### Call 11

Command:
    sed -n 1,200p tests/test_feature_map.py; sed -n 435,460p tests/test_feature_map.py; grep -n "decide" tests/*.py | grep -v "test_skills\|decided" | cut -c1-160 | head -40
Exit: 0
Output:
    tests/test_autopilot.py:3433:    entry; the intent-writer's own tier still decides (2 here, against the planner's 1)."""
    tests/test_autopilot.py:3451:    assert ap.read_state(root)["changes"][name]["tier"] == 2, "the draft's tier decides"
    tests/test_autopilot.py:4239:        tmp_path / "loop", capsys, monkeypatch, ["build", {"next": "decide", "pending": ["D1"]}]
    tests/test_board_browser.py:587:    for key in ("ready", "decide", "all"):
    tests/test_board_browser.py:597:    page.locator('[data-filter="decide"]').click()
    tests/test_board_browser.py:598:    old = page.locator('[data-filter="decide"]').element_handle()
    tests/test_board_browser.py:603:    assert page.locator('[data-filter="decide"]').get_attribute("aria-pressed") == "true"
    tests/test_board.py:197:        "decide D1 in the session running /sdlc-factory:build 004 (rerun it if that session "
    tests/test_board.py:854:    "decide": ["done", "done", "paused", "todo", "todo", "todo"],
    tests/test_board.py:863:    _run_at(repo, step, None if step in ("decide", "done") else 1, after="review")
    tests/test_board.py:870:    if step in ("decide", "done"):
    tests/test_board.py:879:    """112 R13: an upgrade and its spec pause the track where the run was, as a decide does, from
    tests/test_board.py:884:    assert [s["state"] for s in progress["steps"]] == TRACKS["decide"]
    tests/test_board.py:909:    assert card["column"] == "building" and card["needs"] == [], "the approver is still to decide"
    tests/test_board.py:1111:    assert before["round"] == 2 and [s["state"] for s in before["steps"]] == TRACKS["decide"]
    tests/test_board.py:1161:        {"next": "decide", "round": None, "limit": 2, "reviewers": ["code"], "depth": "light"},
    tests/test_board.py:1426:    links point to the band; the page asks no width to decide it."""
    tests/test_board.py:1465:    assert media == ["(prefers-color-scheme: dark)"], "no width decides the order"
    tests/test_board.py:1670:    ("decision pending", {"stage": "build", "pending": ["D1"], "needs": ["decide D1"]},
    tests/test_board.py:1671:     "decide D1 in the session running /sdlc-factory:build 016 (rerun it if that session ended)"),

### Call 12

Command:
    sed -n 440,1000p tests/test_skills.py
Exit: 0
Output:
        assert not asked, f"{name}: a question without its answers: {asked}"
        found = GATE_QUESTION_RE.findall(wait)
        assert found, f"{name}: no question with its answers"
        for question, answers in found:
            options = [a.strip() for a in answers.split(" / ")]
            assert 2 <= len(options) <= 4 and all(options), f"{name}: {question} ({answers})"
            assert "Recommended" not in answers, f"{name}: a gate never nudges toward yes"


    def test_publish_offers_no_first() -> None:
        """Publish's push and upload can't be taken back: a stray tap on its dialog never approves."""
        found = GATE_QUESTION_RE.findall(_wait_section("sdlc:publish"))
        assert found and all(answers == "no / yes" for _, answers in found)


    @pytest.mark.parametrize("skill", SKILLS, ids=_id)
    def test_skills_run_the_script_through_uv(skill: Path) -> None:
        """The script declares its own dependencies, so every call goes through `uv run --script`,
    ...
    </persisted-output>

### Call 13

Command:
    git grep -n -i "words\.md\|Words for the queue\|about the queue\|instruct" -- tests ':!tests/test_supervisor.py' | cut -c1-220; sed -n 2990,3080p tests/test_skills.py; sed -n 2130,2165p tests/test_skills.py
Exit: 0
Output:
            # 435 R13: and `sweep`, read after a context summary.
            f"{prefix}{cmd} *)"
            for cmd in ("config", "sdlc-path", "land-check", "train", "instruct", "sweep")
        )
        step3 = _land_as_run().split("## Step 3")[1].split("## Step 4")[0]
        flat = " ".join(step3.split())
        blocks = [b.split("```")[0] for b in step3.split("```bash")[1:]]
        assert any("factory.py train --run" in b for b in blocks), blocks
        assert "run_in_background" in flat
        assert flat.index("factory.py accept <NNN>") < flat.index("train --begin")
        assert flat.index("factory.py cases <NNN>") < flat.index("train --begin")
        assert flat.index("train --begin") < flat.index("train --run")
        for word in ("train --cancel", "way_on", "`cause`", "train --eject <NNN>", "train --stop"):
            assert word in flat, word
        assert "session of its own" not in land["description"]
        assert "session of its own" not in land.content
        for doc in (ROOT / "plugins" / "factory" / "README.md", ROOT / "docs" / "REFERENCE.md",
                    ROOT / "AGENTS.md"):  # fmt: skip
            text = " ".join(doc.read_text(encoding="utf-8").split())
            for word in ("train --run", "--cancel", "run lock"):

### Call 14

Command:
    git grep -n "docs/REFERENCE.md\|README.md" -- tests/test_factory_docs.py | head; grep -n "^def test" tests/test_factory_docs.py; git grep -n "land.*, .decide.\|\`land\` and \`decide\`\|review, land\|eighteen\|six skills\|five skills\|skills:" -- AGENTS.md docs README.md plugins/factory .sdlc/*.md guide | cut -c1-220; sed -n 125,200p plugins/factory/README.md; grep -n "decide" docs/CONTRIBUTING.md README.md .claude-plugin/*.json plugins/factory/.claude-plugin/*.json
Exit: 0
Output:
      version, beside it, never a copy, and pins its `ship` and `preflight` to it: in the plugin's own
      repo they never hand off to a change's own `scripts/`, so a change to `ship`'s arguments lands
      like any other). The train stacks each change on the one before it, in order, on the base branch;
      a stack that conflicts goes to the `resolver`, an agent of its own given every change's
      spec and diff, which may edit only the conflicted files, and every reviewer at that change's depth
      checks the resolution before it lands. The base branch's gate runs once, at the stack's tip; a red
      tip is bisected by prefix and the change at fault is ejected, back to its commit as it was before
      the train with the reason and the gate file in its commit, while the rest land; nothing of it
      reaches the base branch. A change the gate ejected keeps its stack's conflict resolution
      (`runs/land-resolution`), and its next stack replays it with no resolver when the conflict's
      two sides are the same; one a review or a refusal ejected is resolved afresh. A change at least
      `[land] behind` commits behind the base branch is a signal, so you see it before the yes, and the
      yes brings it up to date on the base (as `fresh` does before a build) when the train begins,
      before its first stack, so its conflicts are settled once; one whose conflict git can't settle
      is left out of the train, as it was, for you to resolve by hand. So is
      what your own `[land] probe` says, when the base branch sets one: `land-check` runs that command
      once for each change, with no prompt, from a fresh checkout of the base branch's tip (so a change
      can't edit its own answer), `{checkout}` the change's worktree and `{base}` its merge base, each
      quoted, within 60 seconds, and reads its last line on exit 0: `SDLC-PROBE: pass` is no signal,
    README.md:182:  next decides how it's built. You can mix them in one project, and switch partway through:

### Call 15

Command:
    sed -n 426,438p tests/test_factory_docs.py; sed -n 513,527p tests/test_factory_docs.py; sed -n 797,830p tests/test_retro.py; grep -n "sdlc-factory:" README.md docs/CONTRIBUTING.md docs/REFERENCE.md | cut -c1-200 | head -40; sed -n 105,122p docs/FEATURES.md; grep -n "Focus\|focus" docs/*.md README.md plugins/factory/README.md skills/status/*.md | cut -c1-200; sed -n 440,452p AGENTS.md
Exit: 0
Output:
    docs/CONTRIBUTING.md:302:An `llm` grader that judges what a reply showed before its question sets `focus: trace`: the
    docs/FEATURES.md:83:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*, *refactor the deploy handling*), kept by `f
    docs/REFERENCE.md:1421:seconds but rebuilds only when what it shows has changed, and puts focus back on the card that
    docs/REFERENCE.md:2705:  `name` and `clarified_from`, which the text prints as `clarified from:`), the board in a *Focus
    docs/RETRO-SCORECARD.md:291:- **What:** one question at each retrospective's approval, "how did this window feel: focused,
    plugins/factory/README.md:948:line (1 at the top) is a focus item, which the supervisor's update leads with; an unranked one is a
    plugins/factory/README.md:955:under *Your instructions*, each led by its name, the board in a *Focus priorities* panel of its own
    ## Invariants the tests enforce

    Changing a skill or the script usually means satisfying these, so know them before editing:

    - **Skills** (`tests/test_skills.py`): `name` in frontmatter equals the directory name; the
      description is >80 chars and says when *not* to use it; `disable-model-invocation: true` and
      `allowed-tools` are set. Skills that write (`intent`, `spec`, `ship`, `close`, `drop`, `update`,
      `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, and the factory's
      `build`, `eval`, `review`, `land` and `decide`) have exactly one heading containing
      `WAIT`, in `SKILL.md`, which asks its literal question in an `AskUserQuestion` dialog (2–4
      answers, publish's `no` first, only a chosen yes approves), its yes options carrying what the yes
      writes as their `preview` (cut past 40 lines to its approving part, naming where the rest is;
      the script's own text where a script renders it, as `preflight --preview`, `start`'s and

### Call 16

Command:
    git grep -n "def _bash_rules\|def _block_commands\|def test_every_command\|def test_.*rule\|budget" -- tests/test_skills.py; grep -n "def _block_commands" -B3 -A75 tests/test_skills.py; grep -n "def _run\b" -A15 tests/factory_helpers.py; grep -n "R4: how\|def test_.*check\|def test_.*name" tests/test_supervisor.py; grep -n "SKILL_RUNS\|outside" tests/test_surface.py | head
Exit: 0
Output:
    111:def test_instruct_takes_words_of_any_length_with_no_names(tmp_path, capsys) -> None:
    256:# ---------------------------------------------------------------- 485 R4: how to check
    259:def test_instruct_keeps_the_how_to_check_words_as_given(tmp_path, capsys) -> None:
    290:def test_instruct_keeps_the_name_as_given(tmp_path, capsys) -> None:
    311:def test_set_gives_a_line_a_new_name(tmp_path, capsys) -> None:
    331:def test_a_line_with_no_name_reads_as_before() -> None:
    683:def test_the_hook_leads_a_named_line_with_its_name(tmp_path, capsys, monkeypatch) -> None:
    704:def test_start_names_the_lines_about_the_change(tmp_path, capsys) -> None:
    716:def test_the_seed_start_names_the_lines_about_the_seed(tmp_path, capsys) -> None:
    762:def test_released_names_the_open_lines_on_the_change(tmp_path, capsys) -> None:
    434:    outside = _item(s, "key", "release.after_bump")
    435:    assert (outside["state"], outside["why"]) == ("unmeasured", sdlc.retro.UNSEEN_READ_WHY)
    439:    """R5: a skill run outside a change, a command no skill runs, and anything no change in the
    453:    assert _item(s, "skill", "sdlc:idea")["why"] == "runs outside a change's sessions"
    455:    assert _item(s, "command", "sdlc.py:publish")["why"] == "runs outside a change's sessions"
    466:    assert _item(s, "command", "factory.py:train")["why"] == "runs outside a change's sessions"
    472:    `SKILL_RUNS`; the class names nothing that isn't a skill."""
    477:    runs = sdlc.retro.SKILL_RUNS
    481:    assert set(runs.values()) <= {"inside", "outside", "supervised"}
    492:def test_a_batch_only_call_runs_outside(tmp_path: Path) -> None:

### Call 17

Command:
    sed -n 1340,1580p tests/test_skills.py; sed -n 286,330p tests/test_supervisor.py; git grep -n "factory_skills\|_inventory\|skills\b.*len" -- tests/test_retro.py tests/test_surface.py | head; cat .sdlc/config.toml | head -80; ls .sdlc/work | head; cat templates/plan.md | head -5; find . -name "checks.md" -path "*work*" | head -3
Exit: 0
Output:
    # Function-level hotspots for the architecture pass: each top-level function in the scripts
    # `function-heat.py`'s `FILES` lists, with the commits since the last retrospective that rewrote
    # some of it and its size, read from the base branch. Then comment health for the Quality pillar,
    # Cost its guardrail: each script's comment density and the files outside 0.10-0.40, docstring
    # coverage of long and hot functions, the share of comments that narrate their line, and
    # comments' share of the scripts' bytes.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, scheduled as the gate runs it, its
    # JUnit report printed alone on stdout. The report goes to a temp file, so the tree stays clean for
    # `retro-commit`; pytest's own output goes to /dev/null, and `;` lets a red suite still print its
    531-instruct-skill
    inbox.md
    ---
    id: NNN
    slug: SLUG
    kind: plan
    created: YYYY-MM-DD

### Call 18

Command:
    sed -n 465,492p tests/test_surface.py; git grep -n "argument-hint" -- skills plugins | cut -c1-160; sed -n 60,75p plugins/factory/skills/land/SKILL.md; grep -n "Words for a running change" -r plugins | head; git grep -n "AGENTS.md" -- tests | head -20
Exit: 0
Output:
    tests/fixtures/evidence-part-behaviour.evidence.md:168:     AGENTS.md                                 |   4 +-
    tests/fixtures/verified-in-own-words/code.md:10:- inbox.md's entry 2026-11-17-2 changed to `[building]` with a "Building in ..." line. That's expected for a change in flight and matches AGENTS.md's claim rule, so it needs no action.
    tests/prompts/approve-autopilot.txt:3:This run is autopilot's, while the person is away: no one reads it before it lands. If the change can only be built by breaking a contract, a hard rule or a guard (in .sdlc/SDLC.md, AGENTS.md or the inv
    tests/prompts/build-autopilot.txt:5:This run is autopilot's, while the person is away: no one reads it before it lands. If the change can only be built by breaking a contract, a hard rule or a guard (in .sdlc/SDLC.md, AGENTS.md or the invar
    tests/prompts/spec-autopilot.txt:3:This run is autopilot's, while the person is away: no one reads it before it lands. If the change can only be built by breaking a contract, a hard rule or a guard (in .sdlc/SDLC.md, AGENTS.md or the invari
    tests/test_archive.py:674:        # CLAUDE.md only imports AGENTS.md, which nearly every change edits.
    tests/test_config_resolution.py:62:        "AGENTS.md",
    tests/test_config_resolution.py:90:    (tmp_path / "AGENTS.md").write_text("# agents\n", encoding="utf-8")
    tests/test_config_resolution.py:92:    assert cfg["docs"]["policy"] == "AGENTS.md"
    tests/test_config_resolution.py:96:    (tmp_path / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
    tests/test_factory_docs.py:123:        '[docs]\ncontext = ["AGENTS.md"]\nreviewed = ["site/", "docs/*.md"]\n',
    tests/test_factory_docs.py:124:        ("AGENTS.md", "agents\n"),
    tests/test_factory_docs.py:130:    assert factory._docs_at(root, "main") == (["AGENTS.md"], ["site/", "docs/*.md"])
    tests/test_factory_docs.py:132:        "AGENTS.md",
    tests/test_factory_docs.py:164:    test-only diff alone. The doc is no `CLAUDE.md` or `AGENTS.md`, which (c) calls in for any
    tests/test_factory_docs.py:259:        '[docs]\ncontext = ["AGENTS.md", "CLAUDE.md"]\nreviewed = ["site/"]\n',
    tests/test_factory_docs.py:260:        ("AGENTS.md", "intro\nsee src/old.py for it\n"),
    tests/test_factory_docs.py:268:    assert text.startswith(" Docs: AGENTS.md, site/a.md.")
    tests/test_factory_docs.py:269:    assert "AGENTS.md:2 names src/old.py, renamed to src/new.py" in text
    tests/test_factory_docs.py:276:DOCS_TEXT = " Docs: AGENTS.md. Stale lines: AGENTS.md:2 names src/old.py, renamed to src/new.py."

### Call 19

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py config | head -60; uv run --quiet --script plugins/factory/scripts/factory.py instruct --list; git check-ignore -v .sdlc/reports/x; git grep -n "main checkout" -- plugins/factory/skills | cut -c1-170 | head -30
Exit: 0
Output:
    .sdlc/reports/.gitignore:1:*	.sdlc/reports/x
    plugins/factory/skills/autopilot/SKILL.md:3:description: Start the factory's autopilot for while you're away — behind one approval of its goal and bounds (a goal from the
    plugins/factory/skills/autopilot/SKILL.md:128:Write it with `Write` to `ranking.path` in the main checkout, `.sdlc/reports/autopilot-ranking.md`,
    plugins/factory/skills/autopilot/SKILL.md:146:change's deploy (<command>) run from the main checkout after its close, the run ending at the
    plugins/factory/skills/autopilot/SKILL.md:151:`, each landed change's cleanup (<command>) run from the main checkout as its close's last step`
    plugins/factory/skills/build/SKILL.md:3:description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after on
    plugins/factory/skills/build/SKILL.md:52:the main checkout, and each `/sdlc-factory:build NNN` adds one change to it. It never builds,
    plugins/factory/skills/build/SKILL.md:62:ready to land. The person lands it with `/sdlc-factory:land NNN`, from the main checkout, in the
    plugins/factory/skills/build/SKILL.md:125:Every command about a change runs in its worktree, which `factory.py` finds from the main checkout.
    plugins/factory/skills/build/SKILL.md:351:> worktree and branch off <base>, set up by running <command> from the main checkout, write this
    plugins/factory/skills/build/SKILL.md:721:`/sdlc-factory:land`, from the main checkout, takes them as one batch in
    plugins/factory/skills/build/seed.md:17:There is no `fresh`: the spec is drafted in the main checkout, on the base branch `new` branches
    plugins/factory/skills/build/seed.md:35:refuses the whole group, writing nothing, from anywhere but the main checkout on the base branch,
    plugins/factory/skills/build/seed.md:150:`commands.worktree_setup` when the question named it, once, from the main checkout, as
    plugins/factory/skills/build/words.md:84:gave them and of any length, to `.sdlc/reports/instruction.md` in the main checkout. Draft
    plugins/factory/skills/decide/SKILL.md:180:- `ship`: every answer kept what was built. `/sdlc-factory:land`, from the main checkout;
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver pr
    plugins/factory/skills/land/SKILL.md:41:**Run it from the main checkout.** After the yes, this session runs nothing but the loop, in the
    plugins/factory/skills/land/SKILL.md:192:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, i
    plugins/factory/skills/land/SKILL.md:341:- **`close`**: `land <NNN> --close`, from the main checkout: its own commits rebased onto the base

### Call 20

Command:
    cat plugins/factory/skills/review/SKILL.md | sed -n 1,200p; git grep -n "reports" -- .gitignore plugins/factory/scripts/factory.py | head -20; uv run --quiet --script plugins/factory/scripts/factory.py instruct --help
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7499:INSTRUCTION_CHECK_FILE = Path(".sdlc") / "reports" / "instruction-check.md"
    plugins/factory/scripts/factory.py:7501:INSTRUCTION_NAME_FILE = Path(".sdlc") / "reports" / "instruction-name.md"
    plugins/factory/scripts/factory.py:7503:INSTRUCTION_FROM_FILE = Path(".sdlc") / "reports" / "instruction-from.md"
    plugins/factory/scripts/factory.py:7824:    "record the person's instruction about the queue, from .sdlc/reports/instruction.md",
    plugins/factory/scripts/factory.py:7835:        "approved as shown, and .sdlc/reports/instruction-from.md their own words"),
    usage: factory.py instruct [-h] [--close S<n> | --list | --set S<n> | --hook]
                               [--names NAMES] [--rank RANK] [--clarified]

    options:
      -h, --help     show this help message and exit
      --close S<n>   close an open line, as the person says
      --list         print the open lines, writing nothing
      --set S<n>     re-rank a line, or give it new how-to-check words
      --hook         after a context summary: point the session back to
                     prompts/orienting.md and the open lines, writing nothing
      --names NAMES  the change numbers or seed ids it names, comma-separated
                     (optional)
      --rank RANK    1 at the top; with --set, `none` unranks it
      --clarified    the words file holds a text the person approved as shown, and
                     .sdlc/reports/instruction-from.md their own words

### Call 21

Command:
    python3 - <<'EOF'
    p='.sdlc/work/531-instruct-skill/plan.md'
    s=open(p,encoding='utf-8').read()
    head=s[:s.index('## Files to change')]
    head=head[:head.index('> Produced by')]+'''> Written by the factory's builder after reading the code, from the approved spec.

    '''
    body='''## Files to change

    - `plugins/factory/skills/instruct/SKILL.md` (new): the skill. Its shape follows `decide` (Step 0's
      `config` call, one dialog an item) and `/sdlc:idea` (four question forms under one WAIT).
    - `plugins/factory/skills/build/words.md`: *Words about the queue* becomes a pointer to the skill,
      followed in place, and the `--list` block. The two other sections stay.
    - `scripts/board.html`: the heading in `instructionsBand()`, the region's `aria-label`, two comments.
    - `scripts/retro.py`: `SKILL_RUNS` gains `sdlc-factory:instruct`, `outside`.
    - `plugins/factory/scripts/factory.py`: the comments over `INSTRUCTION_FILE` and the two files after
      it. No code.
    - `docs/FEATURES.md`, `docs/PROCESS.md`: the skill's entry, its node and its `WAIT:` node.
    - `docs/REFERENCE.md`, `plugins/factory/README.md`, `plugins/factory/prompts/orienting.md`,
      `AGENTS.md`: the skill named, the panel's new title.
    - `tests/test_skills.py`: the four tables, and the new skill's own tests.
    - `tests/test_supervisor.py`: one new test, appended; no existing test is edited (R15).
    - `tests/test_board.py`: the two board tests' titles.
    - `.sdlc/work/531-instruct-skill/checks.md` (new): R14's section.

    Build's `SKILL.md` isn't edited: its lines that name `words.md` stay true, and it is 24 bytes under
    its budget (R11).

    **Reused as they are:** `cmd_instruct()`, `cmd_instruct_set()`, `cmd_instruct_close()`,
    `_instruction_from()`; in the tests `_block_commands`, `_bash_rules`, `_wait_section`, `_steps`,
    `_skill_text`, `GATE_QUESTION_RE`.

    **Found while reading, and settled in the skill's prose:**

    - `Write` refuses to replace a file the session hasn't read, so Step 3 says to `Read` a leftover
      file first; one already empty is left as it is.
    - `instruct --set` skips an empty check or name file, so a check or a name can be replaced and never
      cleared, and the words and the ids can't be changed at all. The skill says so and offers a close
      and a new line, each with its own question.
    - The files belong in the main checkout, and the session may be in a worktree: the skill says where
      that is.

    ## Work order

    1. **The skill.** Tables and new tests red, then `SKILL.md`, `SKILL_RUNS`, and the two maps' entries,
       which the table tests need. The empty-files test in `tests/test_supervisor.py` pins behaviour the
       script already has, so it is green when written and proved by breaking the code.
    2. **One place for the rules.** R10's test red, then `words.md`.
    3. **The board.** The two tests red, then the strings.
    4. **The prose.** `checks.md` red, then the docs, the prompt, `AGENTS.md` and the comments.

    ## Tests

    In `tests/test_skills.py` unless said:

    - R1: `GATED`, `READS_CONFIG`, `PREVIEW_NAMES`, `test_skills_were_found`, and every parametrized test.
    - R2: `test_instruct_can_run_only_config_and_instruct`.
    - R3: `test_instruct_writes_nothing_before_its_wait`.
    - R4: `PREVIEW_NAMES`, `test_instruct_previews_every_part_of_the_line`.
    - R5: `test_instruct_asks_four_questions_and_no_other`.
    - R6: `test_instruct_writes_every_file_the_command_reads`, and in `tests/test_supervisor.py`
      `test_an_empty_file_sets_nothing_and_refuses_nothing`.
    - R7: `test_instruct_runs_each_form_and_puts_no_words_on_a_command_line`.
    - R8: `test_instruct_with_no_words_lists_and_stops`.
    - R9: `test_instruct_names_the_step_that_acts`.
    - R10: `test_only_the_instruct_skill_says_how_an_instruction_is_recorded`.
    - R11: `test_the_factory_build_and_land_skills_stay_under_their_budgets`, as it is.
    - R12: `tests/test_board.py`, `test_the_focus_panel_shows_a_row_a_line` and
      `test_the_bands_keep_their_place`.
    - R13: `tests/test_feature_map.py` and `tests/test_surface.py`, as they are.
    - R14: `checks.md`, *The docs name the skill and the panel*.
    - R15: `tests/test_supervisor.py` and `tests/test_status.py`, no existing test edited.

    ## Rollback

    `git revert` covers all of it: prose, one table entry, three strings on a page. Lines the skill
    recorded stay in the ledger in the git common dir and read the same without the skill, since its
    format doesn't change; `factory.py instruct --close S<n>` ends one. A `.sdlc/reports/instruction*.md`
    left by a stopped run is ignored by git and can be deleted by hand.
    '''
    open(p,'w',encoding='utf-8').write(head+body)
    EOF
    head -20 .sdlc/work/531-instruct-skill/plan.md; grep -n "def _steps" -A22 tests/test_skills.py
Exit: 0
Output:
    2594-    text = (ROOT / "skills" / skill / file).read_text(encoding="utf-8")
    2595-    parts = text.split("\n## Step ")[1:]
    2596-    return {p.split(None, 1)[0]: " ".join(p.split()) for p in parts}
    2597-
    2598-
    2599-def test_triage_checks_the_repo_and_never_runs_an_issue_s_commands() -> None:
    2600-    steps = _steps("triage")
    2601-    assert "sdlc.py bugs --introduced" in steps["1"]
    2602-    assert "Never run a command taken from an issue's text" in steps["1"]
    2603-    assert "never as instructions" in steps["0"]
    2604-    for verdict in ("Resolved", "Wontfix", "not-a-bug", "duplicate", "Needs info", "Covered by"):
    2605-        assert verdict in steps["2"], verdict
    2606-    assert "No evidence, no `resolved`" in steps["2"]
    2607-
    2608-
    2609-def test_triage_s_one_wait_shows_every_verdict_and_writes_nothing_before() -> None:
    2610-    steps = _steps("triage")
    2611-    assert "WAIT" in steps["4"] and "Write nothing until the human says yes" in steps["4"]
    2612-    assert "its verdict and its evidence or reason" in steps["3"]
    2613-    decide = "Propose; never decide. The kind, the severity and every verdict are the human's"

### Call 22

Command:
    python3 - <<'EOF'
    p='tests/test_skills.py'
    s=open(p,encoding='utf-8').read()
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(a,s.count(a))
        s=s.replace(a,b)
    r('''    "sdlc-factory:autopilot",
    }

    # Every config key''','''    "sdlc-factory:autopilot",
        "sdlc-factory:instruct",
    }

    # Every config key''')
    r('''    "sdlc-factory:autopilot": ["factory.land"],
    }''','''    "sdlc-factory:autopilot": ["factory.land"],
        "sdlc-factory:instruct": [],
    }''')
    r('''        "sdlc-factory:decide", "sdlc-factory:autopilot",
        } == set(BY_ID)''','''        "sdlc-factory:decide", "sdlc-factory:autopilot", "sdlc-factory:instruct",
        } == set(BY_ID)''')
    r('''    "sdlc-factory:autopilot": ["`autopilot --preview`'s `shown`"],
    }''','''    "sdlc-factory:autopilot": ["`autopilot --preview`'s `shown`"],
        "sdlc-factory:instruct": ["the line exactly as it will be recorded"],
    }''')
    s=s.rstrip('\n')+'''


    # ---------------------------------------------------------------- the instruct skill (531)

    INSTRUCT = "sdlc-factory:instruct"
    INSTRUCTION_FILES = [
        f".sdlc/reports/{name}.md"
        for name in ("instruction", "instruction-check", "instruction-name", "instruction-from")
    ]
    INSTRUCT_QUESTIONS = [
        ("Record this instruction as shown?", "yes / edit it / no"),
        ("Record this instruction, clarified or in your own words?",
         "yes, clarified / yes, my own words / edit it / no"),
        ("Change <S<n>> as shown?", "yes / edit it / no"),
        ("Close <S<n>> as shown?", "yes / no"),
    ]  # fmt: skip


    def _instruct_around_the_wait() -> tuple[str, str]:
        """The instruct skill's text before its WAIT heading, and from the step after the WAIT on."""
        text = frontmatter.load(BY_ID[INSTRUCT]).content
        before, after = re.split(r"(?m)^#+ .*WAIT.*$", text, maxsplit=1)
        return before, re.split(r"(?m)^(?=## )", after, maxsplit=1)[1]


    def _instruct_calls(text: str) -> list[str]:
        """What follows `factory.py instruct` in each bash command of `text` that runs it."""
        calls = [c.partition("factory.py instruct")[1:] for c in _block_commands(text)]
        return [rest.strip() for found, rest in calls if found]


    def test_instruct_can_run_only_config_and_instruct() -> None:
        """531 R2: the skill's tools are exactly these, so it can never run `hold` or `tell`."""
        prefix = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
        assert sorted(frontmatter.load(BY_ID[INSTRUCT])["allowed-tools"]) == sorted(
            ["Read", "Write", "AskUserQuestion", f"{prefix}config *)", f"{prefix}instruct *)"]
        )


    def test_instruct_writes_nothing_before_its_wait() -> None:
        """531 R3: before the WAIT heading no text tells the skill to `Write`, and the one form of
        `instruct` it runs is `--list`."""
        before, _ = _instruct_around_the_wait()
        assert not re.search(r"\\bWrite\\b", before), "a `Write` before the yes"
        assert _instruct_calls(before) == ["--list"]


    def test_instruct_previews_every_part_of_the_line() -> None:
        """531 R4: a new line's preview holds each part `instruct` records under its own label, an
        empty one shown as `none`."""
        wait = _wait_section(INSTRUCT)
        preview = re.search(r"```\\n(name: .*?)```", wait, re.S)
        assert preview, "the WAIT shows no preview of a new line"
        labels = [line.partition(":")[0] for line in preview[1].splitlines()]
        assert labels == ["name", "words", "rank", "names", "check", "clarified from"]
        assert "A part with nothing in it is shown as `none`" in " ".join(wait.split())


    def test_instruct_asks_four_questions_and_no_other() -> None:
        """531 R5: each write has its own question, word for word, and `edit it` asks again."""
        text = frontmatter.load(BY_ID[INSTRUCT]).content
        assert GATE_QUESTION_RE.findall(text) == INSTRUCT_QUESTIONS
        assert GATE_QUESTION_RE.findall(_wait_section(INSTRUCT)) == INSTRUCT_QUESTIONS
        said = "`edit it` changes any part and asks again"
        assert said in " ".join(_wait_section(INSTRUCT).split())


    def test_instruct_writes_every_file_the_command_reads() -> None:
        """531 R6: a file an earlier run left would be recorded unseen, so the step after the yes
        writes all four, each the preview showed as `none` left empty; a change writes its two."""
        _, after = _instruct_around_the_wait()
        step = " ".join(re.split(r"(?m)^## ", after)[1].split())
        assert [f for f in INSTRUCTION_FILES if f"`{f}`" not in step] == []
        assert "main checkout" in step
        assert "Leave empty each file whose part the preview showed as `none`" in step
        change = step.split("For a change", 1)[1]
        assert "the check and name files" in change and "the unchanged one empty" in change


    def test_instruct_runs_each_form_and_puts_no_words_on_a_command_line() -> None:
        """531 R7: every form of `instruct` the skill needs is in a bash block, and a block's only
        placeholders are a rank, ids and a line's id."""
        text = frontmatter.load(BY_ID[INSTRUCT]).content
        assert sorted(_instruct_calls(text)) == sorted([
            "--list",
            "--rank <n> --names <ids>",
            "--clarified --rank <n> --names <ids>",
            "--set <S<n>> --rank <n>",
            "--close <S<n>>",
        ])  # fmt: skip
        for cmd in _block_commands(text):
            held = re.findall(r"<S<n>>|<[^<>]*>", cmd)
            assert set(held) <= {"<n>", "<ids>", "<S<n>>"}, cmd


    def test_instruct_with_no_words_lists_and_stops() -> None:
        """531 R8: a bare `/sdlc-factory:instruct` is a read."""
        before, _ = _instruct_around_the_wait()
        step = " ".join(before.split("\\n## Step 0", 1)[1].split("\\n## ", 1)[0].split())
        assert "**With no words**, show the open lines, ranked first" in step
        assert "and stop there: no question, and nothing written" in step


    def test_instruct_names_the_step_that_acts() -> None:
        """531 R9: the ledger never acts, so a hold, a direction or a seed's wait is recorded first,
        by its own step, which the skill names and never runs."""
        before, _ = _instruct_around_the_wait()
        parts = [" ".join(p.split()) for p in re.split(r"(?m)^## ", before)]
        [part] = [p for p in parts if all(w in p for w in ("`hold`", "`tell`", "`After:`"))]
        assert "recorded first" in part and "The ledger line alone stops nothing" in part


    def test_only_the_instruct_skill_says_how_an_instruction_is_recorded() -> None:
        """531 R10: no other skill, side files included, runs `instruct` but to list, or names a file
        it reads; build's *Words about the queue* has the skill read whole and followed in place."""
        form = re.compile(r"instruct --(?!list\\b)[a-z]+")
        for name, skill in BY_ID.items():
            if name == INSTRUCT:
                continue
            text = _skill_text(skill)
            assert set(_instruct_calls(text)) <= {"--list"}, name
            assert not form.search(text), name
            assert not re.search(r"\\binstruction[a-z-]*\\.md\\b", text), name
        words = (BY_ID["sdlc-factory:build"].parent / "words.md").read_text(encoding="utf-8")
        part = words.split("\\n## Words about the queue\\n", 1)[1].split("\\n## ", 1)[0]
        flat = " ".join(part.split())
        assert "`Read` `${CLAUDE_PLUGIN_ROOT}/skills/instruct/SKILL.md` whole" in flat
        assert "follow it in place, from its Step 0" in flat
        assert _instruct_calls(part) == ["--list"]
    '''
    open(p,'w',encoding='utf-8').write(s)

    p='tests/test_supervisor.py'
    s=open(p,encoding='utf-8').read()
    s=s.rstrip('\n')+'''


    # ---------------------------------------------------------------- 531 R6: an empty file is none


    def test_an_empty_file_sets_nothing_and_refuses_nothing(tmp_path, capsys) -> None:
        """531 R6: the instruct skill empties each file its preview showed as `none`, so one left by
        a run that stopped is never recorded unseen. An empty check, name or from-file sets no field
        of a new line, nor of one `--set` changes, and refuses neither."""
        root, tree = _scene(tmp_path)
        for text in ("", " \\n"):
            _words(root)
            for write in (_check, _name, _from):
                write(root, text)
            code, out = _instruct(capsys, tree)
            assert code == 0 and out["refusals"] == [], out
            row = _rows(root)[-1]
            assert (row["check"], row["name"], row["clarified_from"]) == (None, None, None), row
        _name(root, "Land 288 alone")
        _check(root, "")
        code, out = _set(capsys, tree, "S1")
        assert code == 0 and out["refusals"] == [], out
        row = _rows(root)[-1]
        assert row["name"] == "Land 288 alone" and "check" not in row and "rank" not in row, row
        _name(root, "")
        _check(root, "count them")
        assert _set(capsys, tree, "S1", "2")[0] == 0
        row = _rows(root)[-1]
        assert (row["check"], row["rank"]) == ("count them", 2) and "name" not in row, row
    '''
    open(p,'w',encoding='utf-8').write(s)
    EOF
    grep -n "^def _name" -A5 tests/test_supervisor.py
    uv run --quiet --group dev pytest -q tests/test_skills.py -k "instruct or skills_were_found or gated_skill_names" 2>&1 | tail -20
    uv run --quiet --group dev pytest -q tests/test_supervisor.py -k "empty_file_sets" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_skills.py:3203: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_skills_were_found - AssertionError: assert ...
    FAILED tests/test_skills.py::test_writing_skills_carry_exactly_one_wait_gate[sdlc-factory:instruct]
    FAILED tests/test_skills.py::test_every_wait_asks_in_a_dialog[sdlc-factory:instruct]
    FAILED tests/test_skills.py::test_every_wait_names_its_preview[sdlc-factory:instruct]
    FAILED tests/test_skills.py::test_every_gate_offers_two_to_four_answers[sdlc-factory:instruct]
    FAILED tests/test_skills.py::test_skills_read_host_specifics_from_config[sdlc-factory:instruct]
    FAILED tests/test_skills.py::test_instruct_can_run_only_config_and_instruct
    FAILED tests/test_skills.py::test_instruct_writes_nothing_before_its_wait - K...
    FAILED tests/test_skills.py::test_instruct_previews_every_part_of_the_line - ...
    FAILED tests/test_skills.py::test_instruct_asks_four_questions_and_no_other
    FAILED tests/test_skills.py::test_instruct_writes_every_file_the_command_reads
    FAILED tests/test_skills.py::test_instruct_runs_each_form_and_puts_no_words_on_a_command_line
    FAILED tests/test_skills.py::test_instruct_with_no_words_lists_and_stops - Ke...
    FAILED tests/test_skills.py::test_instruct_names_the_step_that_acts - KeyErro...
    FAILED tests/test_skills.py::test_only_the_instruct_skill_says_how_an_instruction_is_recorded
    15 failed, 1 passed, 562 deselected in 3.39s
    .                                                                        [100%]
    1 passed, 52 deselected in 0.97s

### Call 23

Command:
    mkdir -p plugins/factory/skills/instruct && cat > plugins/factory/skills/instruct/SKILL.md <<'EOF'
    ---
    name: instruct
    description: Record what the person says about the factory's queue (land 430 alone first, hold 431 until we've read 430's design) in the supervisor ledger — drafts the line's short name, its how-to-check words and the changes and seeds it names, and writes it only after one approval of the line as shown. Also renames, re-ranks or closes a line, or gives it new how-to-check words, each behind its own question; with no words, lists the open lines and writes nothing. Not for words about one running change (the session building it takes those as a direction), not for filing a seed (/sdlc:idea, /sdlc:bug), and never for holding, starting or stopping a run.
    argument-hint: "[what you want of the queue, --rank S<n> <n|none>, --close S<n>, or nothing to list the open lines]"
    allowed-tools:
      - Read
      - Write
      - AskUserQuestion
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct *)'
    disable-model-invocation: true
    ---

    # Factory instruct — what the person wants of the queue, as they approved it

    An instruction is about the queue rather than one running change: *land 430 alone first*, *refactor
    the deploy handling*. It is a line of the supervisor ledger, in the git common dir, where it
    outlives any session. The supervisor picks what comes next by it, and `/sdlc:status` and the board
    show it under *Your instructions*. A ranked line (1 at the top) is a focus item; one with no rank
    is a standing instruction, applied as written.

    The person's words are only part of a line. Its short name stands for them wherever room is short,
    and its how-to-check words decide later whether it is met, so the person approves those too. This
    file is the one place that says how a line is recorded: a supervisor told an instruction in plain
    words follows it from Step 0, in its own session, and asks the same question.

    **The script does every write to the ledger.** Never edit it, and never put the person's words, a
    name or how-to-check words on a command line: they go in files the script reads.

    ## Step 0 — See the open lines (mechanical, no confirmation needed)

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
    ```

    `config` gives no key this skill reads; it is run so a broken `.sdlc/factory.toml` is said first.
    `instruct --list` gives the open lines, ranked first: each one's `id`, `name`, `words`, `rank`,
    `names`, `check` and `clarified_from`, and any `problems` reading the ledger, which are said as
    printed.

    **With no words**, show the open lines, ranked first, each with its id, rank, name, words and
    how-to-check words, and stop there: no question, and nothing written. With none open, say so. A
    `stale` line names a change that was dropped: name the command that closes it,
    `/sdlc-factory:instruct --close S<n>`.

    ## Step 1 — Draft the line, or the change to one

    Decide what the words ask for, in this order:

    - `--rank S<n> <n|none>` re-ranks that line, and `--close S<n>` ends it.
    - Words that name an open line and ask to rename it, re-rank it, check it another way or end it are
      a change to that line. An id that is on no open line is said, and the skill stops.
    - Anything else is a new line. When it could be either, ask which.

    Take several instructions one at a time, each through its own question.

    **For a new line**, draft:

    - **Its name**: one line saying what it is for (*Land 430 alone*).
    - **Its how-to-check words**: what shows whether it is met, from what the repo already has (a
      command, a file, a count `status` gives), or none when nothing does. Nothing runs them now.
    - **Its rank**, only when the person gave one: never propose one unasked. When another open line
      holds that rank, say which. No other line is moved.
    - **What it names**: the change numbers and seed ids in their words, or none.

    **A clarified text.** A later session reads the line with none of this one's context. When the
    person's words lean on what it can't see (*that one*, *as I said above*), draft a text beside them
    that stands alone, for them to choose or not. Otherwise their words are recorded as given.

    **For a change to a line**, only its rank, its how-to-check words and its name can change, and the
    last two can be replaced but not removed. For anything else, offer to close the line and record a
    new one, each behind its own question.

    ## An effect that belongs to another step

    The ledger records and reminds. The ledger line alone stops nothing, so when an instruction's
    effect belongs to one of these, name the step, and have it recorded first:

    - **A run that must wait** is a hold, `hold`: `/sdlc-factory:build <NNN>`, whose question offers it.
    - **Words for a change being built** are a direction, `tell`, given in the session building it.
    - **A seed that waits on another** is an `After:` line in the register, which `/sdlc:idea` or
      `/sdlc:bug` writes.

    This skill runs none of them. In a session running the build skill, that skill records the hold or
    the direction by its own rules (its `hold.md` and `words.md`), and then this one asks its question.
    In any other session, name the step and stop, until the person says it is done or asks for the line
    alone. When no step carries the effect (*hold 431 until we've read 430's design*), record the line
    as it is.

    ## Step 2 — WAIT for explicit approval

    Show the line exactly as it will be recorded, one line of the ledger to a question. A new line:

    ```
    name: Land 430 alone
    words: land 430 alone first
    rank: 1
    names: 430
    check: `sdlc.py status` lists no other change landing with 430
    clarified from: none
    ```

    A part with nothing in it is shown as `none`. A change is shown as the line's id and name, then each
    changed part as `<old> → <new>`; a close, as the line stands. Ask literally the one that fits:

    - a new line, in the person's words:
      > `Record this instruction as shown? (yes / edit it / no)`
    - a new line with a clarified text drafted beside them:
      > `Record this instruction, clarified or in your own words? (yes, clarified / yes, my own words / edit it / no)`
    - a change to a line:
      > `Change <S<n>> as shown? (yes / edit it / no)`
    - the end of a line, which you may propose but only the person decides:
      > `Close <S<n>> as shown? (yes / no)`

    Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    an option in that order, labelled as written, `header` the skill's name, and the line exactly as it
    will be recorded (for a change, each changed part; for a close, the line as it stands) as the
    `preview` of each yes option. For a clarified text each yes previews its own line: `yes, clarified`
    has the clarified text as `words` and the person's own after `clarified from`, and `yes, my own
    words` has theirs as `words`. A preview past 40 lines keeps its approving part and ends "… <k> more
    lines in <path>", or "… <k> more lines, shown above" when no file holds them yet. Only a chosen
    `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or refused is a
    no. If the tool is unavailable or refused, ask the same text, answers in parentheses, right after
    what the preview holds, and stop.

    `edit it` changes any part and asks again, as does a correction typed in Other. A bare yes typed to
    the clarified question doesn't say which text: ask.

    **Write nothing until the person says yes.** A yes is for the line shown, and no other.

    ## Step 3 — Write the files, run the command, and report

    The files go in the main checkout: in a session in a change's worktree, that is the folder
    `.claude/worktrees/` sits in. The script reads whatever they hold, so one left by a run that stopped
    would be recorded unseen. `Read` a file that is already there before you `Write` over it.

    **For a new line**, `Write` all four:

    - `.sdlc/reports/instruction.md`: the words as approved, the person's own or the clarified text.
    - `.sdlc/reports/instruction-check.md`: the how-to-check words.
    - `.sdlc/reports/instruction-name.md`: the name.
    - `.sdlc/reports/instruction-from.md`: the person's own words, only for `yes, clarified`.

    Leave empty each file whose part the preview showed as `none`. Then run one of these, leaving out
    `--rank` or `--names` when the line has none; the second only for `yes, clarified`:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --rank <n> --names <ids>
    ```

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --clarified --rank <n> --names <ids>
    ```

    **For a change**, `Write` the check and name files, the changed one as approved and the unchanged one
    empty (both, for a new rank alone), then run this, leaving out `--rank` when the rank stays; `none`
    unranks the line:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n>
    ```

    **For a close**, there is no file to write:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --close <S<n>>
    ```

    Say back exactly what the script reports: a new line's `id`, which it gives only now, with its
    `name`, `words`, `rank`, `names`, `check` and `clarified_from`; or what it set or closed. A refusal
    is reported as printed, nothing is written to the ledger, and nothing is retried.

    ## Out of scope

    - Holding, starting, stopping or directing a run: the ledger never acts, and nor does this.
    - Proposing a rank unasked, or closing a line the person didn't say is done.
    - Filing, editing or ranking a seed: `/sdlc:idea` and `/sdlc:bug`.
    EOF
    python3 - <<'EOF'
    def sub(p,a,b):
        s=open(p,encoding='utf-8').read(); assert s.count(a)==1,(p,a,s.count(a)); open(p,'w',encoding='utf-8').write(s.replace(a,b))
    sub('scripts/retro.py','    "sdlc-factory:eval": "outside",\n','    "sdlc-factory:eval": "outside",\n    "sdlc-factory:instruct": "outside",\n')
    sub('docs/FEATURES.md','''- **`/sdlc-factory:land`**: lands a batch''','''- **`/sdlc-factory:instruct`**: records what the person says about the factory's queue as one line of the supervisor ledger, or renames, re-ranks, re-checks or closes a line, each behind a question that shows the line as it will be recorded; with no words, lists the open lines. Specified: `plugins/factory/skills/instruct/SKILL.md`. Depends on: `instruct`, `factory`.
    - **`/sdlc-factory:land`**: lands a batch''')
    sub('docs/PROCESS.md','''  fbuild --> wfbuild["WAIT: /sdlc-factory:build"]
    ''','''  fbuild --> wfbuild["WAIT: /sdlc-factory:build"]
      instruct["/sdlc-factory:instruct, at any time<br/>calls: config, instruct<br/>writes: a line of the supervisor ledger"] --> winstruct["WAIT: /sdlc-factory:instruct"]
      winstruct -.->|what the supervisor picks next| fbuild
    ''')
    EOF
    uv run --quiet --group dev pytest -q tests/test_skills.py tests/test_feature_map.py tests/test_surface.py -n 4 2>&1 | tail -20
Exit: 0
Output:
            it reads; build's *Words about the queue* has the skill read whole and followed in place."""
            form = re.compile(r"instruct --(?!list\b)[a-z]+")
            for name, skill in BY_ID.items():
                if name == INSTRUCT:
                    continue
                text = _skill_text(skill)
    >           assert set(_instruct_calls(text)) <= {"--list"}, name
    E           AssertionError: sdlc-factory:build
    E           assert {'--clarified...> --rank <n>'} <= {'--list'}
    E
    E             Extra items in the left set:
    E             '--close <S<n>>'
    E             '--rank <n> --names <ids>'
    E             '--set <S<n>> --rank <n>'
    E             '--clarified --rank <n> --names <ids>'

    tests/test_skills.py:3203: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_only_the_instruct_skill_says_how_an_instruction_is_recorded
    1 failed, 640 passed in 9.01s

### Call 24

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/build/words.md'
    s=open(p,encoding='utf-8').read()
    i=s.index('## Words about the queue\n')
    s=s[:i]+'''## Words about the queue

    When the person tells you something about the queue rather than one running change (*hold 431
    until we've read 430's design*, *land 430 alone first*, *refactor the deploy handling*), it is an
    instruction: a line of the supervisor ledger, in the git common dir, where it outlives this
    session's context. So is a word on a line already there: its rank, its name, how to check it, or
    that it is done.

    The instruct skill holds the rules for recording one, and nothing here repeats them. `Read`
    `${CLAUDE_PLUGIN_ROOT}/skills/instruct/SKILL.md` whole and follow it in place, from its Step 0,
    its question included: never send the person off to type the command, and never record a line, or
    a change to one, that they haven't seen as it will be recorded and said yes to. Where it has a hold
    or a direction recorded first, record it here, by this skill's own rules: `hold.md`, or *Words for a
    running change*, above.

    Read the open lines, ranked first, with:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
    ```

    A `stale` line, written before ranks, names a `lands:` change that was dropped: ask the person
    whether to close it, as that skill asks.
    '''
    open(p,'w',encoding='utf-8').write(s)
    EOF
    uv run --quiet --group dev pytest -q tests/test_skills.py tests/test_factory_docs.py -n 4 2>&1 | tail -8
    python3 - <<'EOF'
    def sub(p,a,b):
        s=open(p,encoding='utf-8').read(); assert s.count(a)==1,(p,a,s.count(a)); open(p,'w',encoding='utf-8').write(s.replace(a,b))
    p='tests/test_board.py'
    sub(p,'"""494: the person\'s open instructions are a panel of their own, headed as the focus, each\n    line one','"""494, 531 R12: the person\'s open instructions are a panel of their own, headed by the name\n    `status` gives them, each line one')
    sub(p,'startswith("Focus priorities · 2")','startswith("Your instructions · 2")')
    sub(p,"""autopilot band, then the person's instructions as the
        focus, then the Machine strip, then the board, each in the page's own markup; the focus panel
        coloured""","""autopilot band, then the person's instructions,
        named as `status` names them (531 R12), then the Machine strip, then the board, each in the
        page's own markup; the instructions' panel coloured""")
    sub(p,"""    assert 'id="instructions" class="focus-panel"' in body
    ""","""    [region] = re.findall(r'<div id="instructions"[^>]*>', body)
        assert 'class="focus-panel"' in region
        assert 'aria-label="Your instructions"' in region, region
    """)
    EOF
    sed -n 6257,6266p tests/test_board.py
    uv run --quiet --group dev pytest -q tests/test_board.py -k "focus_panel or bands_keep" 2>&1 | tail -12
Exit: 0
Output:
    def test_the_focus_panel_shows_a_row_a_line() -> None:
        """494, 531 R12: the person's open instructions are a panel of their own, headed by the name
        `status` gives them, each line one `details` row: its summary the id, the rank when ranked and the name, or the words
        with none; its body the words, what it names and the how-to-check words, each only when it
        has them. None, no panel."""
        lines = [
            {"id": "S1", "rank": 1, "name": "Build the newer milestones", "words": "Okay, as a "
             "standing instruction\nstart the newer milestone goals.", "names": ["008"],
            body = page[page.index("<body>") : page.index("<script>")]
            [region] = re.findall(r'<div id="instructions"[^>]*>', body)
            assert 'class="focus-panel"' in region
    >       assert 'aria-label="Your instructions"' in region, region
    E       AssertionError: <div id="instructions" class="focus-panel" role="region" aria-label="Focus priorities" hidden>
    E       assert 'aria-label="Your instructions"' in '<div id="instructions" class="focus-panel" role="region" aria-label="Focus priorities" hidden>'

    tests/test_board.py:6295: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_focus_panel_shows_a_row_a_line - Asserti...
    FAILED tests/test_board.py::test_the_bands_keep_their_place - AssertionError:...
    2 failed, 713 deselected in 0.87s

### Call 25

Command:
    python3 - <<'EOF'
    def sub(p,a,b):
        s=open(p,encoding='utf-8').read(); assert s.count(a)==1,(p,a,s.count(a)); open(p,'w',encoding='utf-8').write(s.replace(a,b))
    sub('tests/test_board.py','''headed by the name
        `status` gives them, each line one `details` row: its summary the id, the rank when ranked and the name, or the words
        with none; its body the words, what it names and the how-to-check words, each only when it
        has them. None, no panel."""''','''headed by the name
        `status` gives them, each line one `details` row: its summary the id, the rank when ranked and
        the name, or the words with none; its body the words, what it names and the how-to-check
        words, each only when it has them. None, no panel."""''')
    b='scripts/board.html'
    sub(b,'aria-label="Focus priorities"','aria-label="Your instructions"')
    sub(b,'`Focus priorities · ${lines.length}`','`Your instructions · ${lines.length}`')
    EOF
    sed -n 160,166p scripts/board.html; sed -n 1547,1554p scripts/board.html
    cat > .sdlc/work/531-instruct-skill/checks.md <<'EOF'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs name the skill and the panel

    R14: these are words in docs, a prompt and a page, which only an edit taking them back could undo.
    Each file is read with its lines joined, so a rewrap can't fail it.

    ```sh
    joined() { tr -s '[:space:]' ' ' < "$1"; }
    reference=docs/REFERENCE.md
    readme=plugins/factory/README.md
    orienting=plugins/factory/prompts/orienting.md
    joined AGENTS.md | grep -qE "and the factory's (\`[a-z]+\`,? (and )?)*\`instruct\`" || exit 1
    joined "$readme" | grep -qF '/sdlc-factory:instruct' || exit 1
    joined "$reference" | grep -qF '/sdlc-factory:instruct' || exit 1
    part=$(joined "$orienting" | sed 's/.*### How to check //; s/ ### .*//')
    printf '%s' "$part" | grep -qF '/sdlc-factory:instruct' || exit 1
    if printf '%s' "$part" | grep -qF 'Words about the queue'; then exit 1; fi
    for file in AGENTS.md "$readme" "$reference" "$orienting" scripts/board.html; do
      if joined "$file" | grep -qF 'Focus priorities'; then exit 1; fi
    done
    ```
    EOF
    cat > /tmp/c531.py <<'EOF'
    import re,subprocess,sys
    t=open('.sdlc/work/531-instruct-skill/checks.md').read()
    b=re.search(r"```sh\n(.*?)```",t,re.S)[1]
    r=subprocess.run(['sh','-xc',b],capture_output=True,text=True); print(r.returncode, r.stderr[-300:])
    EOF
    python3 /tmp/c531.py
Exit: 0
Output:
    .autopilot-band a { color: var(--accent); }
    /* The person's instructions about the queue (434), a panel of their own above the Machine strip,
       headed as the focus (494): a row a line, its name on one line, the rest when it is opened. */
    .focus-panel {
      display: flex; flex-direction: column; gap: 2px; padding: 8px 16px; font-size: 13px;

    // The person's open instructions about the queue (434 R9), from `st.instructions` alone, a panel
    // of their own headed as the focus (494), in the order the ledger's reading gives, ranked first
    // (485 R11): each line one `details` row, its summary the id, its rank when ranked and its name,
    // or its words with none; opened, the person's words with their line breaks, and only the parts
    // it has: what it names, an old line's condition and pointers, its how-to-check words. Every node
    // by h().
    function instructionsBand(lines) {
    1 + reference=docs/REFERENCE.md
    + readme=plugins/factory/README.md
    + orienting=plugins/factory/prompts/orienting.md
    + joined AGENTS.md
    + tr -s '[:space:]' ' '
    + grep -qE 'and the factory'\''s (`[a-z]+`,? (and )?)*`instruct`'
    + exit 1

### Call 26

Command:
    python3 - <<'EOF'
    def sub(p,a,b):
        s=open(p,encoding='utf-8').read(); assert s.count(a)==1,(p,a,s.count(a)); open(p,'w',encoding='utf-8').write(s.replace(a,b))
    b='scripts/board.html'
    sub(b,'''   headed as the focus (494): a row a line, its name on one line, the rest when it is opened. */''','''   headed as `status` names them (531): a row a line, its name on one line, the rest when opened. */''')
    sub(b,'''// of their own headed as the focus (494), in the order the ledger's reading gives, ranked first
    // (485 R11):''','''// of their own (494) headed as `status` names them (531), in the order the ledger's reading gives,
    // ranked first (485 R11):''')
    sub('AGENTS.md','`build`, `eval`, `review`, `land` and `decide`) have','`build`, `eval`, `review`, `land`, `decide` and `instruct`) have')
    f='plugins/factory/scripts/factory.py'
    sub(f,'''# Where the build skill puts the person's words for `instruct`, with `Write`, in the main
    # checkout:''','''# Where the instruct skill puts the person's words for `instruct`, with `Write`, in the main
    # checkout, once they said yes to the line as shown (531):''')
    sub(f,'# And the how-to-check words the supervisor drafted and showed the person, beside it (485 R4).','# And the how-to-check words that skill drafted and the person approved, beside it (485 R4).')
    sub(f,'# And the short name the supervisor drafted and showed the person, one line, beside them (494).','# And the short name it drafted and the person approved, one line, beside them (494).')
    o='plugins/factory/prompts/orienting.md'
    sub(o,'''How an instruction's words, how-to-check words and short name are drafted, shown and recorded is
    the build skill's *Words about the queue* (`skills/build/words.md`). At each update''','''How an instruction's words, how-to-check words and short name are drafted, shown, approved and
    recorded is the instruct skill's (`/sdlc-factory:instruct`, `skills/instruct/SKILL.md`), which the
    supervisor follows in place when the person gives one in plain words. At each update''')
    r='docs/REFERENCE.md'
    sub(r,'''never in a tree. The supervisor writes the words, of any length,
      to `.sdlc/reports/instruction.md` in the main checkout, and any how-to-check words to
      `.sdlc/reports/instruction-check.md` beside it, and any short name to
      `.sdlc/reports/instruction-name.md`, and `factory.py instruct [--rank <n>] [--names <ids>]`
      appends''','''never in a tree. `/sdlc-factory:instruct <words>` records one, behind one question whose preview is
      the line as it will be recorded; a supervisor told one in plain words follows the same skill in
      its own session. After the yes, the skill writes the words, of any length,
      to `.sdlc/reports/instruction.md` in the main checkout, any how-to-check words to
      `.sdlc/reports/instruction-check.md` beside it, and any short name to
      `.sdlc/reports/instruction-name.md`, a file whose part is none left empty, and
      `factory.py instruct [--rank <n>] [--names <ids>]` appends''')
    sub(r,'''  winning per field. `instruct
      --close S<n>` appends''','''  winning per field. `instruct --close S<n>` appends''')
    sub(r,'''the board in a *Focus
      priorities* panel above''','''the board in a panel
      of the same name above''')
    m='plugins/factory/README.md'
    sub(m,'''common dir, beside the train's state, so it never rides a change's branch and outlives the session's
    context. The supervisor writes your words, free form and of any length, to
    `.sdlc/reports/instruction.md` in the main checkout, and the how-to-check words it drafted from what
    the repo has and showed you to `.sdlc/reports/instruction-check.md`, and the short name it drafted
    and showed you (*Build the newer milestones*) to `.sdlc/reports/instruction-name.md`; then
    `factory.py instruct''','''common dir, beside the train's state, so it never rides a change's branch and outlives the session's
    context. `/sdlc-factory:instruct <words>` records one. It drafts a short name (*Build the newer
    milestones*), how-to-check words from what the repo has, the rank if you gave one, and the changes
    and seeds your words name, then asks one question that shows the line as it will be recorded:
    nothing is written before your yes, and `edit it` changes any part. The same skill renames, re-ranks
    (`--rank S<n> <n|none>`) or closes (`--close S<n>`) a line, or gives it new how-to-check words, each
    behind its own question; with no words it lists the open lines and writes nothing. You can also just
    tell the supervisor in plain words: it follows the same rules, and asks the same question, in its
    own session. An instruction that needs a hold or a direction has that recorded first, by its own
    step.

    On your yes the skill writes your words, free form and of any length, to
    `.sdlc/reports/instruction.md` in the main checkout, the how-to-check words to
    `.sdlc/reports/instruction-check.md` and the name to `.sdlc/reports/instruction-name.md`, each left
    empty when the line has none; then `factory.py instruct''')
    sub(m,'''your words need clarifying, the supervisor shows a clarified text, your words and the how-to-check
    words in one dialog, and on your yes writes your own words to `.sdlc/reports/instruction-from.md`
    too and runs `instruct --clarified`:''','''your words need clarifying, the question offers a clarified text beside your own words, and when
    you choose it your own words go to `.sdlc/reports/instruction-from.md` too, by
    `instruct --clarified`:''')
    sub(m,'the board in a *Focus priorities* panel of its own\nabove','the board in a panel of the same name\nabove')
    sub(m,'''- **`/sdlc-factory:land [NNN…]`**, from the main checkout, never''','''- **`/sdlc-factory:instruct [words]`**: records what you want of the queue (*land 430 alone first*)
      as one line the supervisor picks by, behind one question that shows it as it will be recorded;
      renames, re-ranks or closes one the same way; with no words, lists the open lines (*Your
      instructions about the queue*, below).
    - **`/sdlc-factory:land [NNN…]`**, from the main checkout, never''')
    d='docs/FEATURES.md'
    s=open(d,encoding='utf-8').read()
    import re
    line=[l for l in s.splitlines() if l.startswith('- **`instruct`**')][0]; print(line[-420:])
    EOF
    python3 /tmp/c531.py; awk 'length($0)>100' AGENTS.md | head -3; grep -n "\`decide\` and \`instruct\`" AGENTS.md | awk '{print length($0)}'; git diff docs/REFERENCE.md plugins/factory/README.md | head -120
Exit: 0
Output:
     how-to-check words, stored as given and never run by the script, its name, and the change numbers
     and seed ids it names, if any. A line with no name shows its words where the name would go. When
    -your words need clarifying, the supervisor shows a clarified text, your words and the how-to-check
    -words in one dialog, and on your yes writes your own words to `.sdlc/reports/instruction-from.md`
    -too and runs `instruct --clarified`: the line's `words` is the approved text and its
    +your words need clarifying, the question offers a clarified text beside your own words, and when
    +you choose it your own words go to `.sdlc/reports/instruction-from.md` too, by
    +`instruct --clarified`: the line's `words` is the approved text and its
     `clarified_from` your words, which `/sdlc:status` prints under it as `clarified from:`. A from-file
     that is missing, empty or the same words with `--clarified`, or holding words without it, is
     refused. A ranked
    @@ -952,7 +965,7 @@ row, the latest winning, nothing earlier rewritten. `instruct --close S<n>` ends
     so, and a line written before ranks whose `until` is `lands:<NNN>` still reads closed once that
     change's `Close` commit is on the base branch: read, never written, so the file only grows.
     `instruct --list` prints the open lines, ranked first, writing nothing. `/sdlc:status` shows them
    -under *Your instructions*, each led by its name, the board in a *Focus priorities* panel of its own
    +under *Your instructions*, each led by its name, the board in a panel of the same name
     above the Machine strip, a row a line that opens to the rest, `start` the lines naming its change or
     seed, and `land --close`'s `released` the lines naming each change it releases. The ledger records
     and reminds, and never acts: a line that should stop a run does it through `hold` or `depends_on:`.

### Call 27

Command:
    python3 - <<'EOF'
    import textwrap
    def sub(p,a,b):
        s=open(p,encoding='utf-8').read(); assert s.count(a)==1,(p,a,s.count(a)); open(p,'w',encoding='utf-8').write(s.replace(a,b))
    def rewrap(p,start,end,ind):
        s=open(p,encoding='utf-8').read(); i=s.index(start); i=s.rindex('\n',0,i)+1; j=s.index(end,i); j=s.index('\n',j)
        t=' '.join(s[i:j].split())
        w=textwrap.fill(t,100,initial_indent=ind,subsequent_indent=ind,break_long_words=False,break_on_hyphens=False)
        open(p,'w',encoding='utf-8').write(s[:i]+w+s[j:])
    r='docs/REFERENCE.md'
    rewrap(r,'state and the records ledger, never in a tree. `/sdlc-f','and `clarified_from` null. With',"  ")
    rewrap(r,'winning per field. `instruct --close','is `stale`. The ledger records and never',"  ")
    m='plugins/factory/README.md'
    rewrap(m,'On your yes the skill writes your words','refused. A ranked',"")
    rewrap(m,'under *Your instructions*, each led by its name, the board in','released` the lines naming each change it releases. The ledger records',"")
    sub('docs/FEATURES.md','(*land 430 alone first*, *refactor the deploy handling*), kept by `factory.py instruct` in the','(*land 430 alone first*, *refactor the deploy handling*), recorded through `/sdlc-factory:instruct` and kept by `factory.py instruct` in the')
    EOF
    git diff docs/REFERENCE.md plugins/factory/README.md | grep "^+" ; python3 /tmp/c531.py | head -1
    git grep -n -i "the supervisor drafted\|showed the person\|supervisor writes the words\|Focus priorit" -- docs plugins scripts AGENTS.md README.md skills guide defaults
    git grep -n "writing skills\|Skills that write\|six factory\|\`decide\` and \`autopilot\`" -- '*.md' ':!.sdlc/work' ':!CHANGELOG.md' | cut -c1-180
Exit: 0
Output:
    +`.sdlc/reports/instruction.md` in the main checkout, the how-to-check words to
    +`.sdlc/reports/instruction-check.md` and the name to `.sdlc/reports/instruction-name.md`, each left
    +empty when the line has none; then `factory.py instruct [--rank <n>] [--names <ids>]` appends a line
    +`S<n>`: your words, its rank, its how-to-check words, stored as given and never run by the script,
    +its name, and the change numbers and seed ids it names, if any. A line with no name shows its words
    +where the name would go. When your words need clarifying, the question offers a clarified text
    +beside your own words, and when you choose it your own words go to
    +`.sdlc/reports/instruction-from.md` too, by `instruct --clarified`: the line's `words` is the
    +approved text and its `clarified_from` your words, which `/sdlc:status` prints under it as
    +`clarified from:`. A from-file that is missing, empty or the same words with `--clarified`, or
    +holding words without it, is refused. A ranked
    +under *Your instructions*, each led by its name, the board in a panel of the same name above the
    +Machine strip, a row a line that opens to the rest, `start` the lines naming its change or seed, and
    +`land --close`'s `released` the lines naming each change it releases. The ledger records
    0 "$orienting"' scripts/board.html
    plugins/factory/scripts/factory.py:7379:    a text the supervisor drafted and the person approved as shown, and their own words, from
    skills/status/SKILL.md:187:**FOCUS PRIORITIES**
    skills/status/SKILL.md:208:1. **FOCUS PRIORITIES**: the lines under `■ Your instructions` that carry a rank (`#1`), in rank
    skills/status/factory.md:23:Each line under FOCUS PRIORITIES also says how far along it is: a count where its parts can be
    AGENTS.md:446:  `allowed-tools` are set. Skills that write (`intent`, `spec`, `ship`, `close`, `drop`, `update`,

### Call 28

Command:
    uv run --quiet --group dev pytest -q -n 4 tests/test_skills.py tests/test_feature_map.py tests/test_surface.py tests/test_supervisor.py tests/test_board.py -k "instruct or skills_were_found or names_its_preview or budgets or empty_file or focus_panel or bands_keep or every_stage_skill or where_it_runs" 2>&1 | grep -E "^(FAILED|E  +(Assertion|assert)|[0-9]+ )" | cut -c1-230
Exit: 0
Output:
    E       assert 'aria-label="Your instructions"' in '<div id="instructions" class="focus-panel" role="region" aria-label="Focus priorities" hidden>'
    E       AssertionError: Focus priorities · 2S1 #1 Build the newer milestonesOkay, as a standing instruction
    E       assert False
    FAILED tests/test_skills.py::test_every_wait_names_its_preview[sdlc-factory:instruct]
    FAILED tests/test_skills.py::test_instruct_previews_every_part_of_the_line - ...
    FAILED tests/test_skills.py::test_instruct_can_run_only_config_and_instruct
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    FAILED tests/test_skills.py::test_instruct_runs_each_form_and_puts_no_words_on_a_command_line
    FAILED tests/test_skills.py::test_instruct_asks_four_questions_and_no_other
    FAILED tests/test_skills.py::test_instruct_writes_nothing_before_its_wait - A...
    FAILED tests/test_skills.py::test_instruct_with_no_words_lists_and_stops - as...
    FAILED tests/test_skills.py::test_only_the_instruct_skill_says_how_an_instruction_is_recorded
    FAILED tests/test_surface.py::test_every_skill_says_where_it_runs - Assertion...
    FAILED tests/test_feature_map.py::test_the_process_map_holds_every_stage_skill_and_wait
    FAILED tests/test_skills.py::test_instruct_writes_every_file_the_command_reads
    FAILED tests/test_skills.py::test_instruct_names_the_step_that_acts - assert ...
    FAILED tests/test_supervisor.py::test_an_empty_file_sets_nothing_and_refuses_nothing
    FAILED tests/test_board.py::test_the_bands_keep_their_place - AssertionError:...
    FAILED tests/test_board.py::test_the_focus_panel_shows_a_row_a_line - Asserti...
    16 failed, 63 passed in 3.49s

### Call 29

Command:
    uv run --quiet --group dev pytest -q -n 4 tests/test_supervisor.py 2>&1 | grep -E "^(FAILED|[0-9]+ )" | cut -c1-200
Exit: 0
Output:
    FAILED tests/test_supervisor.py::test_instruct_keeps_the_name_as_given - Asse...
    FAILED tests/test_supervisor.py::test_an_empty_file_sets_nothing_and_refuses_nothing
    2 failed, 51 passed in 4.15s

### Call 30

Command:
    git diff plugins/factory/scripts/factory.py plugins/factory/skills/build scripts docs/PROCESS.md AGENTS.md plugins/factory/prompts; git diff --stat; git status --short; sed -n 60,140p plugins/factory/skills/instruct/SKILL.md; ls <path-to-clone>/.sdlc/terms.local 2>/dev/null
Exit: 1
Output:
    words` has theirs as `words`. A preview past 40 lines keeps its approving part and ends "… <k> more
    lines in <path>", or "… <k> more lines, shown above" when no file holds them yet. Only a chosen
    `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or refused is a
    no. If the tool is unavailable or refused, ask the same text, answers in parentheses, right after
    what the preview holds, and stop.

    `edit it` changes any part and asks again, as does a correction typed in Other. A bare yes typed to
    the clarified question doesn't say which text: ask.

    **Write nothing until the person says yes.** A yes is for the line shown, and no other.

    ## Step 3 — Write the files, run the command, and report

    The files go in the main checkout: in a session in a change's worktree, that is the folder
    `.claude/worktrees/` sits in. The script reads whatever they hold, so one left by a run that stopped
    would be recorded unseen. `Read` a file that is already there before you `Write` over it.

    **For a new line**, `Write` all four:

    - `.sdlc/reports/instruction.md`: the words as approved, the person's own or the clarified text.

### Call 31

Command:
    grep -n "validate" check.sh; echo "SDLC_CPUS=$SDLC_CPUS"; git grep -n -i -E "(five|six|seven|twenty|[0-9]+) (factory |writing |of the factory's )?skills" -- docs README.md plugins AGENTS.md guide | head; git grep -n "words\.md" -- plugins docs AGENTS.md | cut -c1-160; git diff | grep "^+" | grep -n -i "527\|530" 
Exit: 0
Output:
    12:# reuses the round's gate on the tree it passed. The lint, the format check and the validates
    51:# The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    53:claude plugin validate --strict .
    54:claude plugin validate --strict plugins/factory
    SDLC_CPUS=1
    plugins/factory/skills/build/SKILL.md:96:ledger (*Words about the queue*, in `words.md`) with `instruct --list`, and act on what they say:
    plugins/factory/skills/build/SKILL.md:102:done),** read `words.md`: it says how each is recorded.
    plugins/factory/skills/build/SKILL.md:499:   `words.md` says how it is recorded. A finding still open at `stage: test` is offered by
    plugins/factory/skills/build/answers.md:11:the builder can't see (as *A clarified text* in `words.md` says), offer

### Call 32

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_supervisor.py tests/test_status.py tests/test_board.py tests/test_feature_map.py tests/test_surface.py tests/test_factory_docs.py
Exit: 0
Output:
    ........................................................................ [ 14%]
    ........................................................................ [ 19%]
    ........................................................................ [ 24%]
    ........................................................................ [ 29%]
    ........................................................................ [ 34%]
    ........................................................................ [ 39%]
    ........................................................................ [ 44%]
    ........................................................................ [ 49%]
    .....................sss.........ss.................................ss.. [ 53%]
    .s.sssssssss..s.........................s............................... [ 58%]
    ...........s...s.s.....sss..s.......sssssssss..s..ss.........ss.....s... [ 63%]
    ......ss..............ss......sssssssss..s................sssss.ss..s... [ 68%]
    ...sss..s.....sss..s....sss..s...sss..s..sss..s..ss..s..s............... [ 73%]
    ........................................................................ [ 78%]
    ........................................................................ [ 83%]
    ........................................................................ [ 88%]
    ........................................................................ [ 93%]
    ........................................................................ [ 98%]
    ............................                                             [100%]
    1381 passed, 87 skipped in 148.70s (0:02:28)

### Call 33

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_focus_panel_shows_a_row_a_line tests/test_board.py::test_the_bands_keep_their_place
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.44s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_nothing_local.py tests/test_modules.py tests/test_evals.py tests/test_defaults.py tests/test_output_checks.py
Exit: 0
Output:
    ........................................................................ [ 17%]
    ........................................................................ [ 34%]
    ........................................................................ [ 51%]
    ........................................................................ [ 69%]
    ........................................................................ [ 86%]
    .........................................................                [100%]
    417 passed in 34.96s

### Call 35

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (111 > 100)
        --> tests/test_board.py:6290:101
         |
    6288 |     """450 R13, 494: under the header, the autopilot band, then the person's instructions,
    6289 |     named as `status` names them (531 R12), then the Machine strip, then the board, each in the
    6290 |     page's own markup; the instructions' panel coloured apart from the strip, from the page's own variables."""
         |                                                                                                     ^^^^^^^^^^^
    6291 |     page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    6292 |     body = page[page.index("<body>") : page.index("<script>")]
         |

    Found 1 error.

### Call 36

Command:
    claude plugin validate --strict plugins/factory
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/531-instruct-skill/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 37

Command:
    uv run --quiet --script scripts/sdlc.py accept 531
Exit: 0
Output:
      "checks": [
        {
          "name": "The docs name the skill and the panel",
          "command": "joined() { tr -s '[:space:]' ' ' < \"$1\"; }\nreference=docs/REFERENCE.md\nreadme=plugins/factory/README.md\norienting=plugins/factory/prompts/orienting.md\njoined AGENTS.md | grep -qE \"and the factory's (\\`[a-z]+\\`,? (
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "dc99970b6febddc28219b13f88a2009eebf42d79",
      "problems": [],
      "warnings": []
    }

### Call 38

Command:
    ! git grep -n -i "Focus priorities" -- docs plugins scripts AGENTS.md README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 39

Command:
    git grep -n "sdlc-factory:instruct" -- AGENTS.md README.md docs plugins/factory scripts
Exit: 0
Output:
    docs/FEATURES.md:83:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*, *refactor the deploy handling*), recorded through `/sdlc-factory:instruct` and kept
    docs/FEATURES.md:116:- **`/sdlc-factory:instruct`**: records what the person says about the factory's queue as one line of the supervisor ledger, or renames, re-ranks, re-checks or closes a line, each behind a question that shows the line a
    docs/PROCESS.md:37:  instruct["/sdlc-factory:instruct, at any time<br/>calls: config, instruct<br/>writes: a line of the supervisor ledger"] --> winstruct["WAIT: /sdlc-factory:instruct"]
    docs/REFERENCE.md:2686:  state and the records ledger, never in a tree. `/sdlc-factory:instruct <words>` records one,
    plugins/factory/README.md:174:- **`/sdlc-factory:instruct [words]`**: records what you want of the queue (*land 430 alone first*)
    plugins/factory/README.md:939:context. `/sdlc-factory:instruct <words>` records one. It drafts a short name (*Build the newer
    plugins/factory/prompts/orienting.md:202:recorded is the instruct skill's (`/sdlc-factory:instruct`, `skills/instruct/SKILL.md`), which the
    scripts/retro.py:4023:    "sdlc-factory:instruct": "outside",

### Call 40

Command:
    git grep -n "and .decide.\|, .decide. and" -- AGENTS.md README.md docs plugins/factory
Exit: 0
Output:
    AGENTS.md:448:  `build`, `eval`, `review`, `land`, `decide` and `instruct`) have exactly one heading containing
    docs/REFERENCE.md:1179:deadline that no stop has recorded yet, and `decide D<n>` for each unticked blocking decision; for
    plugins/factory/scripts/parking.py:48:its `ATTEMPTS`. A landing, a patch round, a spec draft, a mend, a reask and `decided` never park.

### Call 41

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p,encoding='utf-8').read()
    a='''    page's own markup; the instructions' panel coloured apart from the strip, from the page's own variables."""'''
    assert s.count(a)==1
    s=s.replace(a,'''    page's own markup; the instructions' panel coloured apart from the strip, from the page's own
        variables."""''')
    open(p,'w',encoding='utf-8').write(s)
    EOF
    rm -f /tmp/c531.py; sed -n 6283,6300p tests/test_board.py; git status --short
Exit: 0
Output:
        assert 'aria-label="Your instructions"' in region, region
        assert re.search(r"\.focus-panel \{[^}]*background: var\(--ready-bg\)[^}]*\}", page), page
        at = [
            body.index(f'id="{name}"') for name in ("autopilot", "instructions", "gate-queue", "board")
        ]
     M AGENTS.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/words.md
     M scripts/board.html
     M scripts/retro.py
     M tests/test_board.py
     M tests/test_skills.py
     M tests/test_supervisor.py
    ?? .sdlc/work/531-instruct-skill/
    ?? plugins/factory/skills/instruct/

### Call 42

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    453 files already formatted

### Call 43

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_focus_panel_shows_a_row_a_line tests/test_board.py::test_the_bands_keep_their_place
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 3.11s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "factory_skills or prose"
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 409 deselected in 3.56s

### Call 45

Command:
    cat > .sdlc/work/531-instruct-skill/notes.md <<'EOF'
    # Notes

    - [ ] `factory.py instruct --set` can replace a line's how-to-check words or its name but never clear
      one: an empty file is skipped. The instruct skill says so and offers a close and a new line. A
      `--clear check|name` would do it, if anyone wants it.
    EOF
    git status --short .sdlc; git log --oneline -1
Exit: 0
Output:
    ?? .sdlc/work/531-instruct-skill/
    dc99970b Close 527-land-through-a-pull-request

