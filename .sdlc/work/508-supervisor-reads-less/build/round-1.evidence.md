# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f1a28b97-3a29-4a32-9b4c-26da7c510b9c
Task: build

### Call 1

Command:
    ls .sdlc/work/508-supervisor-reads-less/ && cat .sdlc/work/508-supervisor-reads-less/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    two of them are mostly text a given run never uses. Both seeds come from one session's work on
    2026-12-21.

    - **`/sdlc-factory:build` and `/sdlc-factory:land` load whole every time (2026-12-21-3).**
      `plugins/factory/skills/build/SKILL.md` is about 22.6k tokens (bytes / 4, as `retro`'s `prose`
      counts them) and `plugins/factory/skills/land/SKILL.md` about 9.7k, and each invocation puts its
      whole text into the supervisor's context. Most of build's is branches a given run never takes:
      the seed path (~2.2k), the patch round (~1.2k), holds and their release, restarts, upgrades,
      Fable, reasks and parks (~4k across Steps 0 to 3), the answers that upgrade, move, amend or
      clarify (~1k), and *Words for a running change* and *Words about the queue* (~1.8k). In land,
      *Resuming* (~0.9k) and the cases' run (~0.4k). One session that day ran six builds and two
      landings before a context summary, about 155k tokens of skill text held in context, so the
      session summarized sooner, every later turn re-read that text from cache, and each summary cost
      a full rebuild of the prefix. The plugin already supports side files a skill reads only when a
      branch applies (`skills/intent/batch.md`; `tests/test_skills.py`'s `_side_files()`;
      `prose`'s `branches`), but neither factory skill has one.
    - **`plugins/factory/prompts/orienting.md`'s order of picks is a flat list of seven (2026-12-21-2).**
      It ends at releases, ranks a finding (which stops nothing) first, never names a question the
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/508-supervisor-reads-less/intent.md; ls -R .sdlc/work/508-supervisor-reads-less/runs; git status --short; git log --oneline -3
Exit: 0
Output:
    - ~~Whether land is split too, or only build?~~ Resolved: land too, into `cases.md` and
      `resume.md` (R2).
    - ~~Whether the hook prints `orienting.md` whole or only its second part?~~ Resolved: whole, since
      a summary cuts both parts and the picks are in the first (R13).
    - ~~How a test pins the order of picks without pinning its prose?~~ Resolved: a `checks.md`
      section on the group names, the ten picks' lead words and the rules' key phrases (R11).
    - ~~What size ceiling each `SKILL.md` gets, and whether it is a test or a `retro` figure?~~
      Resolved: both, a byte ceiling test and `retro`'s new `prose.factory_skills` (R8, R10).
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/508-supervisor-reads-less/
    2e5574bd File 2026-12-21-4
    a791c7ac File 2026-12-21-3
    bf01fc93 Update 2026-12-21-2

### Call 3

Command:
    cat .sdlc/work/508-supervisor-reads-less/spec.md .sdlc/work/508-supervisor-reads-less/plan.md
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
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

### Call 4

Command:
    cat .sdlc/work/508-supervisor-reads-less/runs/spec-questions.md; wc -c plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md plugins/factory/prompts/orienting.md; ls plugins/factory/skills/build plugins/factory/skills/land; echo $SDLC_CPUS
Exit: 0
Output:
    - Four groups, focus only within groups, a high bug before the ranked instructions, grooming last
      and only proposed, and standing instructions kept: all in R11.
    - The flat list and focus winning outright: Alternatives rejected.
    - The hook prints the file and the trim: R12, R13.
    - Not a skill, a script or `AGENTS.md`: Alternatives rejected.
    - Build split, land in the same change, each pointer stating its condition plainly: R1 to R3.
    - The seed path read often: `seed.md` is a file of its own.
    - One change, not two: Alternatives rejected.
    - The only disagreement between the notes and the intent is land's size, item 2 above.
    - The notes name no image or file outside the repo that I couldn't read.
       90474 plugins/factory/skills/build/SKILL.md
       38696 plugins/factory/skills/land/SKILL.md
       12925 plugins/factory/prompts/orienting.md
      142095 total
    plugins/factory/skills/build:
    SKILL.md

    plugins/factory/skills/land:
    SKILL.md
    1

### Call 5

Command:
    grep -rn "skills/build\|skills/land\|\"build\" / \"SKILL\|'build' / 'SKILL\|orienting" tests/*.py | grep -v "^tests/test_nothing" | head -80
Exit: 0
Output:
    tests/test_evals.py:213:    assert sdlc.cases_scope(["plugins/factory/skills/build/SKILL.md"], tags) == []
    tests/test_factory_decisions.py:2672:        "skills/build/SKILL.md": ["` @ <version>`"],
    tests/test_factory_seed.py:1389:SKILL = ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md"
    tests/test_archive.py:652:        (["plugins/factory/skills/build/SKILL.md"], {"skills": ["sdlc-factory:build"]}),
    tests/test_factory_docs.py:312:    assert "`docs`, which joins on its own" in _read("plugins/factory/skills/build/SKILL.md")
    tests/test_factory_docs.py:355:    skill = (ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md").read_text(
    tests/test_factory_docs.py:390:BUILD_SKILL = FACTORY / "skills" / "build" / "SKILL.md"
    tests/test_factory_loop.py:639:    skill = (ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md").read_text("utf-8")
    tests/test_factory_loop.py:2056:    build = (plugin / "skills" / "build" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_holding.py:1031:    skill = (root / "skills" / "build" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_holding.py:1314:    skill = _flat("plugins/factory/skills/build/SKILL.md")
    tests/test_holding.py:1324:    skill = (PLUGIN / "plugins/factory/skills/land/SKILL.md").read_text(encoding="utf-8")
    tests/test_holding.py:1508:    skill = _flat("plugins/factory/skills/build/SKILL.md")
    tests/test_supervisor.py:623:    """485 R12: outside an agent's session `instruct --hook` prints the path of `orienting.md` in
    tests/test_supervisor.py:628:    prompt = (factory.PROMPTS_DIR / "orienting.md").as_posix()
    tests/test_prompts.py:703:    assert "orienting" in factory.SESSION_PROMPTS
    tests/test_skills.py:1487:    to `prompts/orienting.md` and the open instructions; no hook before a shell call, no other
    tests/test_skills.py:2153:        "build": FACTORY / "skills" / "build" / "SKILL.md",
    tests/test_skills.py:2198:    "plugins/factory/skills/build/SKILL.md",
    tests/test_skills.py:2615:    skill = (FACTORY / "skills" / "build" / "SKILL.md").read_text(encoding="utf-8")

### Call 6

Command:
    grep -rn "SKILL.md\|_skill_text\|def _skill\|BUILD_SKILL\|LAND_SKILL" tests/*.py | grep -v "^tests/test_skills.py" | head -80
Exit: 0
Output:
    tests/test_land.py:3743:        "skills/{a,b/SKILL.md"
    tests/test_preflight.py:284:    skill = (ROOT / "skills" / "ship" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_modules.py:2546:    skill = (ROOT / "plugins" / "factory" / "skills" / "decide" / "SKILL.md").read_text("utf-8")
    tests/test_nits.py:286:        text = (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    tests/test_output_checks.py:280:        path = ROOT / "skills" / skill / "SKILL.md"
    tests/test_output_checks.py:284:        assert words in text, f"{field}: {words!r} isn't in {skill}'s SKILL.md"
    tests/test_retro.py:775:    assert set(prose["skills"]) == {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
    tests/test_retro.py:780:    skill = (ROOT / "skills" / "ship" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_retro.py:782:    beside = {p.name for p in (ROOT / "skills" / "ship").glob("*.md")} - {"SKILL.md"}
    tests/test_retro.py:790:    skill = (ROOT / "skills" / "setup" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_retro.py:6675:    text = (ROOT / "skills" / "retro" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_retro.py:7287:    skill = (ROOT / "skills" / "retro" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_retro.py:8261:- **`/sdlc:ship`**: ships. Overlaps: `command:code-review` (unevaluated), `command:ship` (unevaluated). Specified: `skills/ship/SKILL.md`. Depends on: nothing.
    tests/test_risk.py:180:    ship = (ROOT / "skills" / "ship" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_surface.py:126:    (plugin / "skills" / "made-up" / "SKILL.md").write_text("# Made up\n", encoding="utf-8")
    tests/test_surface.py:131:    skills = {p.parent.name for p in (plugin / "skills").glob("*/SKILL.md")}
    tests/test_surface.py:473:    folders = {f"sdlc:{p.parent.name}" for p in (ROOT / "skills").glob("*/SKILL.md")} | {
    tests/test_surface.py:475:        for p in (ROOT / "plugins" / "factory" / "skills").glob("*/SKILL.md")
    tests/test_surface.py:487:            assert side.endswith(".md") and side != "SKILL.md", key
    tests/test_surface.py:716:        (root / "skills" / s / "SKILL.md").write_text(f"# {s}\n", encoding="utf-8")

### Call 7

Command:
    grep -n "def _side_files\|def _skill_text\|def _block_commands\|def test_a_skill_s_side_files\|def test_the_build_skill_handles\|def test_skills_run_config\|^FACTORY\|^ROOT\|def _skill_dirs\|def test_the_factory_has_one_hook" tests/test_skills.py; sed -n 2140,2210p tests/test_skills.py; sed -n 2600,2640p tests/test_skills.py
Exit: 0
Output:
        assert "3. **Hand it back.**" not in skill, "the hand-back is the loop's step, not a line"


    def test_every_place_that_takes_a_nit_in_names_the_marker() -> None:
        """181 R4: a landing retires only the nits on a `Nits taken in:` line, so every word that
        tells a person or an agent how to take a nit in names that line."""
        places = [
            ROOT / "skills" / "intent" / "SKILL.md",
            ROOT / "skills" / "intent" / "batch.md",
            ROOT / "skills" / "spec" / "SKILL.md",
            FACTORY / "skills" / "land" / "SKILL.md",
            FACTORY / "README.md",
            FACTORY / "agents" / "spec-writer.md",
            FACTORY / "prompts" / "spec.md",
        ]
        missing = [
            p.relative_to(ROOT).as_posix()
            for p in places
            if "Nits taken in:" not in p.read_text(encoding="utf-8")
        ]

### Call 8

Command:
    sed -n 19,120p tests/test_skills.py; sed -n 1340,1400p tests/test_skills.py; sed -n 1480,1520p tests/test_skills.py
Exit: 0
Output:
                    }
                ],
            },
        }
        assert isinstance(hooks["description"], str) and hooks["description"]
        assert 0 < hook["timeout"] <= 30


    def test_the_factory_depends_on_sdlc_and_shares_its_version() -> None:
        factory, sdlc = _manifest(FACTORY), _manifest(ROOT)
        assert factory["name"] == "sdlc-factory" and factory["dependencies"] == ["sdlc"]
        assert factory["version"] == sdlc["version"], "one release carries both"
        assert factory["license"] == "MIT"


    # Each agent's tools: only the builder and the resolver may change files, the resolver only the
    # files a conflict names. A reviewer or the approver that could Edit or Write would be a second
    # builder nobody asked for, and the spec-writer's draft must reach the person before anything is
    # written.
    # 330: every agent with a shell lists `Bash` and `PowerShell`, whichever the harness gives it.

### Call 9

Command:
    grep -n "def cmd_instruct_hook\|^SESSION_PROMPTS\|^PROMPTS_DIR" plugins/factory/scripts/factory.py; sed -n "$(grep -n 'def cmd_instruct_hook' plugins/factory/scripts/factory.py | cut -d: -f1),+45p" plugins/factory/scripts/factory.py; grep -n -B6 "^SESSION_PROMPTS" plugins/factory/scripts/factory.py
Exit: 0
Output:
        def refuse(rows: list[dict]) -> str | None:
            state = next((s for s in run_records.instruction_state(rows, []) if s["id"] == ident), None)
            if state is None:
                return f"{ident} is no line in the supervisor ledger"
            return None if state["open"] else f"{ident} is closed already"

        try:
            append_instruction(root, {"kind": "close", "id": ident, "by": "person", "why": "said"},
                               refuse)  # fmt: skip
        except ValueError as e:
            return emit({"refusals": [str(e)]}, 1)
        except OSError as e:
            return emit({"refusals": [f"the supervisor ledger couldn't take the close: {e}"]}, 1)
    8027-        "autopilot": {"wave": "brief", "intent": "brief seed template"},
    8028-    }.items()
    8029-}  # fmt: skip
    8030-# The prompts a session reads itself, never sent to an agent and never parsed into parts: the
    8031-# supervisor's own (485), which the build and land skills name and `instruct --hook` points back to
    8032-# after a context summary. A file of `PROMPTS_DIR` is one of these or a key of `PROMPT_PARTS`.
    8033:SESSION_PROMPTS = ("orienting",)

### Call 10

Command:
    sed -n 600,700p tests/test_supervisor.py; grep -n "orienting\|instruct --hook\|points the session\|names it" AGENTS.md plugins/factory/README.md docs/REFERENCE.md docs/FEATURES.md plugins/factory/hooks/hooks.json skills/retro/SKILL.md docs/*.md | head -40
Exit: 0
Output:
    plugins/factory/README.md:1500:- **Every scaled reviewer runs on sonnet**, haiku nowhere unless `[models]` names it: 124's ui and
    docs/REFERENCE.md:155:then close does nothing new. When the base branch's config from before the merge names it (so a
    docs/REFERENCE.md:158:and before the cleanup, with thirty minutes to finish, and `/sdlc:close`'s question names it. A
    docs/REFERENCE.md:685:`- **lead**` bullet. Nothing else reads it, and `sdlc.py status` names it when it is missing or
    docs/REFERENCE.md:713:now misread. That is a config key a release retired (`RETIRED_KEYS` in `sdlc.py` names its
    docs/REFERENCE.md:846:names it on a `fixes: [<id>]` line in its intent (`/sdlc:intent <id>` writes it); `status` leaves
    docs/REFERENCE.md:939:question, else `/sdlc:intent <id>`; a seed neither can open names its fix instead, `/sdlc:setup`
    docs/REFERENCE.md:1197:them; a Tier 2's card adds how many of the files `plan.md`'s `## Files to change` names its branch
    docs/REFERENCE.md:1276:board's `/state.json` names its repo by a hash of the main checkout's path, never the path);
    docs/REFERENCE.md:1522:or `startup_failure`, `/sdlc:status` names it under Problems, `origin/main: CI is red at <sha>
    docs/REFERENCE.md:1540:placeholder, and a field that still names it is left out, saying so. The issue sets no label,
    docs/REFERENCE.md:1702:tag = "{name}/v{version}"           # every unit's, unless it names its own
    docs/REFERENCE.md:1860:to the register, each `done` (a change in the window names it on `idea:` or `fixes:`), `dropped`
    docs/REFERENCE.md:1868:names it on its intent's `proposed:` line, `dropped` with the `change` when only a dropped one
    docs/REFERENCE.md:2181:once though every change in the prefix names it, with `per_change`; `base_moves`, each change's last
    docs/REFERENCE.md:2417:`unknown`; a seed `shipped` (a closed change names it on `idea:`, or, by id alone, fixed it,
    docs/REFERENCE.md:2447:and the dialogs whose question names its `NNN-slug`. Each agent the factory ran as a session of its
    docs/REFERENCE.md:2544:  one hook in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs `instruct --hook` after a
    docs/REFERENCE.md:2545:  context summary: it prints the path of `prompts/orienting.md` and the open lines into the
    docs/FEATURES.md:83:- **`orienting`**: the supervisor's own prompt, `plugins/factory/prompts/orienting.md`, which the build and land skills name and no agent is sent: what to read, the order of picks, one change or several, landing now or w

### Call 11

Command:
    grep -n "def prose_metrics\|def _factory_in_play\|OWN_REPO_BRANCHES\|FACTORY_DIR =" scripts/*.py | head; sed -n "$(grep -n 'def prose_metrics' scripts/retro.py | cut -d: -f1),+75p" scripts/retro.py
Exit: 0
Output:
        if units and rec is not None:
            paths = sdlc.change_paths(home, rec)
            mine = {u["name"] for u in units if sdlc.risk_paths(paths, u["paths"])}
        for tag in (tags or "").splitlines():
            unit = sdlc._tag_unit(patterns, tag)
            if unit is not False and (mine is None or unit in mine):
                return tag
        return None


    def _evidence(
        home: Path, commands: list[str], timeout: float | None = None, limit: int | None = None
    ) -> list[dict]:
        """Each evidence command's output, run from the repo root, one after another. Passed through
        unread: what it means is the host's, and the retrospective's to judge. A command that fails or
        hangs is a row saying so, never a failed retrospective. The limits are `EVIDENCE_TIMEOUT` and
        `EVIDENCE_LIMIT` unless given, read when it runs."""
        timeout = EVIDENCE_TIMEOUT if timeout is None else timeout
        limit = EVIDENCE_LIMIT if limit is None else limit
        rows = []

### Call 12

Command:
    sed -n 3985,4040p scripts/retro.py; sed -n 765,800p tests/test_retro.py; grep -n "prose" skills/retro/SKILL.md docs/REFERENCE.md | head
Exit: 0
Output:
        assert setup["lines"] == len(skill.splitlines()) and set(setup["branches"]) == {"drafts.md"}
        assert prose["sdlc_py_lines"] > 1000


    # ---------------------------------------------------------------- transcripts


    def _home(tmp_path: Path, monkeypatch) -> Path:
        home = tmp_path / "home"
        (home / ".claude" / "projects").mkdir(parents=True)
    skills/retro/SKILL.md:30:one, the outcome lines of the product doc (`docs.product`), never its prose.
    skills/retro/SKILL.md:160:- `prose`: each skill's size and estimated tokens (its `SKILL.md`, which every run reads; the files
    skills/retro/SKILL.md:209:    agent put in prose), `interrupt`, `fix` (asking for the review's own findings to be fixed,
    skills/retro/SKILL.md:253:- **Three skills at most**: the three largest by `est_tokens` in `prose.skills` (or by `tokens` sum
    skills/retro/SKILL.md:261:1. **Cost.** Steps a skill does in prose that are deterministic: they read the same inputs and
    skills/retro/SKILL.md:264:   `prose`, or measured from `tokens`). Also docs every run reads in full when it only needs one
    docs/REFERENCE.md:1293:name `<user>` inside any such path (pytest's `<tmp>/pytest-of-<user>/…`), never in prose. PASS only
    docs/REFERENCE.md:1564:Its body is prose on how to choose: which milestone a change goes in, who owns what.
    docs/REFERENCE.md:1594:reports an open outcome without one. The rest of the doc is prose for people.
    docs/REFERENCE.md:1612:doc's outcome lines as well as the direction doc; it never edits the doc's prose.

### Call 13

Command:
    sed -n 465,495p tests/test_surface.py; sed -n 158,164p skills/retro/SKILL.md; grep -n "prose\b\|\`prose\`" docs/REFERENCE.md | head
Exit: 0
Output:
    def test_a_batch_only_call_runs_outside(tmp_path: Path) -> None:
        """345 R1: a side file `SKILL_RUNS` classes is a call site of its own: `groups`, run only by
        `/sdlc:intent`'s batch, which never enters a worktree, is unmeasured even when the intent
        ran."""
        assert sdlc.retro.SKILL_RUNS["sdlc:intent/batch.md"] == "outside"
      `process.underneath.changed`: a Claude Code, model or plugin version that moved can shift every
      figure at once.
    - `prose`: each skill's size and estimated tokens (its `SKILL.md`, which every run reads; the files
      read only when a branch applies are its `branches`) and commands, plus the host docs the skills
      read.
    - `architecture`: where the code is going, from git. Each change in `changes` carries `added`,
      `deleted` and `by_kind` (`code`, `tests`, `docs`, told apart as `kinds` says: the conventions,
    1293:name `<user>` inside any such path (pytest's `<tmp>/pytest-of-<user>/…`), never in prose. PASS only
    1564:Its body is prose on how to choose: which milestone a change goes in, who owns what.
    1594:reports an open outcome without one. The rest of the doc is prose for people.
    1612:doc's outcome lines as well as the direction doc; it never edits the doc's prose.
    1670:under its `# ` title when it has one. A changelog that opens with prose, a table or a Keep a
    1914:host's `[cases]`); `prose` leaves out ship's branch for them there.
    2034:and a `#` line inside a string is a comment; prose is never counted, and a suffix with no marker
    2591:put in prose), `interrupt`, `fix` (asking for the review's own findings to be fixed, before it,

### Call 14

Command:
    sed -n 1906,1916p docs/REFERENCE.md; sed -n 2538,2550p docs/REFERENCE.md; sed -n 440,450p AGENTS.md; sed -n 922,940p plugins/factory/README.md; cat plugins/factory/hooks/hooks.json
Exit: 0
Output:
    blocking decision whose first option is `add a requirement: <the requirement, worded to be
    checkable>`. When your answer starts with those words, `verdicts` names `amend` (after a `move`,
    before an `upgrade`), and `factory.py amend` makes one fixed edit to `spec.md`. It adds one line
    {
      "description": "One hook. After a context summary, points the session back to the factory's prompts/orienting.md and lists the person's open instructions about the queue, ranked first: it reads the supervisor ledger, writes nothing, and p
      "hooks": {
        "SessionStart": [
          {
            "matcher": "compact",
            "hooks": [
              {
                "type": "command",
                "command": "uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/factory.py instruct --hook",
                "timeout": 30
              }
            ]
          }
        ]
      }
    }

### Call 15

Command:
    grep -rn "orienting\|ORIENTING" tests/ | grep -v "^tests/test_supervisor.py:6[23]" | head -30
Exit: 0
Output:
    tests/test_prompts.py:703:    assert "orienting" in factory.SESSION_PROMPTS
    tests/test_skills.py:1487:    to `prompts/orienting.md` and the open instructions; no hook before a shell call, no other

### Call 16

Command:
    sed -n 690,730p tests/test_prompts.py; grep -rn "prompts\" / \"\|PROMPTS_DIR\|prompts/" tests/test_supervisor.py tests/test_prompts.py | head
Exit: 0
Output:
    FAKE_CLAUDE = """\
    #!/usr/bin/env python3
    import json, os, sys
    with open(os.environ["FAKE_CLAUDE_LOG"], "a", encoding="utf-8") as f:
        f.write(json.dumps(sys.argv[1:]) + "\\n")
    print(json.dumps({"type": "result", "is_error": False, "result": "ok"}))
    """


    def _repo(tmp_path: Path) -> Path:
    tests/test_supervisor.py:628:    prompt = (factory.PROMPTS_DIR / "orienting.md").as_posix()
    tests/test_prompts.py:2:the text the script sent when its prompts moved into `plugins/factory/prompts/` (164) as each
    tests/test_prompts.py:6:The recorded copies in `tests/prompts/` are snapshots: re-recorded (`SDLC_RECORD_PROMPTS=1`)
    tests/test_prompts.py:621:    path = tmp_path / "prompts" / "case.txt"
    tests/test_prompts.py:718:    monkeypatch.setattr(factory, "PROMPTS_DIR", copy)
    tests/test_prompts.py:774:    assert code == 1 and f"prompts/{name}.md" in refusal and why in refusal, refusal
    tests/test_prompts.py:787:    assert refusal and refusal.startswith(f"prompts/{name}.md, part "), refusal
    tests/test_prompts.py:793:    monkeypatch.setattr(factory, "PROMPTS_DIR", tmp_path / "nowhere")
    tests/test_prompts.py:796:    assert isinstance(refused, str) and "prompts/build.md" in refused, refused
    tests/test_prompts.py:821:    monkeypatch.setattr(factory, "PROMPTS_DIR", copy)

### Call 17

Command:
    grep -n "base\|round_check\|^check" .sdlc/config.toml | head; git merge-base HEAD main; git rev-parse HEAD
Exit: 0
Output:
    7:check = "./check.sh"
    10:# (tests/round_gate.py). A landing runs `check`, or, for a change alone on the base whose round
    13:round_check = "./check.sh --round"
    70:# some of it and its size, read from the base branch. Then comment health for the Quality pillar,
    2e5574bdad16502620355bb75784c49d788301b2
    2e5574bdad16502620355bb75784c49d788301b2

### Call 18

Command:
    sed -n 1,60p tests/test_supervisor.py | head -60; grep -n "def _scene\|def _words\|def _instruct\|def _ledger" tests/test_supervisor.py
Exit: 0
Output:
        return path.read_bytes() if path.exists() else None


    def _check(root: Path, text: str) -> Path:
        path = factory.main_checkout(root) / factory.INSTRUCTION_CHECK_FILE
        _write(path, text)
        return path


    def _from(root: Path, text: str) -> Path:
        """The person's own words a clarified instruction restates (497 R6), beside the words file."""
        path = factory.main_checkout(root) / factory.INSTRUCTION_FROM_FILE
        _write(path, text)
        return path


    26:def _ledger(root: Path) -> Path:
    30:def _words(root: Path, text: str = WORDS) -> Path:
    61:def _instruct(capsys, tree: Path, names: str | None = "288", rank: str | None = None,
    82:def _scene(tmp_path: Path) -> tuple[Path, Path]:

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_supervisor.py")
    s = p.read_text()
    start = s.index("def test_the_hook_points_back_and_is_silent_in_an_agents_session(")
    end = s.index("# ---------------------------------------------------------------- R10, R12: start")
    new = '''def test_the_hook_prints_orienting_and_is_silent_in_an_agents_session(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """508 R13, R14 (485 R12): outside an agent's session `instruct --hook` prints a line naming
        `orienting.md` in the running plugin, then the file's text whole, then the open lines in rank
        order, or that none is open, then any problem; exit 0 with no ledger, an unreadable one and
        outside git (the line and the text alone); inside an agent's session nothing; and it writes
        nothing to the git common dir, no lock included. A file it can't read (missing, or bad UTF-8)
        gives the old pointer with a problem under it, and the instructions as usual."""
        root, tree = _scene(tmp_path)
        path = factory.PROMPTS_DIR / "orienting.md"
        prompt = path.as_posix()
        text = path.read_text(encoding="utf-8")
        head = f"After a context summary, the factory's {prompt} again, whole:"
        before = _common(root)
        code, out = _hook(capsys, monkeypatch, root)
        assert code == 0 and out.startswith(f"{head}\\n{text}"), out[:200]
        assert out.index(text) < out.index("No open instructions."), "the text comes first"
        assert "read " + prompt not in out and " again." not in out.split("\\n", 1)[0], out[:200]
        assert _common(root) == before
        _words(root, "second, unranked\\nover two lines")
        assert _instruct(capsys, tree, None)[0] == 0
        _words(root, "first, ranked")
        assert _instruct(capsys, tree, None, "1")[0] == 0
        (factory._slot_dir(root) / factory.SUPERVISOR_LOCK).unlink()
        with _ledger(root).open("a", encoding="utf-8", newline="\\n") as f:
            f.write("not json\\n")
        before = _common(root)
        code, out = _hook(capsys, monkeypatch, root)
        assert code == 0 and out.startswith(f"{head}\\n{text}"), out[:200]
        rest = out[len(head) + 1 + len(text):]
        assert rest.lstrip("\\n").startswith("Your open instructions, ranked first:"), rest
        assert rest.index("S2") < rest.index("first, ranked") < rest.index("S1"), rest
        assert "#1" in rest and "not JSON" in rest, rest
        assert _common(root) == before, "the hook writes nothing and opens no lock"
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        assert _hook(capsys, monkeypatch, root) == (0, "")
        monkeypatch.delenv(factory.AGENT_SESSION_ENV)
        # R14: a file it can't read is the old pointer, a problem, then the instructions.
        for name, body in (("missing", None), ("bad", b"\\xff\\xfe not utf-8\\n")):
            folder = tmp_path / f"prompts-{name}"
            folder.mkdir()
            if body is not None:
                (folder / "orienting.md").write_bytes(body)
            monkeypatch.setattr(factory, "PROMPTS_DIR", folder)
            gone = (folder / "orienting.md").as_posix()
            code, out = _hook(capsys, monkeypatch, root)
            lines = out.splitlines()
            assert code == 0 and lines[0] == f"After a context summary, read {gone} again.", out
            assert lines[1].startswith(f"- problem: couldn't read {gone}: "), out
            assert lines[2] == "Your open instructions, ranked first:", out
        monkeypatch.setattr(factory, "PROMPTS_DIR", path.parent)
        _ledger(root).unlink()
        _ledger(root).mkdir()
        code, out = _hook(capsys, monkeypatch, root)
        assert code == 0 and out.startswith(f"{head}\\n{text}") and "couldn't read" in out, out[-300:]
        outside = tmp_path / "outside"
        outside.mkdir()
        monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path))
        code, out = _hook(capsys, monkeypatch, outside)
        assert code == 0 and out == f"{head}\\n{text}\\n", out[-300:]


    '''
    p.write_text(s[:start] + new + s[end:])
    EOF
    uv run --group dev pytest -q tests/test_supervisor.py -k hook -p no:randomly 2>&1 | tail -5
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/508-supervisor-reads-less/tests/test_supervisor.py:636: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_supervisor.py::test_the_hook_prints_orienting_and_is_silent_in_an_agents_session
    1 failed, 50 deselected in 1.14s

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = "# after a context summary, then the open instructions (508). A file of `PROMPTS_DIR` is one of these or a key of `PROMPT_PARTS`.\n"
    new = "# after a context summary, then the open instructions (508). A file of `PROMPTS_DIR` is one of\n# these or a key of `PROMPT_PARTS`.\n"
    assert old in s
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_supervisor.py::test_the_hook_prints_orienting_and_is_silent_in_an_agents_session 2>&1 | tail -15
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.53s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_supervisor.py::test_the_hook_prints_orienting_and_is_silent_in_an_agents_session 2>&1 | grep -E "Error|assert|passed|failed" | head -5
Exit: 0
Output:
    >       assert code == 0 and out.startswith(f"{head}\n{text}"), out[:200]
    E       AssertionError: After a context summary, the factory's <path-to-clone>/.claude/worktrees/508-supervisor-reads-less/plugins/factory/prompts/orienting.md again, whole:
    E       assert (0 == 0 and False)
    <path-to-clone>/.claude/worktrees/508-supervisor-reads-less/tests/test_supervisor.py:636: AssertionError
    1 failed in 0.40s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_supervisor.py::test_the_hook_prints_orienting_and_is_silent_in_an_agents_session 2>&1 | grep -E "^E|passed|failed|py:[0-9]+:" | head -4
Exit: 0
Output:
    E           AssertionError: After a context summary, read <tmp>/pytest-of-<user>/pytest-3502/test_the_hook_prints_orienting0/prompts-missing/orienting.md again.
    E             - problem: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-3502/test_the_hook_prints_orienting0/prompts-missing/orienting.md'
    E             Your open instructions, ranked first:
    E             - S2 #1: first, ranked

### Call 23

Command:
    uv run --group dev pytest -q tests/test_supervisor.py::test_the_hook_prints_orienting_and_is_silent_in_an_agents_session
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.62s

### Call 24

Command:
    grep -n "READ_ONLY_CHECK\|def read_only\|READ_ONLY =" plugins/factory/scripts/*.py scripts/sdlc.py | head; ls .sdlc/work/ | tail -5; ls .claude/worktrees 2>/dev/null | head
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1905:def read_only_command(text: str, checkout: Path) -> str | None:
    scripts/sdlc.py:12339:READ_ONLY = (
    508-supervisor-reads-less
    inbox.md

### Call 25

Command:
    sed -n 1840,1990p plugins/factory/scripts/landing.py
Exit: 0
Output:
        path = folder / "checks.md"
        return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


    def _checks_now(folder: Path, tree: Path) -> tuple[list[dict], str | None]:
        """Each acceptance check as `sdlc.py preflight` gives it (`acceptance()`, the parser `sdlc.py
        accept` runs them with), `name` and `command`; or why they can't be read."""
        pre, said = _preflight(folder, tree)
        if pre is None:
            return [], f"preflight couldn't be read: {said.strip()[-300:]}"
        part = pre.get("checks") or {}
        if part.get("problems"):
            return [], "; ".join(part["problems"])
        return [{"name": c["name"], "command": c["command"]} for c in part.get("checks") or []], None


    # The approver's judgement of a changed `checks.md`, `build/land-<n>.checks.md`: the first line,
    # which the script writes, is the hash of the file it judged; the reply under it opens with its
    # answer (`factory.CHECKS_RE`).
    JUDGED_RE = re.compile(r"^Judged: ([0-9a-f]{16})\s*$")

### Call 26

Command:
    grep -n -A8 "^READ_ONLY_PROGRAMS\|^READ_ONLY_GIT " plugins/factory/scripts/landing.py; git log --oneline -30 --diff-filter=A --name-only -- '.sdlc/work/*/checks.md' | head -10
Exit: 0
Output:
    1826-                                "false", "git"})  # fmt: skip
    1827:READ_ONLY_GIT = frozenset({"log", "show", "diff"})
    1828-READ_ONLY_GIT_REFUSED = ("--output", "--ext-diff", "--textconv")
    1829-# grep's flags that follow a symlink while recursing (GNU `-R`, BSD `-S` and `-O`, ugrep `-R` and
    1830-# `-S`), which the path rule can't see: a link inside the checkout read through to a file outside.
    1831-GREP_FOLLOWS = frozenset("RSO")
    1832-# The greps the flag rules below bind: `ugrep` named as itself is one, its `-O` read as ugrep's
    1833-# extension filter (`UGREP_EXTENSION`), not BSD's follow, since its command word proves the binary
    1834-# with nothing run (320). `ug` is not on the list: it loads a `.ugrep` config, which may run a
    1835-# program. Any other grep, ugrep under the name `grep` included, keeps every flag refused.
    1171e604 Remove the older-deploy-record shim
    .sdlc/work/503-remove-older-deploy-shim/checks.md
    8d152d13 One reader of a factory run's records, loaded by both scripts, in place of pinned copies
    .sdlc/work/495-one-record-reader/checks.md
    ff71d0eb Every test in the suite can fail: the tautological and drifted tests looked at again
    .sdlc/work/502-tests-that-can-fail/checks.md
    7461f321 Move `landing.py`'s train and patch-round code into modules of their own
    .sdlc/work/500-train-and-patch-modules/checks.md
    0dc83ad4 Approval questions are short and plain, with the full terms one answer away
    .sdlc/work/499-short-approval-questions/checks.md

### Call 27

Command:
    git show 7461f321:.sdlc/work/500-train-and-patch-modules/checks.md | head -60
Exit: 0
Output:
    def git(*args):
        return subprocess.run(["git", *args], capture_output=True, encoding="utf-8", check=True).stdout


    base = git("merge-base", "HEAD", "main").strip()
    EXEMPT = {"tests/test_modules.py", "tests/round_gate.py", "tests/test_round_gate.py",
              "tests/test_windows.py", "tests/test_factory_depth.py", "tests/test_git_reads.py",
              "tests/test_function_heat.py"}
    READS = (("factory.patch_round.patch_unamended", "factory.landing.patch_unamended"),
             ("factory.patch_round.patch_amended", "factory.landing.patch_amended"),
             ("setattr(factory.train,", "setattr(factory.landing,"),
             ("factory.train.", "factory.landing."),
             ("setattr(factory.patch_round,", "setattr(factory,"),
             ("factory.patch_round.", "factory."),
             ("TRAIN_PY", "LANDING_PY"))


    def norm(text):
        for old, new in READS:

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/prompts/orienting.md")
    s = p.read_text()

    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)

    rep("""> work. Running the agents stays in the build and land skills, which name this file; nothing here
    > starts, stops or approves a step. The supervisor reads it at the session's first build and again
    > after every context summary. `factory.py` never sends it to an agent.""",
    """> work. Running the agents stays in the build and land skills, which name this file; nothing here
    > starts, stops or approves a step. The supervisor reads it at the session's first build or
    > landing, and after every context summary the factory's hook prints it whole, so no `Read` is
    > needed then. `factory.py` never sends it to an agent.""")

    rep("""pick of what comes next is the supervisor's own, made on everything read above, the person's ranked
    instructions first. The supervisor""",
    """pick of what comes next is the supervisor's own, made on everything read above and following *The
    order of picks*, below. The supervisor""")

    start = s.index("### The order of picks")
    end = s.index("### One change or several")
    s = s[:start] + """### The order of picks

    When more than one thing could come next, the supervisor picks in this order, higher first: four
    groups, their ten picks numbered straight through, so a pick's number means one thing.

    **To unblock**

    1. The pipeline is broken: a red base branch, a `vet --strict` problem, a deploy that stopped, a
       refused push.
    2. A running change waits on the person: a blocking decision, a stop the supervisor can't mend, or
       a drafted spec or build question awaiting its yes.

    **To finish**

    3. Land what is ready, now or with others (*Landing now or waiting*, below), the defaults,
       findings, person's steps and cases folded into the landing's one question.
    4. A step only the person can run after a landing.

    **To start**

    5. A high bug.
    6. The ranked instructions, highest first, outside work the person named included.
    7. Other bugs, then keeping the lanes full: the next ready seed or theme, when fewer changes build
       than the machine has room for.

    **For upkeep**

    8. Landed work not on the remote, or a release that is due.
    9. A retrospective that is due, or milestones with nothing left in their groups.
    10. Grooming the register (themes, retirements with reasons, `Priority:` lines the work has
        overtaken, nits whose code has moved), only proposed, each edit through the person's yes in
        `/sdlc:idea` or `/sdlc:bug`.

    Its rules:

    - Ranked instructions order the items within every rank and never lift one into a higher rank.
    - A standing instruction may change a pick at any rank (*Standing instructions*, below); it never
      moves a rank of its own.
    - Before the person leaves, whatever would need them in the next hours goes first, in one dialog
      where it can.
    - Findings and version notes are said once and are never a pick.

    """ + s[end:]

    start = s.index("One possible rendering, not a template:")
    end = s.index("### When nothing changed")
    s = s[:start] + s[end:]

    start = s.index("### How to check")
    end = s.index("### Claude Code's own features")
    s = s[:start] + """### How to check

    How an instruction's words, how-to-check words and short name are drafted, shown and recorded is
    the build skill's *Words about the queue* (`skills/build/words.md`). At each update the supervisor
    follows the how-to-check words to say where the instruction stands. They may name any command or
    file, outside the repo included. Nothing guards what it runs or reads: the repo's own scripts
    refuse what they should, every command still runs behind the session's permissions, and the
    person allows a write outside the repo.

    """ + s[end:]

    rep("""A context summary cuts the skills' text, and this file's with it. After one, read this file again
    before the next update, with the open instructions the factory's hook prints after the summary
    (`instruct --hook`); then read the state afresh, as *What to read* says, before saying where
    anything stands.""",
    """A context summary cuts the skills' text, and this file's with it. After one, the factory's hook
    (`instruct --hook`) prints this file whole, then the open instructions, so no `Read` of it is
    needed; then read the state afresh, as *What to read* says, before saying where anything stands.""")
    p.write_text(s)
    EOF
    git diff --stat plugins/factory/prompts/orienting.md; sed -n 118,150p plugins/factory/prompts/orienting.md
Exit: 0
Output:
    a newer release, a setup nudge) is said once a session, then left out. A long preview, a spec, a
    diff or a record is summarized as what changed, with the full file named so the person can open it,
    never pasted whole. A count that didn't move is no news.

    ## The person's session

    ### When to update

    The supervisor gives the update when something happened: an agent, gate, check or train ends;
    something is filed, decided or answered; or the person asks. Never by polling: no turn is spent
    asking the scripts whether anything changed, and no update is given on a timer. A turn that did no
    work gives none.

    ### The update

    The update has three parts, in this order, each opened by its name as a bold line in capitals,
    with a `---` rule between them and no `###` heading, so the three read apart without a page of
    white space. It uses no checkboxes. What goes in each part is chosen to fit what is being
    reported, which differs by host and by instruction: an instruction may have no milestones, and an
    item may be a change, a seed, a task or a step.

### Call 29

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -20
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] id

    positional arguments:
      id          the 3-digit id, e.g. 025

    options:
      -h, --help  show this help message and exit
      --shipping  a step of /sdlc:ship: mark the change as being shipped, for the
                  board

### Call 30

Command:
    uv run --quiet --script scripts/sdlc.py accept 508
Exit: 0
Output:
          "command": "uv run --quiet --group dev python - <<'EOF'\nimport re\nimport sys\nfrom pathlib import Path\n\ntext = Path(\"plugins/factory/prompts/orienting.md\").read_text(encoding=\"utf-8\")\npart = text.split(\"### The order of pick
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "orienting.md trimmed",
          "command": "uv run --quiet --group dev python - <<'EOF'\nimport subprocess\nimport sys\n\npath = \"plugins/factory/prompts/orienting.md\"\nbase = subprocess.run([\"git\", \"merge-base\", \"HEAD\", \"main\"], capture_output=True,\n
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 31

Command:
    sed -n 1,60p tests/test_retro.py | grep -n "import\|^ROOT\|^def _repo\|^def _retro\|^sdlc"; grep -n "^def _repo\|^def _retro" tests/test_retro.py; grep -n "def factory_enabled\|def _own_repo" scripts/sdlc.py
Exit: 0
Output:
    13:import os
    14:import re
    15:import shutil
    16:import subprocess
    17:import sys
    18:from collections import Counter
    19:from datetime import date
    20:from pathlib import Path
    22:import pytest
    24:ROOT = Path(__file__).resolve().parents[1]
    28:    spec = importlib.util.spec_from_file_location("sdlc_retro", ROOT / "scripts" / "sdlc.py")
    29:    mod = importlib.util.module_from_spec(spec)
    34:sdlc = _load()
    76:def _repo(tmp_path: Path) -> Path:
    164:def _retro(root: Path) -> dict:
    2314:def _retro_report_at(root: Path, day: str, report: str) -> None:
    3371:def _retrospective(root: Path, day: str, direction: str, register: str | None = None) -> None:
    6561:def _report(root: Path) -> str:
    842:def factory_enabled(home: Path) -> tuple[bool, str | None]:
    8014:def _own_repo(main: Path) -> bool:

### Call 32

Command:
    sed -n 842,880p scripts/sdlc.py; grep -n "factory_enabled" tests/test_retro.py tests/conftest.py | head
Exit: 0
Output:
            if named:
                return named[0] is True, scope
        return False, None


    def cmd_config(root: Path) -> int:
        """The resolved settings as JSON, for every skill's Step 0. Writes nothing; exit 1 only when
        `.sdlc/config.toml` exists and won't parse, because then nothing it says can be trusted."""
        cfg, warnings, parsed = load_config(root)
        docs: dict[str, object] = {"explore": cfg["docs"]["explore"]}
        for key in DOC_FILES:
            rel = cfg["docs"][key]
            docs[key] = doc_path(root, key, rel) if rel else None
        docs["read_before_design"] = [
            doc_path(root, "read_before_design", rel) for rel in cfg["docs"]["read_before_design"]
        ]
        # Not warned about: the defaults name two places a CLAUDE.md can be, and a repo has one.
        docs["context"] = [doc_path(root, "context", rel) for rel in cfg["docs"]["context"]]
        # Folders and globs, given as written: none is a file to say is missing.
        docs["reviewed"] = list(cfg["docs"]["reviewed"])

### Call 33

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play 2>&1 | grep -E "^E|passed|failed" | head -4
Exit: 0
Output:
    E       KeyError: 'factory_skills'
    1 failed in 3.09s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills 2>&1 | grep -E "^E|passed|failed" | head -4
Exit: 0
Output:
    E       KeyError: 'branches'
    1 failed, 1 passed in 25.10s

### Call 35

Command:
    head -12 skills/intent/batch.md; echo ----; head -8 skills/ship/assumed.md; grep -n "batch.md" skills/intent/SKILL.md | head -3
Exit: 0
Output:
    for a batch; the rest of each step holds as it is. One question approves them all, and the
    session stays in the checkout it started in: it can enter only one worktree.

    ## Step 0

    Split the argument on `;` into groups, in order. Each group is one or more register ids, then
    optionally `as <slug>`, `tier <1|2>`, `after <slug>` (another group of this batch, created first)
    and `— <words>` last, the person's own words for that change alone. Keep each group's words aside:
    ----
    # Ship — assumed decisions

    `preflight`'s `branches` names this file when its `decisions` part lists an open line in the
    change's `.sdlc/work/NNN-slug/decisions.md`: a call an agent of the optional `sdlc-factory` plugin
    raised that no one has answered, whether or not its run reached its approver. A run that stopped
    before then (an evidence stop, a third red gate) has no `decision.md`, so `factory.md` isn't
    named, and this file alone shows what the build assumed.

    95:one run behind one question. Read `batch.md`, beside this file, now, and at each step below follow
    97:`batch.md` applies.
    101:For a batch, `batch.md`'s Step 1 replaces this interview.

### Call 36

Command:
    mkdir -p /tmp/split508 && cat > /tmp/split508/build_split.py <<'PYEOF'
    """Split build's SKILL.md into SKILL.md and seven side files, moving text whole."""
    import sys
    from pathlib import Path

    folder = Path(sys.argv[1])
    s = (folder / "SKILL.md").read_text(encoding="utf-8")


    def cut(start, end, keep_end=True):
        """Remove s[start:end) and return it; `start` and `end` are unique markers."""
        global s
        assert s.count(start) == 1, ("start", start[:70])
        i = s.index(start)
        assert s.count(end) == 1, ("end", end[:70])
        j = s.index(end)
        assert i < j, (start[:40], end[:40])
        if not keep_end:
            j += len(end)
        piece = s[i:j]
        s = s[:i] + s[j:]
        return piece


    def put(at, text):
        """Insert text before the unique marker `at`."""
        global s
        assert s.count(at) == 1, ("at", at[:70])
        i = s.index(at)
        s = s[:i] + text + s[i:]


    def rep(old, new, text=None):
        global s
        if text is None:
            assert s.count(old) == 1, ("rep", old[:70])
            s = s.replace(old, new)
            return None
        assert text.count(old) == 1, ("rep in piece", old[:70])
        return text.replace(old, new)


    # ---------------------------------------------------------------- Step 0
    fable0 = cut("**Fable, on the person's word alone.**", "**The UI reviewers join on their own.**")
    parked0 = cut("`start` also gives\n`parked`: the park", "On a run stopped at `stage: build` whose reading names a\nstop")
    reask0 = cut("On a run stopped at `stage: build` whose reading names a\nstop", "It\nwrites only two things:")
    restart0 = cut("**An escalated change can go back to the factory.**",
                   "**A change at `stage: test` whose decision stands gets a patch round instead**")
    upgraded0 = cut("**A run upgraded to Tier 2 part way**", "**If there are\nrefusals, show them and stop.**")
    hold0 = cut("A change no builder has started (Tier 1 at `plan`", "Show\neach wait with its measure,")
    release0 = cut("**A hold whose yes approved the run.**", "With no refusals, bring the change up to date")

    # ---------------------------------------------------------------- Step 1
    upgraded1 = cut("With `upgraded`, show first, naming the change:", "With a `restart`, show first,")
    restart1 = cut("With a `restart`, show first, naming the change:", "Then show the person, naming the change,")

    # ---------------------------------------------------------------- the seed and the patch round
    seed = cut("## A seed — opened and built behind the one question", "## A patch round")
    patch = cut("## A patch round — what a built change doesn't follow yet", "## Step 2 — WAIT")

    # ---------------------------------------------------------------- Step 3
    fable3 = cut("**After a yes that named Fable**", "**On the hold's answer**")
    hold3 = cut("**On the hold's answer**", "**For a seed, first open the change**")
    seed3 = cut("**For a seed, first open the change**", "With a spec draft, copy it into `spec.md`")
    written3 = cut("On an upgraded run whose `verdicts` said `written` true", "Then strike the open questions the\nspec")
    restart3 = cut("With a `restart`, run `restart` in place of both:", "**On a rerun whose `start` gave a\n`parked`")
    park3 = cut("**On a rerun whose `start` gave a\n`parked`", "**On a rerun whose `start` gave `reask`,**")
    reask3 = cut("**On a rerun whose `start` gave `reask`,**", "Every `factory.py agent` call below runs with\n`run_in_background`")

    # the loop
    findings = cut("When the person answers\n   one while the change is at `stage: build`",
                   "A\n   finding still open at `stage: test`")
    busy = cut("     A gate the host answered busy (the base branch's `[park] exit`)",
               "   - **`parked`**:")
    parked_body = cut("   - **`parked`**: the host's check said a resource", "   - **`fix`**:")
    answers_decide = cut("     **A typed answer that needs clarifying.**", "   - **`direct`**:")
    move = cut("   - **`move`**: the person's answer", "   - **`amend`**:")
    amend = cut("   - **`amend`**: the person's answer", "   - **`upgrade`**:")
    upgrade = cut("   - **`upgrade`**: the person's answer", "   - **`spec`**:")
    spec = cut("   - **`spec`**: an upgraded change owes", "   - **`review`**:")
    parked_stop = cut("     **A stop whose\n     `way` is `parked`**", "     The reading that stopped wrote")
    words = cut("### Words for a running change", "## Step 4 — Report it ready to land")

    out = {}
    for name, piece in [("fable0", fable0), ("parked0", parked0), ("reask0", reask0),
                        ("restart0", restart0), ("upgraded0", upgraded0), ("hold0", hold0),
                        ("release0", release0), ("upgraded1", upgraded1), ("restart1", restart1),
                        ("seed", seed), ("patch", patch), ("fable3", fable3), ("hold3", hold3),
                        ("seed3", seed3), ("written3", written3), ("restart3", restart3),
                        ("park3", park3), ("reask3", reask3), ("findings", findings),
                        ("busy", busy), ("parked_body", parked_body),
                        ("answers_decide", answers_decide), ("move", move), ("amend", amend),
                        ("upgrade", upgrade), ("spec", spec), ("parked_stop", parked_stop),
                        ("words", words)]:
        out[name] = piece
    Path("/tmp/split508/pieces").mkdir(exist_ok=True)
    for name, piece in out.items():
        (Path("/tmp/split508/pieces") / f"{name}.txt").write_text(piece, encoding="utf-8")
    Path("/tmp/split508/pieces/_rest.md").write_text(s, encoding="utf-8")
    print("ok", len(s))
    PYEOF
    cd <path-to-clone>/.claude/worktrees/508-supervisor-reads-less && python3 /tmp/split508/build_split.py plugins/factory/skills/build
Exit: 1
Output:
    Traceback (most recent call last):
      File "/tmp/split508/build_split.py", line 80, in <module>
        parked_stop = cut("     **A stop whose\n     `way` is `parked`**", "     The reading that stopped wrote")
      File "/tmp/split508/build_split.py", line 12, in cut
        assert s.count(start) == 1, ("start", start[:70])
    AssertionError: ('start', '     **A stop whose\n     `way` is `parked`**')

### Call 37

Command:
    sed -i '' 's|cut("     \*\*A stop whose\\n     `way` is `parked`\*\*"|cut("     **A stop whose `way` is `parked`**"|' /tmp/split508/build_split.py && grep -n "parked_stop = " /tmp/split508/build_split.py && python3 /tmp/split508/build_split.py plugins/factory/skills/build && ls /tmp/split508/pieces && git status --short plugins
Exit: 0
Output:
    parked_body.txt
    parked_stop.txt
    parked0.txt
    patch.txt
    reask0.txt
    reask3.txt
    release0.txt
    restart0.txt
    restart1.txt
    restart3.txt
    seed.txt
    seed3.txt
    spec.txt
    upgrade.txt
    upgraded0.txt
    upgraded1.txt
    words.txt
    written3.txt
     M plugins/factory/prompts/orienting.md
     M plugins/factory/scripts/factory.py

### Call 38

Command:
    cd /tmp/split508/pieces && wc -c *.txt | sort -n | tail -30; for f in busy parked0 reask0 written3 findings upgraded0; do echo "=== $f"; cat $f.txt; done
Exit: 0
Output:
    only while the change is at `stage: plan`, then `stage build`. === findings
    When the person answers
       one while the change is at `stage: build`, `Write` their words, as they gave them, to
       `.sdlc/work/NNN-slug/runs/tell.md` and record them on that line:

       ```bash
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to <D>
       ```

       It ticks the finding with their words, and refuses any line that isn't an open finding. Show
       the person the `words` it reports it wrote, exactly. An answer that needs a sentence of context
       to stand alone gets a clarified text, offered, asked and recorded as *A clarified text* under
       *Words for a running change* says: the dialog's options preview the ticked line and its
       `  - CLARIFIED FROM: <their words>` line, last in the finding's indented lines, and on the
       clarified option `Write` the approved text to `runs/tell.md` and their words to
       `runs/tell-from.md`, then run `tell <NNN> --to <D> --clarified`. === upgraded0
    **A run upgraded to Tier 2 part way**
    (see `upgrade` in Step 3) is named by `start`'s `upgraded`, its `round` (P, the upgraded run's
    first), the `decision` that upgraded it and the person's `answer`; null otherwise.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/508-supervisor-reads-less

### Call 39

Command:
    cat > /tmp/split508/build_assemble.py <<'PYEOF'
    import sys
    import textwrap
    from pathlib import Path

    folder = Path(sys.argv[1])
    P = Path("/tmp/split508/pieces")
    piece = {p.stem: p.read_text(encoding="utf-8") for p in P.glob("*.txt")}
    s = (P / "_rest.md").read_text(encoding="utf-8")


    def one(text, old, new):
        assert text.count(old) == 1, ("one", old[:80])
        return text.replace(old, new)


    def flow(text):
        """A fragment cut from mid-paragraph, reflowed to 100 columns."""
        return textwrap.fill(" ".join(text.split()), width=100, break_on_hyphens=False,
                             break_long_words=False) + "\n"


    def dedent_from(text, n):
        """Lines indented by `n` (or more) lose `n` spaces; the first line may start mid-line."""
        out = []
        for line in text.split("\n"):
            out.append(line[n:] if line.startswith(" " * n) else line.lstrip(" ") if line.strip() else "")
        return "\n".join(out)


    def put(at, text):
        global s
        assert s.count(at) == 1, ("put", at[:80])
        s = s.replace(at, text + at)


    def rep(old, new):
        global s
        s = one(s, old, new)


    # ------------------------------------------------------------------- pointers in SKILL.md
    P_SEED = ("**Given register ids rather than a change** (one or more `YYYY-MM-DD-N`), read `seed.md` "
              "and follow it in place of Steps 0 and 1: it says what runs before Step 2's question, "
              "and how Step 3 opens the change after its yes.")
    P_RERUN = ("**With `--model fable` among the arguments, or once `start` gives a `restart`, "
               "`upgraded`, `reask` or `fable`,** read `rerun.md`: it says how that run starts, is "
               "shown and is run, from Step 0 to Step 3.")
    P_PATCH = ("**Once `start` gives `patch`,** read `patch-round.md`: it says how the patch round is "
               "shown, asked and run.")
    P_HOLD = ("**Once `start` gives a `hold`, or a `released` that isn't null, or when the person "
              "answers `hold.answer` or `hold.plain`,** read `hold.md`: it says what the hold and its "
              "release mean, and what runs on its answer.")
    P_PARK = ("**Once `start` gives a `parked`, `gate` prints `verdict` `BUSY`, `agent` prints "
              "`parked`, or `verdicts` names `parked` or a `stop` whose `way` is `parked`,** read "
              "`park.md`: it says how a park is waited on, cleared and reported.")
    P_ANSWERS = ("**When the person's answer to a `decide` question needs clarifying, or is or starts "
                 "with `upgrade to Tier 2`, `move R<n> to Verification` or `add a requirement:`, when "
                 "they answer once the reading holds a `decision`, or when `verdicts` names `move`, "
                 "`amend`, `upgrade` or `spec`,** read `answers.md`: it says how each is recorded and "
                 "what runs.")
    P_WORDS = ("**When the person gives words for a change at `stage: build` that answer no question "
               "asked, answers a finding, or says something about the queue (an instruction, its "
               "rank, name or check, or that it is done),** read `words.md`: it says how each is "
               "recorded.")
    SIDE = ("**This skill's side files.** What only some runs need lives in files beside this one, "
            "`${CLAUDE_PLUGIN_ROOT}/skills/build/<file>`, each named below with the condition that "
            "reads it. When a condition holds, `Read` that file whole before the step it names: what "
            "it says is part of this skill, as binding as what is written here. A file read before a "
            "context summary is read again when its condition holds after the summary.")


    def para(text, indent=0):
        return textwrap.fill(text, width=100, initial_indent=" " * indent,
                             subsequent_indent=" " * indent, break_on_hyphens=False,
                             break_long_words=False) + "\n"


    Path("/tmp/split508/pointers.txt").write_text(
        "\n".join([P_SEED, P_RERUN, P_PATCH, P_HOLD, P_PARK, P_ANSWERS, P_WORDS, SIDE]) + "\n",
        encoding="utf-8")

    put("**What the person said about the queue is in the repo", para(SIDE) + "\n")
    rep("ledger (*Words about the queue*, below) with", "ledger (*Words about the queue*, in `words.md`) with")
    put("**Keep the person oriented.**", para(P_WORDS) + "\n")
    rep("""**Keep the person oriented.** `Read` the factory's `prompts/orienting.md`
    (`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`) at this session's first build and again after a
    context summary, when the factory's hook names it, and give the update it describes after every
    turn that did work:""", """**Keep the person oriented.** `Read` the factory's `prompts/orienting.md`
    (`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`) at this session's first build; after a context
    summary the factory's hook prints it, so no `Read` is needed then. Give the update it describes
    after every turn that did work:""")
    rep("""**Given register ids rather than a change**, skip Steps 0 and 1: *A seed — opened and built behind
    the one question*, after Step 1, says what runs before the question.
    """, para(P_SEED))

    put("```bash\nuv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/factory.py config && \\\n"
        "uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/factory.py start <NNN> --for build\n```",
        para(P_RERUN) + "\n")
    rep("the hold's `RELEASED:` line, spending its yes (below).", "the hold's `RELEASED:` line, spending its yes (`hold.md`).")
    rep("""**A change at `stage: test` whose decision stands gets a patch round instead**:
    `patch` (*A patch round*, below), for a READY always,""",
        """**A change at `stage: test` whose decision stands gets a patch round** rather than a `restart`:
    `start` gives `patch`, for a READY always,""")
    put("**If there are\nrefusals, show them and stop.**", P_PATCH + " ")
    put("\n\n**An escalated change", "")  # no-op guard: the restart paragraph moved
    s = s.replace("\n\n**An escalated change", "")
    put("With no refusals, bring the change up to date", para(P_HOLD) + "\n" + para(P_PARK) + "\n")

    # Step 2's two cross-references (R4's pairs)
    rep("Its answers are *The seed's\nanswers*, above.", "Its answers are *The seed's\nanswers*, in `seed.md`.")
    rep("run\nStep 3's hold, and nothing after it but its wait.",
        "run\n`hold.md`'s hold, and nothing after it but its wait.")

    # Step 3's head
    put("With a spec draft, copy it into `spec.md` and advance the change:",
        para("**Before the run's first step**, in this order: after a yes that named Fable, record it "
             "as `rerun.md` says; on the hold's answer, take only the steps `hold.md` gives; for a "
             "seed, open the change as `seed.md` says. With a `restart`, `rerun.md` says what runs in "
             "place of `write-spec` and `stage`; after the yes on a rerun whose `start` gave `reask`, "
             "or a `parked` with `expired` true, `rerun.md` or `park.md` says what runs before step "
             "2.") + "\n")

    # the loop
    put("A\n   finding still open at `stage: test`", "When the person answers one, `words.md` says how it is recorded. ")
    put("   - **`fix`**:",
        "     A gate that prints `verdict` `BUSY`, or an `agent` that prints `parked`, parked the\n"
        "     change: `park.md` says what that means.\n"
        "   - **`parked`**: the change is parked: start no agent and run no gate; `park.md` says the rest.\n\n")
    put("   - **`direct`**:", para(P_ANSWERS, 5) + "\n")
    put("   - **`review`**:",
        "   - **`move`**: the person's answer moves a requirement to the spec's Verification: `answers.md`\n"
        "     says what runs.\n"
        "   - **`amend`**: the person's answer adds a requirement to the spec: `answers.md` says what runs.\n"
        "   - **`upgrade`**: the person's answer makes this Tier 1 change a Tier 2: `answers.md` says what\n"
        "     runs.\n"
        "   - **`spec`**: an upgraded change owes its spec before round `round` builds: `answers.md` says\n"
        "     what runs.\n\n")
    rep("(a paid run, see\n     Step 3)", "(a paid run, see\n     `rerun.md`)")
    put("     The reading that stopped wrote",
        "     A stop whose `way` is `parked` is a park past its deadline: `park.md` says how it is\n"
        "     reported.\n\n")
    (folder / "SKILL.md").write_text(s, encoding="utf-8", newline="\n")

    # ------------------------------------------------------------------- the side files
    seed = piece["seed"]
    seed = one(seed, "follow this section instead of\nSteps 0 and 1, then Step 2's question, then Step 3 from its seed paragraph.",
               "follow this section instead of\nSteps 0 and 1, then Step 2's question, then *Step 3 — open the change*, below.")
    seed3 = one(piece["seed3"], "carry on\nbelow as for a change", "carry on\nwith `SKILL.md`'s Step 3, from its spec draft's `write-spec`, as for a change")
    (folder / "seed.md").write_text(
        "# Build — a seed group\n\n"
        + para("Read when the arguments are one or more register ids (`YYYY-MM-DD-N`) rather than a "
               "change. Its first section takes the place of `SKILL.md`'s Steps 0 and 1; Step 2's "
               "question is `SKILL.md`'s, and its answers for a seed are *The seed's answers*, below; "
               "its last section opens the change at the start of Step 3.")
        + "\n" + seed.rstrip("\n") + "\n\n## Step 3 — open the change\n\n" + seed3.rstrip("\n") + "\n",
        encoding="utf-8", newline="\n")

    patch = piece["patch"]
    (folder / "patch-round.md").write_text(
        "# Build — a patch round\n\n"
        + para("Read when `start` gives `patch` (Step 0): a change at `stage: test` whose decision "
               "stands. It says how the patch round is shown, asked and run.")
        + "\n" + patch.rstrip("\n") + "\n", encoding="utf-8", newline="\n")

    release = piece["release0"]
    release = one(release, "wait for them as\nafter `hold.answer` in Step 3 (`hold <NNN> --wait`).",
                  "wait for them as\nafter `hold.answer`, below (`hold <NNN> --wait`).")
    release = one(release, "then go on as below, and ask `start`'s\nquestion.",
                  "then go on with `SKILL.md`'s Step 0, from `fresh`, and ask `start`'s\nquestion.")
    hold3 = piece["hold3"]
    hold3 = one(hold3, "For a seed, run `open-seed` first, as below.", "For a seed, run `open-seed` first, as `seed.md` says.")
    hold3 = one(hold3, "run `write-spec` and `stage <NNN> design`, as below,", "run `write-spec` and `stage <NNN> design`, as `SKILL.md`'s Step 3 says,")
    (folder / "hold.md").write_text(
        "# Build — a hold and its release\n\n"
        + para("Read when `start` gives a `hold`, or a `released` that isn't null, or when the person "
               "answers `hold.answer` or `hold.plain`. Its Step 0 adds to `SKILL.md`'s *What the "
               "change waits on*; its Step 3 is what runs on the hold's answer.")
        + "\n## Step 0 — the hold\n\n" + flow(piece["hold0"]) + "\n" + release.rstrip("\n") + "\n\n"
        + "## Step 3 — on the hold's answer\n\n" + hold3.rstrip("\n") + "\n",
        encoding="utf-8", newline="\n")

    fable0 = one(piece["fable0"], "run `start` with\nit, here and in a seed's Step S4",
                 "run `start` with\nit, in Step 0 and in a seed's Step S4 (`seed.md`)")
    fable0 = one(fable0, "`fable` records it after the yes (Step 3).", "`fable` records it after the yes (Step 3, below).")
    upgraded0 = one(piece["upgraded0"], "(see `upgrade` in Step 3)", "(see `upgrade` in `answers.md`)")
    restart3 = one(piece["restart3"], "run `restart` in place of both:", "run `restart` in place of `write-spec` and the `stage` moves:")
    (folder / "rerun.md").write_text(
        "# Build — a restart, an upgraded run, a reask and Fable\n\n"
        + para("Read when the arguments hold `--model fable`, or `start` gives a `restart`, "
               "`upgraded`, `reask` or `fable`. Each section adds to the step of `SKILL.md` it names.")
        + "\n## Step 0\n\n" + fable0.rstrip("\n") + "\n\n" + flow(piece["restart0"]) + "\n"
        + flow(upgraded0) + "\n" + flow(piece["reask0"]) + "\n"
        + "## Step 1\n\n" + piece["upgraded1"].rstrip("\n") + "\n\n" + piece["restart1"].rstrip("\n") + "\n\n"
        + "## Step 3\n\n" + piece["fable3"].rstrip("\n") + "\n\n" + flow(piece["written3"]) + "\n"
        + restart3.rstrip("\n") + "\n\n" + piece["reask3"].rstrip("\n") + "\n",
        encoding="utf-8", newline="\n")

    (folder / "park.md").write_text(
        "# Build — a park\n\n"
        + para("Read when `start` gives a `parked`, `gate` prints `verdict` `BUSY`, `agent` prints "
               "`parked`, or `verdicts` names `parked` or a `stop` whose `way` is `parked`. Each "
               "section adds to the step of `SKILL.md` it names.")
        + "\n## Step 0\n\n" + flow(piece["parked0"]) + "\n## Step 3\n\n" + piece["park3"].rstrip("\n") + "\n\n"
        + "### A busy gate, or an agent that parked\n\n" + flow(piece["busy"]) + "\n"
        + "### The `parked` step\n\n" + dedent_from(piece["parked_body"], 3).rstrip("\n") + "\n\n"
        + "### A stop whose `way` is `parked`\n\n" + flow(piece["parked_stop"]),
        encoding="utf-8", newline="\n")

    answers = dedent_from(piece["answers_decide"], 5)
    answers = one(answers, "(as *A clarified text* under *Words for a running change* says)",
                  "(as *A clarified text* in `words.md` says)")
    spec = one(piece["spec"], "Then come\n     back here:", "Then come\n     back to the loop:")
    steps = "".join(dedent_from(piece[k], 3).rstrip("\n") + "\n\n" for k in ("move", "amend", "upgrade"))
    steps += dedent_from(spec, 3).rstrip("\n") + "\n"
    (folder / "answers.md").write_text(
        "# Build — answers that change the run\n\n"
        + para("Read when the person's answer to a `decide` question needs clarifying, or is or starts "
               "with `upgrade to Tier 2`, `move R<n> to Verification` or `add a requirement:`; when "
               "they answer once the reading holds a `decision`; or when `verdicts` names `move`, "
               "`amend`, `upgrade` or `spec`. Each adds to the step of `SKILL.md`'s loop it names.")
        + "\n## Answers to `decide`\n\n" + answers.rstrip("\n") + "\n\n## The steps they lead to\n\n" + steps,
        encoding="utf-8", newline="\n")

    findings = dedent_from(piece["findings"], 3)
    findings = one(findings, "When the person answers\none while", "When the person answers a\nfinding while")
    findings = one(findings, "as *A clarified text* under\n*Words for a running change* says:",
                   "as *A clarified text* under\n*Words for a running change*, above, says:")
    words = piece["words"]
    words = one(words, "### Words for a running change", "## Words for a running change")
    words = one(words, "### Words about the queue", "## Words about the queue")
    words = one(words, "a hold through `hold` (the hold path above)", "a hold through `hold` (`hold.md`)")
    head, queue = words.split("## Words about the queue", 1)
    (folder / "words.md").write_text(
        "# Build — the person's words\n\n"
        + para("Read when the person gives words for a change at `stage: build` that answer no "
               "question asked, answers a finding, or says something about the queue (an instruction, "
               "its rank, name or check, or that it is done).")
        + "\n" + head.rstrip("\n") + "\n\n## A finding's answer\n\n" + findings.rstrip("\n") + "\n\n"
        + "## Words about the queue" + queue.rstrip("\n") + "\n",
        encoding="utf-8", newline="\n")
    print("ok")
    PYEOF
    cd <path-to-clone>/.claude/worktrees/508-supervisor-reads-less && python3 /tmp/split508/build_assemble.py plugins/factory/skills/build && wc -c plugins/factory/skills/build/*.md
Exit: 1
Output:
    Traceback (most recent call last):
      File "/tmp/split508/build_assemble.py", line 99, in <module>
        rep("the hold's `RELEASED:` line, spending its yes (below).", "the hold's `RELEASED:` line, spending its yes (`hold.md`).")
      File "/tmp/split508/build_assemble.py", line 38, in rep
        s = one(s, old, new)
      File "/tmp/split508/build_assemble.py", line 12, in one
        assert text.count(old) == 1, ("one", old[:80])
    AssertionError: ('one', "the hold's `RELEASED:` line, spending its yes (below).")

### Call 40

Command:
    cd /tmp/split508 && python3 - <<'EOF'
    from pathlib import Path
    p = Path("build_assemble.py")
    s = p.read_text()
    s = s.replace('''rep("the hold's `RELEASED:` line, spending its yes (below).", "the hold's `RELEASED:` line, spending its yes (`hold.md`).")''',
     '''rep("spending its yes (below).", "spending its yes (`hold.md`).")''')
    s = s.replace('''put("\\n\\n**An escalated change", "")  # no-op guard: the restart paragraph moved
    s = s.replace("\\n\\n**An escalated change", "")
    ''', "")
    p.write_text(s)
    EOF
    grep -n "escalated change\|spending its yes" build_assemble.py; cd <path-to-clone>/.claude/worktrees/508-supervisor-reads-less && python3 /tmp/split508/build_assemble.py plugins/factory/skills/build && wc -c plugins/factory/skills/build/*.md
Exit: 1
Output:
    99:rep("spending its yes (below).", "spending its yes (`hold.md`).")
    Traceback (most recent call last):
      File "/tmp/split508/build_assemble.py", line 140, in <module>
        (folder / "SKILL.md").write_text(s, encoding="utf-8", newline="\n")
    TypeError: write_text() got an unexpected keyword argument 'newline'

### Call 41

Command:
    git checkout -- plugins/factory/skills/build/SKILL.md 2>/dev/null; git diff --stat plugins/factory/skills/build/SKILL.md; uv run --group dev python /tmp/split508/build_assemble.py plugins/factory/skills/build && wc -c plugins/factory/skills/build/*.md
Exit: 0
Output:
    ok
        6070 plugins/factory/skills/build/answers.md
        6360 plugins/factory/skills/build/hold.md
        2339 plugins/factory/skills/build/park.md
        4907 plugins/factory/skills/build/patch-round.md
        5858 plugins/factory/skills/build/rerun.md
       11203 plugins/factory/skills/build/seed.md
       50565 plugins/factory/skills/build/SKILL.md
        8321 plugins/factory/skills/build/words.md
       95623 total

### Call 42

Command:
    sed -n 80,135p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    or `fable`,** read `rerun.md`: it says how that run starts, is shown and is run, from Step 0 to Step
    3.

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <NNN> --for build
    ```

    Every command about a change runs in its worktree, which `factory.py` finds from the main checkout.
    `config` and `start` give the run's shape from `.sdlc/factory.toml`: the full depth's reviewers
    (`factory.reviewers`, default code, security, test and behaviour, the one that runs the spec's
    end-to-end path) and round limit (`factory.rounds`,
    default 3), the light depth's (`factory.light`, default the code reviewer for 2 rounds, with
    the behaviour reviewer, and the test reviewer for a Tier 2, each when the full depth runs it,
    unless the repo sets `[light] reviewers`, so name `start`'s
    `light.reviewers`, which says this change's), the
    permission mode the agent sessions run in (`mode`, from the base branch's file, default `auto`),
    each role's model at either depth (`models_at`: `factory.models` where the repo sets one, else
    opus for the spec-writer, builder, security reviewer and approver, sonnet for the arbiter and
    the resolver, and for the other reviewers sonnet at either depth), each role's effort at either

### Call 43

Command:
    sed -n 150,225p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    **Once `start` gives a `hold`, or a `released` that isn't null, or when the person answers
    `hold.answer` or `hold.plain`,** read `hold.md`: it says what the hold and its release mean, and
    what runs on its answer.

    **Once `start` gives a `parked`, `gate` prints `verdict` `BUSY`, `agent` prints `parked`, or
    `verdicts` names `parked` or a `stop` whose `way` is `parked`,** read `park.md`: it says how a park
    is waited on, cleared and reported.

    With no refusals, bring the change up to date before any agent reads it:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
    ```

    `fresh` runs `sdlc.py`'s own `base` in the change's worktree, and its `resolve` when the base
    changed what the change's uncommitted work changes, so the spec-writer drafts and the builder
    builds on current code. It is a write before this skill's WAIT, by a named exception to
    confirm-before-writing, as ship's `base` is: it moves only the change's own branch, never stashes,
    merges the base or forces, and prints the command that undoes it. Its `state`: `current`,
    `fast-forwarded`, `rebased` or `resolved`, each with `from`, `head` and `undo`; `held` for a run

### Call 44

Command:
    grep -n "## Step 2\|## Step 3\|## Step 4\|Before the run's first step" plugins/factory/skills/build/SKILL.md; sed -n "$(grep -n '## Step 3' plugins/factory/skills/build/SKILL.md | cut -d: -f1),+60p" plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task build
       ```

       The builder's session is resumed for every later step it takes (a rework, a decision's
       answer, a mend), with its context. **Where every builder report goes** decides what gets
       reviewed, and `factory.py` keeps the rule: `build/round-<R+1>.md`, where `<R>` is the highest
       review round so far, whether the report came from a rework or from the person's answer to a
       decision; only a report from before any review of its round is added to the end of the existing
       file.

       **After every builder report,** snapshot what its build left, `<N>` being that report's
       round, so the next round's reviewers read what the rework changed:

       ```bash
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py snapshot <NNN> --round <N>
       ```
    2. **Ask the script what's next**, after every step from here on: gather the decisions raised so
       far into the ledger, then read the loop's state.

       ```bash

### Call 45

Command:
    sed -n 490,560p plugins/factory/skills/build/SKILL.md; echo .....; sed -n 600,690p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
         `hand`: only `/sdlc:ship NNN` moves it. With a role still to mend beside one already
         mended, the way is `mend`, naming only the role still to mend.

         A stop whose `way` is `parked` is a park past its deadline: `park.md` says how it is
         reported.

         The reading that stopped wrote `runs/stopped.md`: its problems word for word, and the way on
         (`way`: `ship` after a commit, `mend` for evidence the script can't accept or an answer not
         in its shape, `reask` when that mend is used, `hand` when the reask is too, `parked` for a
         park past its deadline, `rerun` otherwise) with its
         sentence, which the board and `/sdlc:status` show the person. Name that sentence in your
         report. Never write, edit or delete `runs/stopped.md` yourself: only a reading that finds the
         cause gone removes it, when the person reruns `/sdlc-factory:build NNN`.

    ## Step 4 — Report it ready to land

    Say `NNN-slug is ready to land (READY|ESCALATE)`, leading with ESCALATE when that is the decision,
    and report: the depth it ran at and why, the rounds it took, each round's gate attempts and their
    verdicts (or that no gate is configured), each round's verdicts by reviewer and
    how many changes the arbiter kept and dropped, the decision and its first reason, its acceptance

### Call 46

Command:
    grep -n "below\|above\|Step 3's\|A patch round\|A seed —\|Words for a running" plugins/factory/skills/build/SKILL.md | grep -v "^3[0-9][0-9]:\|^4[01][0-9]:" ; echo ====; for f in seed patch-round hold rerun park answers words; do echo "--- $f"; grep -n "below\|above\|Step 3's\|in Step\|(Step" plugins/factory/skills/build/$f.md; done
Exit: 0
Output:
    289:limits; the depth rule above; the permission mode; with `[ui]` set, its `serve` and `paths`, since
    444:Every `factory.py agent` call below runs with
    ====
    --- seed
    5:its answers for a seed are *The seed's answers*, below; its last section opens the change at the
    12:Steps 0 and 1, then Step 2's question, then *Step 3 — open the change*, below. Anything else is a
    15:command after `seed` takes the lead alone (`<id>` below). The path makes no worktree, branch,
    --- patch-round
    3:Read when `start` gives `patch` (Step 0): a change at `stage: test` whose decision stands. It says
    68:- `done` or `stop`: record its end, then report it (Step 4):
    --- hold
    45:after `hold.answer`, below (`hold <NNN> --wait`). **With `released.starts` false for any other
    --- rerun
    9:it, in Step 0 and in a seed's Step S4 (`seed.md`) (`start <id> --for build --model fable`):
    17:carries. It writes nothing for it: `fable` records it after the yes (Step 3, below). It refuses, writing
    --- park
    --- answers
    88:  `question` in its upgraded form, and on a yes run Step 3's `write-spec` and stages, only the
    --- words
    71:*Words for a running change*, above, says: the dialog's options preview the ticked line and its

### Call 47

Command:
    git show HEAD:plugins/factory/skills/build/SKILL.md | awk 'length > 100' > /tmp/split508/oldlong.txt; for f in plugins/factory/skills/build/*.md; do awk -v F="$f" 'length > 100 {print F": "NR": "$0}' "$f"; done | grep -v "factory.py\|^.*SKILL.md: [1-4]:" | while IFS= read -r l; do body="${l#*: *: }"; grep -qxF -- "$body" /tmp/split508/oldlong.txt || echo "$l"; done
Exit: 0
Output:
    plugins/factory/skills/build/hold.md: 46: reason,** show each of `released.why`, naming the change, then go on with `SKILL.md`'s Step 0, from `fresh`, and ask `start`'s
    plugins/factory/skills/build/hold.md: 53: the change, and start no agent yet. For a seed, run `open-seed` first, as `seed.md` says. With a spec draft,
    plugins/factory/skills/build/hold.md: 54: run `write-spec` and `stage <NNN> design`, as `SKILL.md`'s Step 3 says, and never `stage <NNN> build`. For a seed
    plugins/factory/skills/build/rerun.md: 17: carries. It writes nothing for it: `fable` records it after the yes (Step 3, below). It refuses, writing
    plugins/factory/skills/build/seed.md: 160: with `SKILL.md`'s Step 3, from its spec draft's `write-spec`, as for a change with a spec draft (Tier 2) or without one (Tier 1), with `open-seed`'s `head`
    plugins/factory/skills/build/SKILL.md: 96: a hold through `hold`, never through the ledger itself. `start`'s `instructions` gives the lines naming
    plugins/factory/skills/build/SKILL.md: 498:    answers one, `words.md` says how it is recorded. A finding still open at `stage: test` is offered by `/sdlc-factory:decide` to a person who wants

### Call 48

Command:
    cd <path-to-clone>/.claude/worktrees/508-supervisor-reads-less/plugins/factory/skills/build && sed -n 44,56p hold.md; sed -n 7,18p rerun.md; sed -n 158,162p seed.md; sed -n 94,97p SKILL.md; sed -n 496,500p SKILL.md
Exit: 0
Output:
    ```

    `start` then shows the run with its builder on Fable at both depths, at the `[effort] fable` effort,
    and gives `fable`: `chosen` true, the `round` its record names, its `roles` and the `preview` its yes
    carries. It writes nothing for it: `fable` records it after the yes (Step 3, below). It refuses, writing
    nothing, under autopilot, for a spec, and when the run's next builder session would be resumed
    is reported, not a stop either. A stop part way is finished by running
    it again, which never runs `new` twice. From here the change is `<NNN>`, `change`'s number: carry on
    with `SKILL.md`'s Step 3, from its spec draft's `write-spec`, as for a change with a spec draft (Tier 2) or without one (Tier 1), with `open-seed`'s `head`
    as every `verdicts`'s `--head`, and with the yes's words, if any, written into the change's
    `decisions.md` now.
    context summary, and before a step on a change or seed, read the open lines of the supervisor
    ledger (*Words about the queue*, in `words.md`) with `instruct --list`, and act on what they say:
    a hold through `hold`, never through the ledger itself. `start`'s `instructions` gives the lines naming
    the change it reads.
       nothing. Tell the person each id the first time a reading lists it, naming the change, who
       raised it and its words, without stopping the run or asking a question. When the person
       answers one, `words.md` says how it is recorded. A finding still open at `stage: test` is offered by `/sdlc-factory:decide` to a person who wants
       to answer it first, and otherwise listed at the landing, whose yes records it seen. It never
       holds the change in Needs you.

### Call 49

Command:
    cd <path-to-clone>/.claude/worktrees/508-supervisor-reads-less && cat > /tmp/split508/reflow.py <<'EOF'
    """Reflow the paragraph holding a given line (by its start) to 100 columns, keeping its indent.
    A paragraph is a run of non-blank lines outside a code fence."""
    import sys
    import textwrap
    from pathlib import Path

    path, needle = Path(sys.argv[1]), sys.argv[2]
    lines = path.read_text(encoding="utf-8").split("\n")
    hits = [i for i, l in enumerate(lines) if needle in l]
    assert len(hits) == 1, hits
    i = hits[0]
    start = i
    while start > 0 and lines[start - 1].strip() and not lines[start - 1].lstrip().startswith(("```", "- ")) and not lines[start].lstrip().startswith("- "):
        start -= 1
    end = i
    while end + 1 < len(lines) and lines[end + 1].strip() and not lines[end + 1].lstrip().startswith(("```", "- ")):
        end += 1
    first = lines[start]
    indent = len(first) - len(first.lstrip())
    rest = indent + 2 if first.lstrip().startswith("- ") else indent
    text = " ".join(" ".join(lines[start:end + 1]).split())
    new = textwrap.fill(text, width=100, initial_indent=" " * indent, subsequent_indent=" " * rest,
                        break_on_hyphens=False, break_long_words=False).split("\n")
    lines[start:end + 1] = new
    path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(start + 1, end + 1, "->", len(new))
    EOF
    B=plugins/factory/skills/build; uv run --group dev python /tmp/split508/reflow.py $B/hold.md "from \`fresh\`, and ask" && uv run --group dev python /tmp/split508/reflow.py $B/hold.md "For a seed asked with" && uv run --group dev python /tmp/split508/reflow.py $B/rerun.md "writing nothing, under autopilot" && uv run --group dev python /tmp/split508/reflow.py $B/seed.md "(Tier 2) or without one" && uv run --group dev python /tmp/split508/reflow.py $B/SKILL.md "offered by \`/sdlc-factory:decide\`"
Exit: 0
Output:
    35 48 -> 14
    52 57 -> 6
    15 23 -> 9
    147 162 -> 16
    494 500 -> 7

### Call 50

Command:
    cd <path-to-clone>/.claude/worktrees/508-supervisor-reads-less/plugins/factory/skills/build && cat park.md; echo =====; cat rerun.md
Exit: 0
Output:
    command line, only their id.

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py restart <NNN> --words <R1>
    ```

    Then go to step 2: `verdicts` names `build` at round `<R>`.

    **On a rerun whose `start` gave `reask`,** the yes approved
    asking each of its `roles` afresh: after the yes and before step 2, run one for each role, in the
    background, all together, then go to step 2 once each has exited:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task reask --role <a role in reask>
    ```

    Each is a fresh session of that role, told its own task for the round and what the script found
    in its last reply, and its reply is written over the old one. It refuses, running nothing, a role
    `verdicts` no longer names; a refusal or a `problem` is reported, and step 2 reads the run as it
    stands. Never run a reask `start` didn't show.

### Call 51

Command:
    cd <path-to-clone>/.claude/worktrees/508-supervisor-reads-less && cat > /tmp/split508/tidy.py <<'EOF'
    import sys
    from pathlib import Path
    for p in sys.argv[1:]:
        path = Path(p)
        text = path.read_text(encoding="utf-8")
        new = "\n".join(l.rstrip() for l in text.split("\n"))
        if new != text:
            path.write_text(new, encoding="utf-8", newline="\n")
            print("tidied", p)
    EOF
    B=plugins/factory/skills/build; uv run --group dev python /tmp/split508/tidy.py $B/*.md && uv run --group dev python /tmp/split508/reflow.py $B/park.md "**On a rerun whose" && uv run --group dev python /tmp/split508/reflow.py $B/rerun.md "**On a rerun whose \`start\` gave \`reask\`,**"
Exit: 0
Output:
    tidied plugins/factory/skills/build/park.md
    tidied plugins/factory/skills/build/rerun.md
    tidied plugins/factory/skills/build/words.md
    15 17 -> 3
    88 90 -> 3

### Call 52

Command:
    B=plugins/factory/skills/build && uv run --group dev python - <<'EOF'
    from pathlib import Path
    B = Path("plugins/factory/skills/build")
    def one(name, old, new):
        p = B / name
        t = p.read_text(encoding="utf-8")
        assert t.count(old) == 1, (name, old)
        p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    one("rerun.md", "On a run stopped at `stage: build` whose reading names a stop with `way` `reask`, it also gives\n",
        "On a run stopped at `stage: build` whose reading names a stop with `way` `reask`, `start` also gives\n")
    for name in ("park.md", "rerun.md"):
        one(name, "Each section adds to the step of\n`SKILL.md` it names." if name == "park.md" else "Each section adds to the step of `SKILL.md` it names.",
            ("Each section adds to the step of\n`SKILL.md` it names; its step 2 is the loop's, in `SKILL.md`'s Step 3." if name == "park.md"
             else "Each section adds to the step of `SKILL.md` it names;\nits step 2 is the loop's, in `SKILL.md`'s Step 3."))
    EOF
    uv run --group dev python /tmp/split508/reflow.py $B/rerun.md "On a run stopped at" ; uv run --group dev python /tmp/split508/reflow.py $B/rerun.md "Read when the arguments hold"; uv run --group dev python /tmp/split508/reflow.py $B/park.md "Read when \`start\` gives a \`parked\`"; cat $B/answers.md | head -60
Exit: 0
Output:
    names `move`. Only the person's answer moves a requirement, never an agent's question or your
    reading of it, and you never edit `spec.md` yourself.

    **An answer that adds a requirement.** When the person chooses, or types, that a Tier 2 spec
    gains a requirement (a builder offers it as `add a requirement: <the requirement>`, for a
    direction no numbered requirement covers), write their answer starting with exactly those
    words, `→ decided: add a requirement: <the requirement, in their words or the option's>`, and
    run no `decided` yet: the next `verdicts` names `amend`. Only the person's answer adds a
    requirement, never an agent's question or your reading of it.

    ## The steps they lead to

    - **`move`**: the person's answer to `moving`'s `decision` moves its `requirement` to the
      spec's Verification. The script makes one fixed edit to `spec.md`: the requirement's text
      becomes `Moved to Verification by D<k>`, its number kept, and its words go to the end of
      `## Verification`. It commits nothing, and a rerun finds nothing left to move. Then the
      builder carries on with the answer. A refusal from either is a stop for the change, reported.

      ```bash
      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>

### Call 53

Command:
    for f in plugins/factory/skills/build/*.md; do awk -v F="$f" '/^ *```/{c=!c; next} !c { n=gsub(/`/,"`"); if (n%2) print F": "NR": "$0 }' "$f"; done > /tmp/split508/odd_new.txt; git show HEAD:plugins/factory/skills/build/SKILL.md | awk '/^ *```/{c=!c; next} !c { n=gsub(/`/,"`"); if (n%2) print $0 }' > /tmp/split508/odd_old.txt; while IFS= read -r l; do body="${l#*: *: }"; grep -qxF -- "$body" /tmp/split508/odd_old.txt || echo "$l"; done < /tmp/split508/odd_new.txt
Exit: 0
Output:
    plugins/factory/skills/build/answers.md: 3: Read when the person's answer to a `decide` question needs clarifying, or is or starts with `upgrade
    plugins/factory/skills/build/answers.md: 4: to Tier 2`, `move R<n> to Verification` or `add a requirement:`; when they answer once the reading
    plugins/factory/skills/build/answers.md: 38: requirement the factory can't check goes to Verification (a builder offers it as `move R<n>
    plugins/factory/skills/build/answers.md: 40: R<n> to Verification: <their words, if any>`, and run no `decided` yet: the next `verdicts`
    plugins/factory/skills/build/hold.md: 11: `answer`, the hold's answer, which approves the run (`yes, build once 288 land`, or `yes, draft the
    plugins/factory/skills/build/hold.md: 12: spec once 288 land` for a seed held with no spec); `plain`, the hold that approves nothing and asks
    plugins/factory/skills/build/hold.md: 39: builds on a spec the person hasn't read. With `build`, say `NNN-slug: <the changes> landed; starting
    plugins/factory/skills/build/hold.md: 40: the run the hold approved`, show the change and the run as Step 1 does, and go to Step 3 as after a
    plugins/factory/skills/build/hold.md: 43: and its yes still stands (no `released.voided`). Ask no question; report `NNN-slug: still held until
    plugins/factory/skills/build/hold.md: 45: --wait`). **With `released.starts` false for any other reason,** show each of `released.why`, naming
    plugins/factory/skills/build/hold.md: 54: draft, run `write-spec` and `stage <NNN> design`, as `SKILL.md`'s Step 3 says, and never `stage
    plugins/factory/skills/build/hold.md: 55: <NNN> build`. For a seed asked with `hold_only`, run `open-seed` and `hold` only, with no
    plugins/factory/skills/build/rerun.md: 72: only the moves still owed: no `write-spec`, `stage design` only while the change is at `stage:
    plugins/factory/skills/build/rerun.md: 73: plan`, then `stage build`.
    plugins/factory/skills/build/SKILL.md: 388: `hold.md`'s hold, and nothing after it but its wait. `hold.plain` (`hold until 288 land, then ask

### Call 54

Command:
    uv run --group dev pytest -q -x -n 1 tests/test_skills.py 2>&1 | tail -5; uv run --group dev pytest -q -n 1 tests/test_skills.py tests/test_factory_docs.py tests/test_factory_loop.py tests/test_factory_seed.py tests/test_holding.py tests/test_land.py tests/test_factory_decisions.py tests/test_surface.py tests/test_feature_map.py tests/test_retro.py tests/test_supervisor.py tests/test_prompts.py tests/test_autopilot.py tests/test_modules.py 2>&1 | grep -E "^FAILED|passed|failed" | head -40
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_build_skill_runs_the_patch_round - Inde...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!! xdist.dsession.Interrupted: stopping after 1 failures !!!!!!!!!!!!!
    1 failed, 509 passed in 3.04s
    Command did not complete within its 420s timeout and was moved to the background (ID: bhhku0p3w). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-508-supervisor-reads-less/f1a28b

### Call 55

Command:
    cat > /tmp/split508/land_split.py <<'PYEOF'
    import sys
    import textwrap
    from pathlib import Path

    folder = Path(sys.argv[1])
    s = (folder / "SKILL.md").read_text(encoding="utf-8")


    def cut(start, end):
        global s
        assert s.count(start) == 1, ("start", start[:70])
        assert s.count(end) == 1, ("end", end[:70])
        i, j = s.index(start), s.index(end)
        assert i < j
        piece = s[i:j]
        s = s[:i] + s[j:]
        return piece


    def put(at, text):
        global s
        assert s.count(at) == 1, ("put", at[:70])
        s = s.replace(at, text + at)


    def rep(old, new):
        global s
        assert s.count(old) == 1, ("rep", old[:70])
        s = s.replace(old, new)


    def one(text, old, new):
        assert text.count(old) == 1, ("one", old[:70])
        return text.replace(old, new)


    def para(text):
        return textwrap.fill(text, width=100, break_on_hyphens=False, break_long_words=False) + "\n"


    cases1 = cut("**Then each change's skills' cases, before the question,**",
                 "**With `clear` true, the WAIT approves itself.**")
    cases3 = cut("- for a change with skills' cases in scope, or a host's scope `unread`,",
                 "Each can take minutes: run it with the Bash tool's")
    stops = cut("**It stops at the first of these**", "**When the harness says the loop has exited**")
    resuming = cut("### Resuming", "## Step 4 — Report and stop")

    SIDE = ("**This skill's side files.** What only some runs need lives in files beside this one, "
            "`${CLAUDE_PLUGIN_ROOT}/skills/land/<file>`, each named below with the condition that "
            "reads it. When a condition holds, `Read` that file whole before the step it names: what "
            "it says is part of this skill, as binding as what is written here. A file read before a "
            "context summary is read again when its condition holds after the summary.")
    P_CASES = ("**When a change in the batch has `cases` with a `scope` or an `unread`,** read "
               "`cases.md` before the question: it says how its cases run before the question, and "
               "again before the train begins.")
    P_RESUME = ("**When Step 0's `train` says `under_way`, the loop's exit JSON has `stopped`, or a "
                "context summary has happened,** read `resume.md`: it says where the loop stops, and "
                "how a rerun resumes the train.")
    Path("/tmp/split508/land_pointers.txt").write_text(f"{P_CASES}\n{P_RESUME}\n{SIDE}\n", encoding="utf-8")

    put("## Step 0 — The batch", para(SIDE) + "\n")
    rep("and resume it (Step 3,\n*Resuming*);", "and resume it\n(`resume.md`);")
    rep("""(`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`): `Read` it at this session's first landing and
    again after a context summary.""", """(`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`): `Read` it at this session's first landing; after a
    context summary the factory's hook prints it, so no `Read` is needed then.""")
    put("**With `clear` true, the WAIT approves itself.**", para(P_CASES) + "\n")
    put("Each can take minutes: run it with the Bash tool's",
        "- for a change whose skills' cases are in scope, or a host's scope `unread`, and still not\n"
        "  `noted`, the run `cases.md` names.\n\n")
    put("**When the harness says the loop has exited**", para(P_RESUME) + "\n")
    (folder / "SKILL.md").write_text(s, encoding="utf-8", newline="\n")

    stops = one(stops, "**It stops at the first of these**, exits,", "**The loop stops at the first of these**, exits,")
    resuming = one(resuming, "### Resuming\n", "## Resuming\n")
    resuming = one(resuming, "Then `train --run` with `run_in_background`, as above.",
                   "Then `train --run` with `run_in_background`, as `SKILL.md`'s Step 3 says.")
    resuming = one(resuming, "run `factory.py accept <NNN>` (or `cases\n  <NNN>`) as above,",
                   "run `factory.py accept <NNN>` (or `cases\n  <NNN>`) as `SKILL.md`'s Step 3 and `cases.md` say,")
    resuming = one(resuming, "**After a context summary, and before answering \"what's next\",**",
                   "## After a context summary\n\n**After a context summary, and before answering \"what's next\",**")
    (folder / "resume.md").write_text(
        "# Land — where the loop stops, and resuming the train\n\n"
        + para("Read when Step 0's `train` says `under_way`, the loop's exit JSON has `stopped`, or a "
               "context summary has happened. Its sections add to `SKILL.md`'s Step 3.")
        + "\n## Where the loop stops\n\n" + stops.rstrip("\n") + "\n\n" + resuming.rstrip("\n") + "\n",
        encoding="utf-8", newline="\n")
    (folder / "cases.md").write_text(
        "# Land — the skills' cases\n\n"
        + para("Read when a change in the batch has `cases` with a `scope` or an `unread`. Its Step 1 "
               "runs before Step 2's question; its Step 3 adds to `SKILL.md`'s *First, what the yes "
               "approved running*.")
        + "\n## Step 1\n\n" + cases1.rstrip("\n") + "\n\n## Step 3\n\n"
        + textwrap.dedent(cases3).rstrip("\n") + "\n",
        encoding="utf-8", newline="\n")
    print("ok")
    PYEOF
    cd <path-to-clone>/.claude/worktrees/508-supervisor-reads-less && uv run --group dev python /tmp/split508/land_split.py plugins/factory/skills/land && uv run --group dev python /tmp/split508/tidy.py plugins/factory/skills/land/*.md; wc -c plugins/factory/skills/land/*.md; cat plugins/factory/skills/land/cases.md
Exit: 0
Output:
    its rerun too), one the sandbox spoiled, or a skipped run is no stop here but a signal the question
    shows. A run takes minutes, so run it with the Bash tool's `run_in_background` and read its JSON
    when it exits, before the next step. When the person declines that prompt, record the decline in
    these words, never theirs, behind its own prompt:
    `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases
    <NNN> --skip "declined at landing"`. A change already `noted` is shown as it stands: the cases never
    run twice, each run being paid. Then run `land-check <NNN…>` again over the batch, so its signals,
    `shown` and question carry each result: under a change's cases, each that failed with its graders
    and where its traces are, each that hit the environment, an inconclusive host run, a host scope
    that didn't read (its cap unknown), and a skip with why; and the question,
    `its failed, inconclusive or skipped skills' cases approved as shown`, whose yes approves them as `/sdlc:ship`'s
    `wrong` answers one.

    ## Step 3

    - for a change with skills' cases in scope, or a host's scope `unread`, whose `cases` still
      isn't `noted` (Step 1 runs them;
      this catches one that didn't), `sdlc.py run-cases <NNN>` under its own cap, which writes the
      `Skill evals:` line ship reads (a skipped run says why, and is no stop):
      `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`

### Call 56

Command:
    sleep 1; tail -5 /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-508-supervisor-reads-less/f1a28b97-3a29-4a32-9b4c-26da7c510b9c/tasks/bhhku0p3w.output
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_build_skill_runs_the_patch_round - Inde...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!! xdist.dsession.Interrupted: stopping after 1 failures !!!!!!!!!!!!!
    1 failed, 509 passed in 3.04s

### Call 57

Command:
    git diff plugins/factory/skills/land/SKILL.md | head -150
Exit: 0
Output:
    -  Step 4, without the loop:
    -
    -  ```bash
    -  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --stop
    -  ```
    -
    -- `reask`: a landing reply from each role in the reading's `verdict`'s `reask` still won't read
    -  after its one mend. Show the stop's reason, then ask the person with `AskUserQuestion`, `header`
    -  the skill's name, three answers in this order: `ask it afresh` (one fresh session of each role,
    -  a paid run), `leave <NNN> out` and `stop the train`. Nothing is written before the answer, and
    -  dismissed or empty runs nothing. Then run only the chosen one: `ask it afresh`, once for each
    -  role, in the background, all together, behind the harness's prompt (a paid run, so no rule
    -  grants it):
    -  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task land-reask --role <a role in reask>`;
    -  `leave <NNN> out`, the `train --eject <NNN>` above; `stop the train`, the `train --stop` above,
    -  then Step 4 without the loop. A reply that still won't read after its reask stops the landing
    -  round, and the loop leaves the change out, naming `/sdlc:ship` as the way to land it.
    -- `accept` (checks not cleared: show the person the stop's reason, which names each command), or
    -  a `commit` whose `before` names `accept` or `cases`: run `factory.py accept <NNN>` (or `cases
    -  <NNN>`) as above, behind the harness's prompt; the cases never run again once run, since each

### Call 58

Command:
    for i in $(seq 60); do grep -q " in [0-9.]*s" /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-508-supervisor-reads-less/f1a28b97-3a29-4a32-9b4c-26da7c510b9c/tasks/bhhku0p3w.output && grep -c "" /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-508-supervisor-reads-less/f1a28b97-3a29-4a32-9b4c-26da7c510b9c/tasks/bhhku0p3w.output | grep -qv "^5$" && break; sleep 5; done; grep -E "^FAILED|passed|failed" /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-508-supervisor-reads-less/f1a28b97-3a29-4a32-9b4c-26da7c510b9c/tasks/bhhku0p3w.output | tail -40
Exit: 0
Output:
    FAILED tests/test_skills.py::test_the_build_skill_runs_the_patch_round - Inde...
    1 failed, 509 passed in 3.04s
    FAILED tests/test_skills.py::test_the_build_skill_runs_the_patch_round - Inde...
    FAILED tests/test_factory_docs.py::test_the_build_skill_writes_directions_as_the_persons_line
    FAILED tests/test_factory_docs.py::test_the_build_skill_tells_directions_through_the_script
    FAILED tests/test_factory_docs.py::test_the_build_skill_names_the_amend_step
    FAILED tests/test_factory_seed.py::test_build_skill_opens_a_seed_behind_its_one_wait
    FAILED tests/test_factory_seed.py::test_build_skill_opens_a_group_and_reports_its_setup
    FAILED tests/test_factory_seed.py::test_build_and_intent_write_the_after_wait
    FAILED tests/test_holding.py::test_the_build_skill_starts_a_released_hold_without_asking
    FAILED tests/test_holding.py::test_the_build_skill_waits_out_a_hold_in_the_open
    FAILED tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play
    10 failed, 2389 passed in 681.76s (0:11:21)

### Call 59

Command:
    grep -n "def test_the_build_skill_runs_the_patch_round" -A40 tests/test_skills.py | head -50
Exit: 0
Output:
    2111-
    2112-
    2113-def test_land_reports_an_ungated_landing() -> None:
    2114-    """217 R8: Step 3 names the loop's `ungated` key, and Step 4 reports it, in the script's
    2115-    words, beside how many times the tip was gated."""
    2116-    land = frontmatter.load(BY_ID["sdlc-factory:land"]).content
    2117-    step3 = " ".join(land.split("## Step 3")[1].split("## Step 4")[0].split())
    2118-    step4 = " ".join(land.split("## Step 4")[1].split("## Out of scope")[0].split())
    2119-    assert "`gates`, `ungated`" in step3, "the loop's JSON keys"
    2120-    assert "`ungated`" in step4 and "how many times the tip was gated" in step4, step4
    2121-
    2122-
    2123-def test_the_build_session_brings_the_persons_decisions_to_them() -> None:
    2124-    """Agents can't talk to the person; the build session can. A blocking decision stops the loop
    2125-    (`next: decide`) and is asked, never answered by the session itself; ship and the approver read
    2126-    the ledger."""
    2127-    build = frontmatter.load(BY_ID["sdlc-factory:build"])
    2128-    assert "AskUserQuestion" in build["allowed-tools"] and "Edit" in build["allowed-tools"]
    2129-    assert "**`decide`**" in build.content and "decisions.md" in build.content
    2130-    assert "Never answer a decision yourself" in build.content

### Call 60

Command:
    sed -n 300,320p tests/test_factory_docs.py; sed -n 340,470p tests/test_factory_docs.py
Exit: 0
Output:
        never by `Edit` on decisions.md; a finding is reported once, without a stop, and answered by
        `tell --to <D>`."""
        text = _joined(BUILD_SKILL)
        words = text.split("### Words for a running change", 1)[1].split("## Step 4", 1)[0]
        assert "runs/tell.md" in words and f"{SCRIPT} tell <NNN> --to direction" in words
        assert "Never `Edit` `decisions.md` for a direction" in words
        assert "with `Edit` at the end" not in words
        assert "**Findings.**" in text and "the first time a reading lists it" in text
        assert "without stopping the run" in text and f"{SCRIPT} tell <NNN> --to <D>" in text


    def test_the_build_skill_names_the_amend_step() -> None:
        """378 R15, R16: the `amend` step runs `amend`, then `decided`; an answer that adds a
        requirement starts with exactly `add a requirement:`; `amend` is a step of the loop."""
        text = _joined(BUILD_SKILL)
        assert "- **`amend`**:" in text
        assert f"{SCRIPT} amend <NNN> && {SCRIPT} agent <NNN> --task decided --decision <D>" in text
        assert "`→ decided: add a requirement:" in text
        assert factory.AMEND_ANSWER_RE.match("add a requirement: it lists drafts")
        assert "amend" in factory.STEPS

### Call 61

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_docs.py")
    s = p.read_text(encoding="utf-8")
    def one(old, new):
        global s
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)
    one('''    skill = (ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        assert "- [x] R<n> (person, direction): <their words>" in skill
        assert "factory.py agent <NNN> --task direct\\n" in skill
        assert "### Words for a running change" in skill and "/sdlc-factory:decide" in skill
    ''', '''    skill = _skill_text(BUILD_SKILL)
        assert "- [x] R<n> (person, direction): <their words>" in skill
        assert "factory.py agent <NNN> --task direct\\n" in skill
        # 508: the section is `words.md`'s, a side file whose sections are `## `.
        words = (BUILD_SKILL.parent / "words.md").read_text(encoding="utf-8")
        assert "\\n## Words for a running change\\n" in words and "/sdlc-factory:decide" in skill
    ''')
    one('''def _joined(path: Path) -> str:
        """A file's text with its lines joined and its spaces squeezed, so a rewrap reads alike."""
        return " ".join(path.read_text(encoding="utf-8").split())
    ''', '''def _joined(path: Path) -> str:
        """A file's text with its lines joined and its spaces squeezed, so a rewrap reads alike."""
        return " ".join(path.read_text(encoding="utf-8").split())


    def _skill_text(skill: Path) -> str:
        """A skill as it runs (508): its `SKILL.md` and every file beside it, as
        `tests/test_skills.py`'s `_skill_text()` joins them."""
        side = sorted(p for p in skill.parent.glob("*.md") if p.name != "SKILL.md")
        return "\\n".join(p.read_text(encoding="utf-8") for p in [skill, *side])
    ''')
    one('''    text = _joined(BUILD_SKILL)
        words = text.split("### Words for a running change", 1)[1].split("## Step 4", 1)[0]
    ''', '''    text = " ".join(_skill_text(BUILD_SKILL).split())
        words = _joined(BUILD_SKILL.parent / "words.md").split("## Words for a running change", 1)[1]
    ''')
    one('''    requirement starts with exactly `add a requirement:`; `amend` is a step of the loop."""
        text = _joined(BUILD_SKILL)
    ''', '''    requirement starts with exactly `add a requirement:`; `amend` is a step of the loop."""
        text = " ".join(_skill_text(BUILD_SKILL).split())
    ''')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_factory_docs.py tests/test_skills.py::test_the_build_skill_runs_the_patch_round 2>&1 | tail -3
Exit: 0
Output:
    .....................................                                    [100%]
    37 passed in 3.03s

### Call 62

Command:
    sed -n 1385,1400p tests/test_factory_seed.py; grep -n "SKILL\b\|SKILL\.read\|SKILL)" tests/test_factory_seed.py | head -20
Exit: 0
Output:
    # ---------------------------------------------------------------- R14, R16: the skill and docs


    SKILL = ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md"
    RUN = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py'


    def _bash_commands(text: str) -> list[tuple[int, str]]:
        """Each line of each ```bash block, with its offset in `text`."""
        found, at, inside = [], 0, False
        for line in text.splitlines(keepends=True):
            if line.strip().startswith("```"):
                inside = line.strip() == "```bash" if not inside else False
            elif inside:
                found.append((at, line.strip()))
    1389:SKILL = ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md"
    1409:    text = SKILL.read_text(encoding="utf-8")
    1431:    text = SKILL.read_text(encoding="utf-8")
    1719:    build = " ".join(SKILL.read_text(encoding="utf-8").split())
    1730:    intent = " ".join((ROOT / "skills" / "intent" / "SKILL.md").read_text(encoding="utf-8").split())

### Call 63

Command:
    sed -n 1400,1470p tests/test_factory_seed.py; sed -n 1712,1740p tests/test_factory_seed.py
Exit: 0
Output:
        for words in (
            "`depends_on:` (`seed`'s `depends_on`, as given",
            "A Tier 2 that waits skips S3.",
            "go straight to S4",
            "`draft the spec now` (offered when `hold_only`): run S3, then S4 again",
            "run `open-seed` and `hold` only, with no `write-spec` and no `stage`",
            "for a Tier 2 with a spec draft also send the spec-writer",
            "With `hold_only` there is no spec draft to revise",
        ):
            assert words in build, words
        intent = " ".join((ROOT / "skills" / "intent" / "SKILL.md").read_text(encoding="utf-8").split())
        for words in (
            "sdlc.py status --json", "`next_up.seeds`", "`depends_on`", "`depends_on:` line",
            "It covers ideas and bugs only", "`[nit]` has no standing there, and is taken as before",
            "an id the register has no entry for at all",
        ):  # fmt: skip
            assert words in intent, words


    # ---------------------------------------------------------------- 371: the nits offered on a path

### Call 64

Command:
    grep -n "worktree_setup\|setup command" plugins/factory/skills/build/seed.md plugins/factory/skills/build/SKILL.md | head; grep -n "^## " plugins/factory/skills/build/seed.md
Exit: 0
Output:
    plugins/factory/skills/build/seed.md:98:the repo's setup command when it has one, which the yes then runs), `hold_only` (true for a
    plugins/factory/skills/build/seed.md:103:drafts it showed with the ids, the setup command and the design notes: `open-seed` refuses when any
    plugins/factory/skills/build/seed.md:144:The repo's setup command it may run can take minutes, so run it with `run_in_background` and read
    plugins/factory/skills/build/seed.md:147:It refuses, running nothing, when a draft, the group or the setup command changed after `start`
    plugins/factory/skills/build/seed.md:150:`commands.worktree_setup` when the question named it, once, from the main checkout, as
    plugins/factory/skills/build/SKILL.md:318:setup command a seed's yes runs), an `Also, typed:` line naming the answers in `typed`, then the
    plugins/factory/skills/build/SKILL.md:344:`worktree_setup` command that runs on it, and a Tier 2's spec, then names the same run; its
    8:## A seed — opened and built behind the one question
    136:## Step 3 — open the change

### Call 65

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    s = p.read_text(encoding="utf-8")
    def one(old, new, count=1):
        global s
        assert s.count(old) == count, (old[:60], s.count(old))
        s = s.replace(old, new)
    one('''SKILL = ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md"
    RUN = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py'
    ''', '''SKILL = ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md"
    RUN = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py'


    def _as_run() -> str:
        """The build skill as a seed's run reads it (508): `seed.md` holds the seed path, its part
        before `## Step 3` read in place of Steps 0 and 1, before the WAIT, and its Step 3 read at the
        head of `SKILL.md`'s Step 3, after it; spliced back where the text stood."""
        text = SKILL.read_text(encoding="utf-8")
        seed = (SKILL.parent / "seed.md").read_text(encoding="utf-8")
        before, after = seed.split("\\n## Step 3", 1)
        wait, run = "## Step 2 — WAIT", "## Step 3 — Run it\\n"
        assert text.count(wait) == 1 and text.count(run) == 1
        text = text.replace(wait, before + "\\n" + wait)
        return text.replace(run, run + "\\n## Step 3" + after + "\\n")
    ''')
    one('''    one WAIT heading and `open-seed` only after it, with a rule for each."""
        text = SKILL.read_text(encoding="utf-8")''', '''    one WAIT heading and `open-seed` only after it, with a rule for each."""
        text = _as_run()''')
    one('''    `worktree_setup` only after its WAIT, where `open-seed` reports it."""
        text = SKILL.read_text(encoding="utf-8")''', '''    `worktree_setup` only after its WAIT, where `open-seed` reports it."""
        text = _as_run()''')
    one('''    build = " ".join(SKILL.read_text(encoding="utf-8").split())
        for words in (
            "`depends_on:` (`seed`'s `depends_on`, as given",''', '''    build = " ".join(_as_run().split())
        for words in (
            "`depends_on:` (`seed`'s `depends_on`, as given",''')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "build_skill or after_wait" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E           AssertionError: run `open-seed` and `hold` only, with no `write-spec` and no `stage`
    E           assert 'run `open-seed` and `hold` only, with no `write-spec` and no `stage`' in "--- name: build description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier... runs in its own. - Editin
    1 failed, 3 passed, 87 deselected in 1.87s

### Call 66

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    s = p.read_text(encoding="utf-8")
    old = '''def _as_run() -> str:
        """The build skill as a seed's run reads it (508): `seed.md` holds the seed path, its part
        before `## Step 3` read in place of Steps 0 and 1, before the WAIT, and its Step 3 read at the
        head of `SKILL.md`'s Step 3, after it; spliced back where the text stood."""
        text = SKILL.read_text(encoding="utf-8")
        seed = (SKILL.parent / "seed.md").read_text(encoding="utf-8")
        before, after = seed.split("\\n## Step 3", 1)
        wait, run = "## Step 2 — WAIT", "## Step 3 — Run it\\n"
        assert text.count(wait) == 1 and text.count(run) == 1
        text = text.replace(wait, before + "\\n" + wait)
        return text.replace(run, run + "\\n## Step 3" + after + "\\n")
    '''
    new = '''def _as_run() -> str:
        """The build skill as a seed's run reads it (508): `seed.md` holds the seed path and `hold.md`
        the hold, each one's part before `## Step 3` read before the WAIT (in place of Steps 0 and 1,
        or within Step 0), and its Step 3 read at the head of `SKILL.md`'s Step 3, after it; spliced
        back where the text stood, the hold's Step 3 before the seed's."""
        text = SKILL.read_text(encoding="utf-8")
        wait, run = "## Step 2 — WAIT", "## Step 3 — Run it\\n"
        assert text.count(wait) == 1 and text.count(run) == 1
        for name in ("seed.md", "hold.md"):
            before, after = (SKILL.parent / name).read_text(encoding="utf-8").split("\\n## Step 3", 1)
            text = text.replace(wait, before + "\\n" + wait)
            text = text.replace(run, run + "\\n## Step 3" + after + "\\n")
        return text
    '''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "build_skill or after_wait" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    4 passed, 87 deselected in 9.83s

### Call 67

Command:
    grep -n "def test_the_build_skill_starts_a_released_hold_without_asking\|def test_the_build_skill_waits_out_a_hold_in_the_open\|^def _flat\|^PLUGIN" tests/test_holding.py; sed -n 1020,1050p tests/test_holding.py; sed -n 1300,1340p tests/test_holding.py; sed -n 1500,1530p tests/test_holding.py
Exit: 0
Output:
        assert "only while this session stays open" in skill
        assert "`released.voided`" in skill and "a no leaves nothing approved" in skill, "303 D5"
        readme = _flat("plugins/factory/README.md")
        assert "`released.voided`" in readme and "or start did before a stop's question" in readme


    def test_an_approving_hold_on_fable_releases_its_run(tmp_path, capsys, as_the_person) -> None:
        """454 R12: the digest a hold approves holds each role's effort and the builder's Fable, so a
        hold whose question showed Fable (`start --model fable`) is refused until the person's `fable`
        records it, then taken, and once its wait closes it starts its run on Fable with no question.
        """
        root = _host(tmp_path)
        _open(root, "288-open-one")
        tree = _open(root, "008-reopen-drafts", "design", 2, depends="[288]")
        code, out = _run(capsys, factory.cmd_start, tree, "008", "build", "fable")
        assert code == 0 and out["models_at"]["full"]["builder"] == "fable", out
        run = out["hold"]["run"]
        fields = factory._run_fields(tree, 2, tree / ".sdlc" / "work" / "008-reopen-drafts", True)
        assert fields["fable"] == {"chosen": True, "round": 1, "roles": ["builder"]}
        assert fields["efforts_at"]["full"]["builder"] == "high"

### Call 68

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_holding.py")
    s = p.read_text(encoding="utf-8")
    old = '''def _flat(rel: str) -> str:
        return " ".join((PLUGIN / rel).read_text(encoding="utf-8").split())
    '''
    new = '''def _flat(rel: str) -> str:
        return " ".join((PLUGIN / rel).read_text(encoding="utf-8").split())


    def _flat_skill(rel: str) -> str:
        """A skill as it runs (508), flattened: its `SKILL.md` and every file beside it."""
        skill = PLUGIN / rel / "SKILL.md"
        side = sorted(p for p in skill.parent.glob("*.md") if p.name != "SKILL.md")
        return " ".join("\\n".join(p.read_text(encoding="utf-8") for p in [skill, *side]).split())
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '    skill = _flat("plugins/factory/skills/build/SKILL.md")\n'
    assert s.count(old2) == 2
    s = s.replace(old2, '    skill = _flat_skill("plugins/factory/skills/build")\n')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_holding.py -k "build_skill or land_skill or hold_rule" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    4 passed, 79 deselected in 0.26s

### Call 69

Command:
    sed -n 1805,1830p tests/test_land.py; sed -n 2995,3010p tests/test_land.py; sed -n 2045,2075p tests/test_factory_loop.py; sed -n 630,650p tests/test_factory_loop.py
Exit: 0
Output:
        assert _verdicts(root, capsys)["next"] == "review"
        _, out = _record(root, capsys, _head(root))
        assert out["next"] == "review" and not _stopped(root).exists()


    @pytest.mark.portable
    def test_the_supervisor_records_each_reading() -> None:
        """R14: the build skill's `verdicts` call records, and the skill never edits the record."""
        skill = (ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md").read_text("utf-8")
        calls = [
            line
            for line in skill.splitlines()
            if "factory.py verdicts <" in line and not line.lstrip().startswith("- 'Bash(")
        ]
        assert calls and all("--head <head> --record" in line for line in calls), calls
        assert "runs/stopped.md" in skill


    def test_carry_writes_the_unresolved_changes_to_notes_once(tmp_path, capsys) -> None:
        root = _change(tmp_path)

### Call 70

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills "tests/test_land.py" -k "skill or prose or doc" tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_surface.py tests/test_feature_map.py -n 1 2>&1 | grep -E "^FAILED|passed|failed" | head -20
Exit: 0
Output:
    FAILED tests/test_skills.py::test_land_runs_the_cases_before_its_question - a...
    FAILED tests/test_skills.py::test_land_runs_the_train_unattended - ValueError...
    FAILED tests/test_skills.py::test_land_sends_a_kept_change_back_to_the_patch_round
    FAILED tests/test_skills.py::test_only_build_and_land_name_a_reask - IndexErr...
    4 failed, 587 passed in 9.81s

### Call 71

Command:
    for t in test_land_runs_the_cases_before_its_question test_land_runs_the_train_unattended test_land_sends_a_kept_change_back_to_the_patch_round test_only_build_and_land_name_a_reask; do n=$(grep -n "def $t" tests/test_skills.py | cut -d: -f1); sed -n "${n},$((n+45))p" tests/test_skills.py | awk 'NR>1 && /^def /{exit} {print}'; done
Exit: 0
Output:
        owner = {"--task reask": "sdlc-factory:build", "--task land-reask": "sdlc-factory:land"}
        found = []
        for skill in SKILLS:
            text = "".join(p.read_text(encoding="utf-8") for p in [skill, *_side_files(skill)])
            for words, own in owner.items():
                if re.search(re.escape(words) + r"\b", text) and _id(skill) != own:
                    found.append(f"{_id(skill)}: {words}")
        assert not found, found
        build = _skill_text(BY_ID["sdlc-factory:build"])
        assert "--task reask --role" in build
        land = _skill_text(BY_ID["sdlc-factory:land"])
        resuming = land.split("### Resuming", 1)[1].split("\n## ", 1)[0]
        assert "--task land-reask --role" in resuming, resuming
        autopilot = (ROOT / "plugins" / "factory" / "scripts" / "autopilot.py").read_text("utf-8")
        assert "reask" not in autopilot


    # The writing commands of the other skills autopilot's rules must never reach.
    OTHER_WRITES = ("land", "train", "accept", "cases", "answer", "write-spec", "ship", "close",
                    "run-cases")  # fmt: skip

### Call 72

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py")
    s = p.read_text(encoding="utf-8")
    def one(old, new, n=1):
        global s
        assert s.count(old) == n, (old[:70], s.count(old))
        s = s.replace(old, new)
    one('''def _load():
        spec = importlib.util.spec_from_file_location("sdlc_under_test", ROOT / "scripts" / "sdlc.py")''',
    '''def _splice(text: str, at: str, piece: str) -> str:
        """`piece` put in `text` right before `at`, which `text` holds once."""
        assert text.count(at) == 1, at
        return text.replace(at, piece.rstrip("\\n") + "\\n\\n" + at)


    def _land_as_run() -> str:
        """The land skill as a run reads it (508), its body with each side file spliced back where its
        text stood: `cases.md`'s Step 1 before *With `clear` true* and its Step 3 after the `accept`
        bullet; `resume.md`'s stops before *When the harness says the loop has exited*, and its
        *Resuming* (with its after-summary paragraph, a level down) at Step 3's end."""
        skill = BY_ID["sdlc-factory:land"]
        text = frontmatter.load(skill).content
        cases = (skill.parent / "cases.md").read_text(encoding="utf-8")
        step1, step3 = cases.split("\\n## Step 1\\n", 1)[1].split("\\n## Step 3\\n", 1)
        text = _splice(text, "**With `clear` true, the WAIT approves itself.**", step1)
        text = _splice(text, "Each can take minutes: run it with the Bash tool's", step3)
        resume = (skill.parent / "resume.md").read_text(encoding="utf-8")
        stops, resuming = resume.split("\\n## Where the loop stops\\n", 1)[1].split("\\n## Resuming", 1)
        text = _splice(text, "**When the harness says the loop has exited**", stops)
        resuming = "### Resuming" + resuming.replace("\\n## ", "\\n### ")
        return _splice(text, "## Step 4 — Report and stop", resuming)


    def _load():
        spec = importlib.util.spec_from_file_location("sdlc_under_test", ROOT / "scripts" / "sdlc.py")''')
    one('''    never the person's; and `land-check` again after, so the question carries the results."""
        land = frontmatter.load(BY_ID["sdlc-factory:land"]).content
    ''', '''    never the person's; and `land-check` again after, so the question carries the results."""
        land = _land_as_run()
    ''')
    one('''    step3 = land.content.split("## Step 3")[1].split("## Step 4")[0]
        flat = " ".join(step3.split())
        blocks = [b.split("```")[0] for b in step3.split("```bash")[1:]]''', '''    step3 = _land_as_run().split("## Step 3")[1].split("## Step 4")[0]
        flat = " ".join(step3.split())
        blocks = [b.split("```")[0] for b in step3.split("```bash")[1:]]''')
    one('''    signal. One WAIT still; the README says the same."""
        land = frontmatter.load(BY_ID["sdlc-factory:land"]).content
    ''', '''    signal. One WAIT still; the README says the same."""
        land = _land_as_run()
    ''')
    one('''    land = _skill_text(BY_ID["sdlc-factory:land"])
        resuming = land.split("### Resuming", 1)[1].split("\\n## ", 1)[0]''', '''    land = _land_as_run()
        resuming = land.split("### Resuming", 1)[1].split("\\n## ", 1)[0]''')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_skills.py -n 1 2>&1 | grep -E "^E |^FAILED|passed|failed" | head
Exit: 0
Output:
    574 passed in 3.14s

### Call 73

Command:
    uv run --group dev python /tmp/split508/reflow.py plugins/factory/skills/land/SKILL.md "(\`resume.md\`); a second train" ; wc -c plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md; git show HEAD:plugins/factory/skills/build/SKILL.md | wc -c; git show HEAD:plugins/factory/skills/land/SKILL.md | wc -c
Exit: 0
Output:
    72 111 -> 40
       50565 plugins/factory/skills/build/SKILL.md
       32892 plugins/factory/skills/land/SKILL.md
       83457 total
       90474
       38696

### Call 74

Command:
    git show HEAD:plugins/factory/skills/land/SKILL.md > /tmp/split508/land_head.md && uv run --group dev python - <<'EOF'
    from pathlib import Path
    head = Path("/tmp/split508/land_head.md").read_text(encoding="utf-8")
    p = Path("plugins/factory/skills/land/SKILL.md")
    cur = p.read_text(encoding="utf-8")
    def para_with(text, needle):
        i = text.index(needle)
        a = text.rindex("\n\n", 0, i) + 2
        b = text.index("\n\n", i)
        return a, b
    a, b = para_with(head, "*Resuming*); a second train")
    orig = head[a:b]
    fixed = orig.replace("changes, skip Steps 1 and 2 (its batch was approved when it began), and resume it (Step 3,\n*Resuming*); a second train is refused while one is under way. A reading with `running: true` is a\n",
                         "changes, skip Steps 1 and 2 (its batch was approved when it began), and resume it\n(`resume.md`); a second train is refused while one is under way. A reading with `running: true` is\na ")
    assert fixed != orig
    # the next line began "loop landing it now" — join "a " with it
    fixed = fixed.replace("is\na loop landing it now", "is\na loop landing it now")
    c, d = para_with(cur, "(`resume.md`); a second train")
    assert " ".join(cur[c:d].split()) == " ".join(fixed.split()), "same words"
    cur = cur[:c] + fixed + cur[d:]
    p.write_text(cur, encoding="utf-8", newline="\n")
    print("ok")
    EOF
    git diff plugins/factory/skills/land/SKILL.md | sed -n 20,40p
Exit: 0
Output:
     wait, and the update after the train ends, are the factory's `prompts/orienting.md`
    -(`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`): `Read` it at this session's first landing and
    -again after a context summary.
    +(`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`): `Read` it at this session's first landing; after a
    +context summary the factory's hook prints it, so no `Read` is needed then.

     `config` gives `land` as the base branch holds it: `auto`, whether a batch with no risk signal
     lands without asking, `batch`, the most changes one landing takes, and `land.moves`, the most times
    @@ -69,9 +75,9 @@ a train follows the base branch moving under it before it stops. `sdlc-path` is
     the landing runs; a refusal there (no `sdlc` installed, or another version) is a stop: say it,
     and stop. `train` says whether a train is **under way** (`under_way`): one is, when an earlier run
     of this skill ended before its train did. Then say so, with its `live`, `landed` and `ejected`
    -changes, skip Steps 1 and 2 (its batch was approved when it began), and resume it (Step 3,
    -*Resuming*); a second train is refused while one is under way. A reading with `running: true` is a
    -loop landing it now: say so, that `train --cancel` stops it after the step in flight, and stop. `land-check` lists the changes `ready` would, in its order (a change after what it
    +changes, skip Steps 1 and 2 (its batch was approved when it began), and resume it
    +(`resume.md`); a second train is refused while one is under way. A reading with `running: true` is
    +a loop landing it now: say so, that `train --cancel` stops it after the step in flight, and stop. `land-check` lists the changes `ready` would, in its order (a change after what it
     depends on), or those named: `batch`, each with its `intent` (its `title`, `problem` and
     `outcome`, quoted from its `intent.md`), its decision, the impact its approver proposed,

### Call 75

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.32s

### Call 76

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: sdlc-factory:build's SKILL.md is 51150 bytes, past its 51000
    E           assert 51150 <= 51000
    1 failed in 0.14s

### Call 77

Command:
    wc -c plugins/factory/skills/build/SKILL.md && uv run --group dev pytest -q tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play 2>&1 | tail -2
Exit: 0
Output:
       50565 plugins/factory/skills/build/SKILL.md
    ..                                                                       [100%]
    2 passed in 2.45s

### Call 78

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: the factory isn't in play
    E       assert 'factory_skills' not in {'estimate': 'est_tokens is bytes / 4', 'skills': {'bug': {'lines': 267, 'bytes': 15733, 'est_tokens': 3933, 'commands...personal/sdlc/.claude/worktrees/508-supervisor-reads-less/guide/review.md': {'by
    1 failed in 1.56s

### Call 79

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       assert (12641 == (50565 // 4) and 0 >= 20)
    1 failed in 2.70s

### Call 80

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 3.11s

### Call 81

Command:
    grep -n "\`prose\`" docs/*.md README.md plugins/factory/README.md skills/retro/SKILL.md | head; grep -rn "points the session back\|prints the path of \`prompts/orienting.md\`\|when the factory's hook names it\|points a session back\|file's path and the open" --include=*.md --include=*.json --include=*.py . | grep -v "^./.sdlc/work\|^./.claude" | head
Exit: 0
Output:
    docs/FEATURES.md:241:- **`prose`**: each skill's size, what every session that runs it reads. Specified: `scripts/retro.py`. Depends on: `/sdlc:retro`.
    docs/REFERENCE.md:1914:host's `[cases]`); `prose` leaves out ship's branch for them there.
    docs/RETRO-SCORECARD.md:378:- **Where:** `prose` (estimated, bytes / 4), Close trailers (each change's tokens, not each
    docs/RETRO-SCORECARD.md:380:- **Status:** not captured: a measured figure per skill run. An estimate per skill is (`prose`).
    skills/retro/SKILL.md:160:- `prose`: each skill's size and estimated tokens (its `SKILL.md`, which every run reads; the files
    skills/retro/SKILL.md:264:   `prose`, or measured from `tokens`). Also docs every run reads in full when it only needs one
    (eval):1: no matches found: --include=*.md

### Call 82

Command:
    git grep -n "points the session back\|prints the path of \`prompts/orienting.md\`\|when the factory's hook names it\|points a session back\|file's path and the open\|points back to" -- ':!.sdlc/work' | head; sed -n 1908,1916p docs/REFERENCE.md
Exit: 0
Output:
    AGENTS.md:445:`instruct --hook`, which points a session back to the supervisor's `prompts/orienting.md`
    docs/FEATURES.md:83:- **`orienting`**: the supervisor's own prompt, `plugins/factory/prompts/orienting.md`, which the build and land skills name and no agent is sent: what to read, the order of picks, one change or several, landing now or w
    docs/REFERENCE.md:2545:  context summary: it prints the path of `prompts/orienting.md` and the open lines into the
    plugins/factory/README.md:933:(the `compact` matcher): it prints the file's path and the open instructions, ranked first, into
    plugins/factory/hooks/hooks.json:2:  "description": "One hook. After a context summary, points the session back to the factory's prompts/orienting.md and lists the person's open instructions about the queue, ranked first: it reads the super
    tests/test_skills.py:1524:    after a context summary (`compact`), running `instruct --hook`, which points the session back

    `process.window.factory` counts the window's changes with `Sdlc-Mode: factory`, and
    `mode_unknown` those with no `Sdlc-Mode`. With no factory change, `process.landing_catches` is
    null and the report says `No factory changes in this window.` in place of the catches line,
    naming the changes with no way recorded. In a host without `[cases]`, neither `retro` nor its
    report mentions the skills' cases, which belong to a repo with a suite (this plugin's own, or a
    host's `[cases]`); `prose` leaves out ship's branch for them there.

    Its `surface` is how much of the plugin the window used, read-only like the rest. `items` lists

### Call 83

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    def one(path, old, new):
        p = Path(path)
        t = p.read_text(encoding="utf-8")
        assert t.count(old) == 1, (path, old[:60])
        p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    one("AGENTS.md", """`instruct --hook`, which points a session back to the supervisor's `prompts/orienting.md`
    (`SESSION_PROMPTS`, never sent to an agent) and the open lines after a context summary, writes
    nothing and prints nothing in an agent's session;""",
    """`instruct --hook`, which prints the supervisor's `prompts/orienting.md` whole
    (`SESSION_PROMPTS`, never sent to an agent), then the open lines, after a context summary, writes
    nothing and prints nothing in an agent's session;""")
    one("docs/FEATURES.md", "points the session back to it with the open instructions.",
        "prints it whole, then the open instructions.")
    one("docs/REFERENCE.md", """  context summary: it prints the path of `prompts/orienting.md` and the open lines into the
    """, """  context summary: it prints `prompts/orienting.md` whole, then the open lines, into the
    """)
    one("plugins/factory/README.md", "(the `compact` matcher): it prints the file's path and the open instructions, ranked first, into",
        "(the `compact` matcher): it prints the file whole, then the open instructions, ranked first, into")
    one("plugins/factory/hooks/hooks.json", "After a context summary, points the session back to the factory's prompts/orienting.md and lists the person's open instructions about the queue, ranked first: it reads the supervisor ledger,",
        "After a context summary, prints the factory's prompts/orienting.md whole, then lists the person's open instructions about the queue, ranked first: it reads that file and the supervisor ledger,")
    one("tests/test_skills.py", """    after a context summary (`compact`), running `instruct --hook`, which points the session back
        to `prompts/orienting.md` and the open instructions; no hook before a shell call, no other
        event.""", """    after a context summary (`compact`), running `instruct --hook`, which prints
        `prompts/orienting.md` whole, then the open instructions (508); no hook before a shell call,
        no other event.""")
    one("docs/REFERENCE.md", "host's `[cases]`); `prose` leaves out ship's branch for them there.\n",
        "host's `[cases]`); `prose` leaves out ship's branch for them there. Where the factory is in play\n"
        "(enabled for the repo, or the plugin's own), `prose.factory_skills` sizes the factory's skills the\n"
        "same way, each `SKILL.md` and its `branches`, its `script_calls` counting `factory.py`'s.\n")
    one("skills/retro/SKILL.md", """- `prose`: each skill's size and estimated tokens (its `SKILL.md`, which every run reads; the files
      read only when a branch applies are its `branches`) and commands, plus the host docs the skills
      read.""", """- `prose`: each skill's size and estimated tokens (its `SKILL.md`, which every run reads; the files
      read only when a branch applies are its `branches`) and commands, plus the host docs the skills
      read; where the factory is in play, `factory_skills` sizes its skills the same way.""")
    EOF
    sed -n 925,936p plugins/factory/README.md; git diff --stat
Exit: 0
Output:
    **A direction that adds scope becomes a requirement.** At Tier 2, a direction that asks for what no
     AGENTS.md                             |   4 +-
     docs/FEATURES.md                      |   2 +-
     docs/REFERENCE.md                     |   6 +-
     plugins/factory/README.md             |   2 +-
     plugins/factory/hooks/hooks.json      |   2 +-
     plugins/factory/prompts/orienting.md  | 122 +++---
     plugins/factory/scripts/factory.py    |  26 +-
     plugins/factory/skills/build/SKILL.md | 724 ++++------------------------------
     plugins/factory/skills/land/SKILL.md  | 120 +-----
     scripts/retro.py                      |  44 ++-
     skills/retro/SKILL.md                 |   2 +-
     tests/test_factory_docs.py            |  21 +-
     tests/test_factory_seed.py            |  21 +-
     tests/test_holding.py                 |  11 +-
     tests/test_retro.py                   |  26 ++
     tests/test_skills.py                  |  56 ++-
     tests/test_supervisor.py              |  47 ++-
     17 files changed, 341 insertions(+), 895 deletions(-)

### Call 84

Command:
    git grep -n "batch\.md\|assumed\.md\|drafts\.md\|insights\.md" -- docs README.md plugins/factory/README.md AGENTS.md | head; git grep -n "side file" -- docs plugins/factory/README.md | head
Exit: 0
Output:
    AGENTS.md:188:draft, `.sdlc/retros/<date>.insights.md`, and its experience draft (`<date>.experience.md`, the
    docs/CONTRIBUTING.md:335:| `skills/<name>/SKILL.md` | the `sdlc` skills; the directory name is the skill's name. Any other `*.md` beside it is a branch file, read only when the script says it applies (ship's, from `preflight`'s `branches`;
    docs/FEATURES.md:242:- **`insights`**: the report's answers to the synthesis questions, one per pillar from `guide/insights.md` and any the host's `docs.insights` adds, each from that pillar's figures alone (`sdlc.py retro --insights`), in
    docs/REFERENCE.md:503:  retrospective's *Insights*, read after the plugin's `guide/insights.md` (`docs.insights.guide`),
    docs/REFERENCE.md:1928:that runs apart from its skill is a site of its own: `/sdlc:intent`'s `batch.md` never enters a
    docs/REFERENCE.md:2345:`guide/insights.md`, Value, Speed, Quality, Autonomy, Cost, Simplicity and Tradeoffs, and any your
    docs/REFERENCE.md:2364:the answers to `.sdlc/retros/<date>.insights.md`, one `## <title>` block per question, and
    docs/REFERENCE.md:1927:line (`no change recorded it`). A command's call sites are its skills' files, and a side file
    docs/RETRO-SCORECARD.md:375:- **What:** the median tokens a skill run reads (its `SKILL.md` and side files), per skill and in

### Call 85

Command:
    git grep -n "plugins/factory/skills" docs/CONTRIBUTING.md | head -5; sed -n 1922,1932p docs/REFERENCE.md
Exit: 0
Output:
    `uses` and a `state`: `used`; `unused`, only where a record could have shown it; or `unmeasured`,
    with its `why`, where none could: a skill that runs outside a change's sessions (`/sdlc:idea`,
    `/sdlc:status`, `/sdlc:release` and the rest, whose sessions no `Close` commit measures), and a
    command only such skills run (`runs outside a change's sessions`); a command no skill's bash runs
    (`no skill runs it`); or a skill or command when no change in the window recorded its kind of
    line (`no change recorded it`). A command's call sites are its skills' files, and a side file
    that runs apart from its skill is a site of its own: `/sdlc:intent`'s `batch.md` never enters a
    worktree, so a command only a batch runs is unmeasured even when `/sdlc:intent` was recorded. A
    command nothing called is `unused` only when one of its own callers that records its calls, a
    skill that runs in a change's sessions and whose bash runs the command, ran in the window; when
    none of them ran it is `unmeasured` (`no skill that records its calls ran`), and in a window

### Call 86

Command:
    git grep -n "factory/skills\|skills/build\|skills/land" -- docs README.md plugins/factory/README.md AGENTS.md | head
Exit: 0
Output:
    docs/FEATURES.md:112:- **`/sdlc-factory:spec`**: has the factory's spec-writer draft a Tier 2 spec, shown and written after one approval. Specified: `plugins/factory/skills/spec/SKILL.md`. Depends on: `spec.md`, `factory`.
    docs/FEATURES.md:113:- **`/sdlc-factory:build`**: adds a change to the supervisor, or, given a seed's register id, drafts its intent (and a Tier 2's spec) privately and opens the change only after the one yes: the builder plans and builds i
    docs/FEATURES.md:114:- **`/sdlc-factory:decide`**: walks the person through a change's open decisions and records their answers. Specified: `plugins/factory/skills/decide/SKILL.md`. Depends on: `decisions.md`.
    docs/FEATURES.md:115:- **`/sdlc-factory:land`**: lands a batch of ready changes as one train: each shipped and closed in order, the gate run at the tip. Overlaps: `command:ship` (unevaluated), `command:steward` (unevaluated). Specified: `pl
    docs/FEATURES.md:116:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans
    docs/FEATURES.md:117:- **`/sdlc-factory:eval`**: replays the factory's reviewers on the diffs that let real bugs through, and scores which would have caught each. Specified: `plugins/factory/skills/eval/SKILL.md`. Depends on: `seed`, `facto
    docs/FEATURES.md:118:- **`/sdlc-factory:review`**: reviews code no change touches and proposes what it finds as bugs. Specified: `plugins/factory/skills/review/SKILL.md`. Depends on: `seed`, `factory`.

### Call 87

Command:
    grep -n "plugins/factory" docs/CONTRIBUTING.md | head -20
Exit: 0
Output:
    349:| `plugins/factory/` | `sdlc-factory`, a second plugin with its own skills, agents and `factory.py`; its [README](../plugins/factory/README.md) describes it |
    350:| `plugins/factory/scripts/landing.py` | the factory's landing, its one place that commits, loaded by `factory.py` and reading its names as `factory.<name>`; apart, and listed in `[review] sensitive`, as `closing.py` is |
    351:| `plugins/factory/scripts/train.py` | the landing train and `resolve`, the code that moves a host's branches, loaded and bound as `landing.py` is and listed in `[review] sensitive` too; it commits nothing |
    352:| `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |

### Call 88

Command:
    n=$(grep -n "def _block_commands" tests/test_skills.py | cut -d: -f1); sed -n "${n},$((n+40))p" tests/test_skills.py
Exit: 1
Output:
    sed: 1: ",40p
    ": invalid command code ,

### Call 89

Command:
    grep -rn "_block_commands" tests/*.py | head -3
Exit: 0
Output:
    tests/test_skills.py:707:        pushes = [c for c in _block_commands(_skill_text(skill)) if "git push" in c]
    tests/test_skills.py:887:    commands = _block_commands(text)
    tests/test_skills.py:1201:    commands = _block_commands(text)

### Call 90

Command:
    grep -n "_block_commands\s*=\|import.*_block_commands\|_block_commands," tests/test_skills.py tests/*.py | head; grep -n "^from\|^import" tests/test_skills.py
Exit: 0
Output:
    tests/test_skills.py:1324:_block_commands = sdlc.bash_commands
    tests/test_skills.py:1324:_block_commands = sdlc.bash_commands
    8:from __future__ import annotations
    10:import importlib.util
    11:import json
    12:import re
    13:import subprocess
    14:from pathlib import Path
    16:import frontmatter
    17:import pytest

### Call 91

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, subprocess
    from collections import Counter
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("s", "scripts/sdlc.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for skill in ("build", "land"):
        d = Path(f"plugins/factory/skills/{skill}")
        old = subprocess.run(["git","show",f"HEAD:{d}/SKILL.md"],capture_output=True,encoding="utf-8").stdout
        oc = Counter(m.bash_commands(old))
        files = {p.name: Counter(m.bash_commands(p.read_text(encoding="utf-8"))) for p in sorted(d.glob("*.md"))}
        nc = sum(files.values(), Counter())
        print(skill, oc == nc, len(oc), sum(oc.values()))
        for c in oc:
            where = [n for n, f in files.items() if c in f]
            if len(where) != 1: print("  multi", where, c[:90])
    EOF
Exit: 0
Output:
    build True 57 60
      multi ['SKILL.md', 'seed.md'] uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config
      multi ['SKILL.md', 'hold.md'] uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
    land True 10 10

### Call 92

Command:
    cat /tmp/split508/pointers.txt /tmp/split508/land_pointers.txt
Exit: 0
Output:
    **Given register ids rather than a change** (one or more `YYYY-MM-DD-N`), read `seed.md` and follow it in place of Steps 0 and 1: it says what runs before Step 2's question, and how Step 3 opens the change after its yes.
    **With `--model fable` among the arguments, or once `start` gives a `restart`, `upgraded`, `reask` or `fable`,** read `rerun.md`: it says how that run starts, is shown and is run, from Step 0 to Step 3.
    **Once `start` gives `patch`,** read `patch-round.md`: it says how the patch round is shown, asked and run.
    **Once `start` gives a `hold`, or a `released` that isn't null, or when the person answers `hold.answer` or `hold.plain`,** read `hold.md`: it says what the hold and its release mean, and what runs on its answer.
    **Once `start` gives a `parked`, `gate` prints `verdict` `BUSY`, `agent` prints `parked`, or `verdicts` names `parked` or a `stop` whose `way` is `parked`,** read `park.md`: it says how a park is waited on, cleared and reported.
    **When the person's answer to a `decide` question needs clarifying, or is or starts with `upgrade to Tier 2`, `move R<n> to Verification` or `add a requirement:`, when they answer once the reading holds a `decision`, or when `verdicts` name
    **When the person gives words for a change at `stage: build` that answer no question asked, answers a finding, or says something about the queue (an instruction, its rank, name or check, or that it is done),** read `words.md`: it says how e
    **This skill's side files.** What only some runs need lives in files beside this one, `${CLAUDE_PLUGIN_ROOT}/skills/build/<file>`, each named below with the condition that reads it. When a condition holds, `Read` that file whole before the
    **When a change in the batch has `cases` with a `scope` or an `unread`,** read `cases.md` before the question: it says how its cases run before the question, and again before the train begins.
    **When Step 0's `train` says `under_way`, the loop's exit JSON has `stopped`, or a context summary has happened,** read `resume.md`: it says where the loop stops, and how a rerun resumes the train.
    **This skill's side files.** What only some runs need lives in files beside this one, `${CLAUDE_PLUGIN_ROOT}/skills/land/<file>`, each named below with the condition that reads it. When a condition holds, `Read` that file whole before the s

### Call 93

Command:
    cat >> .sdlc/work/508-supervisor-reads-less/checks.md <<'CHECKS'

    ## Build's side files

    R1: build's folder holds `SKILL.md` and exactly its seven side files, and `SKILL.md` names each in
    the pointer sentence that states its condition; only moving the text back could fail it.

    ```sh
    uv run --quiet --group dev python - <<'EOF'
    import sys
    from pathlib import Path

    folder = Path("plugins/factory/skills/build")
    names = sorted(p.name for p in folder.glob("*.md") if p.name != "SKILL.md")
    want = sorted(["seed.md", "patch-round.md", "hold.md", "rerun.md", "park.md", "answers.md",
                   "words.md"])
    flat = " ".join((folder / "SKILL.md").read_text(encoding="utf-8").split())
    pointers = [
        "**Given register ids rather than a change** (one or more `YYYY-MM-DD-N`), read `seed.md` and follow it in place of Steps 0 and 1: it says what runs before Step 2's question, and how Step 3 opens the change after its yes.",
        "**With `--model fable` among the arguments, or once `start` gives a `restart`, `upgraded`, `reask` or `fable`,** read `rerun.md`: it says how that run starts, is shown and is run, from Step 0 to Step 3.",
        "**Once `start` gives `patch`,** read `patch-round.md`: it says how the patch round is shown, asked and run.",
        "**Once `start` gives a `hold`, or a `released` that isn't null, or when the person answers `hold.answer` or `hold.plain`,** read `hold.md`: it says what the hold and its release mean, and what runs on its answer.",
        "**Once `start` gives a `parked`, `gate` prints `verdict` `BUSY`, `agent` prints `parked`, or `verdicts` names `parked` or a `stop` whose `way` is `parked`,** read `park.md`: it says how a park is waited on, cleared and reported.",
        "**When the person's answer to a `decide` question needs clarifying, or is or starts with `upgrade to Tier 2`, `move R<n> to Verification` or `add a requirement:`, when they answer once the reading holds a `decision`, or when `verdicts` names `move`, `amend`, `upgrade` or `spec`,** read `answers.md`: it says how each is recorded and what runs.",
        "**When the person gives words for a change at `stage: build` that answer no question asked, answers a finding, or says something about the queue (an instruction, its rank, name or check, or that it is done),** read `words.md`: it says how each is recorded.",
    ]
    problems = [] if names == want else [f"side files: {names}"]
    problems += [f"no pointer: {p[:60]}" for p in pointers if p not in flat]
    print("\n".join(problems))
    sys.exit(1 if problems else 0)
    EOF
    ```

    ## Land's side files

    R2: land's folder holds `SKILL.md`, `cases.md` and `resume.md` alone, and `SKILL.md` names each in
    its pointer sentence; only moving the text back could fail it.

    ```sh
    uv run --quiet --group dev python - <<'EOF'
    import sys
    from pathlib import Path

    folder = Path("plugins/factory/skills/land")
    names = sorted(p.name for p in folder.glob("*.md") if p.name != "SKILL.md")
    flat = " ".join((folder / "SKILL.md").read_text(encoding="utf-8").split())
    pointers = [
        "**When a change in the batch has `cases` with a `scope` or an `unread`,** read `cases.md` before the question: it says how its cases run before the question, and again before the train begins.",
        "**When Step 0's `train` says `under_way`, the loop's exit JSON has `stopped`, or a context summary has happened,** read `resume.md`: it says where the loop stops, and how a rerun resumes the train.",
    ]
    problems = [] if names == ["cases.md", "resume.md"] else [f"side files: {names}"]
    problems += [f"no pointer: {p[:60]}" for p in pointers if p not in flat]
    print("\n".join(problems))
    sys.exit(1 if problems else 0)
    EOF
    ```

    ## Side files are read whole

    R3: each of the two `SKILL.md` files says, before its first side file's name, where its side files
    are, that one is `Read` whole when its condition holds, before the step it names, that it is part
    of the skill, and that a file read before a context summary is read again after one.

    ```sh
    uv run --quiet --group dev python - <<'EOF'
    import sys
    from pathlib import Path

    problems = []
    for skill, side in (("build", ["seed.md", "patch-round.md", "hold.md", "rerun.md", "park.md",
                                   "answers.md", "words.md"]), ("land", ["cases.md", "resume.md"])):
        flat = " ".join(Path(f"plugins/factory/skills/{skill}/SKILL.md").read_text("utf-8").split())
        sentence = (
            "**This skill's side files.** What only some runs need lives in files beside this one, "
            f"`${{CLAUDE_PLUGIN_ROOT}}/skills/{skill}/<file>`, each named below with the condition "
            "that reads it. When a condition holds, `Read` that file whole before the step it names: "
            "what it says is part of this skill, as binding as what is written here. A file read "
            "before a context summary is read again when its condition holds after the summary."
        )
        if sentence not in flat:
            problems.append(f"{skill}: no sentence")
            continue
        first = min(flat.index(f"`{name}`") for name in side)
        if flat.index(sentence) > first:
            problems.append(f"{skill}: the sentence comes after its first pointer")
    print("\n".join(problems))
    sys.exit(1 if problems else 0)
    EOF
    ```

    ## The WAITs are unchanged

    R4: each skill's Step 2 WAIT is the fork point's once whitespace is squeezed and the listed
    cross-references are rewritten to the side file the text they name moved to; only an edit of the
    WAIT could fail it.

    ```sh
    uv run --quiet --group dev python - <<'EOF'
    import subprocess
    import sys
    from pathlib import Path

    base = subprocess.run(["git", "merge-base", "HEAD", "main"], capture_output=True,
                          encoding="utf-8", check=True).stdout.strip()
    PAIRS = {
        "build": [("Its answers are *The seed's answers*, above.",
                   "Its answers are *The seed's answers*, in `seed.md`."),
                  ("run Step 3's hold, and nothing after it but its wait.",
                   "run `hold.md`'s hold, and nothing after it but its wait.")],
        "land": [],
    }


    def wait(text):
        return " ".join(text.split("## Step 2 — WAIT for explicit approval", 1)[1]
                        .split("\n## ", 1)[0].split())


    problems = []
    for skill, pairs in PAIRS.items():
        path = f"plugins/factory/skills/{skill}/SKILL.md"
        old = wait(subprocess.run(["git", "show", f"{base}:{path}"], capture_output=True,
                                  encoding="utf-8", check=True).stdout)
        for was, now in pairs:
            if old.count(was) != 1:
                problems.append(f"{skill}: the fork point lacks {was!r}")
            old = old.replace(was, now)
        if wait(Path(path).read_text(encoding="utf-8")) != old:
            problems.append(f"{skill}: Step 2 changed")
    print("\n".join(problems))
    sys.exit(1 if problems else 0)
    EOF
    ```

    ## Frontmatter unchanged

    R5: both skills' frontmatter is byte for byte the fork point's; only an edit of it could fail it.

    ```sh
    uv run --quiet --group dev python - <<'EOF'
    import subprocess
    import sys
    from pathlib import Path

    base = subprocess.run(["git", "merge-base", "HEAD", "main"], capture_output=True,
                          encoding="utf-8", check=True).stdout.strip()
    problems = []
    for skill in ("build", "land"):
        path = f"plugins/factory/skills/{skill}/SKILL.md"
        old = subprocess.run(["git", "show", f"{base}:{path}"], capture_output=True,
                             encoding="utf-8", check=True).stdout
        new = Path(path).read_text(encoding="utf-8")
        head = lambda text: text.split("\n---\n", 1)[0]  # noqa: E731
        if head(old) != head(new) or not new.startswith("---\n"):
            problems.append(f"{skill}: frontmatter changed")
    print("\n".join(problems))
    sys.exit(1 if problems else 0)
    EOF
    ```

    ## Every command said once

    R6: every command in a fenced `bash` block of the fork point's `SKILL.md` is in the skill's files
    now as many times as it was then, byte for byte, and they hold no other (each command found as
    `tests/test_skills.py`'s `_block_commands()` finds it, `sdlc.py`'s `bash_commands()`); only adding,
    dropping or rewording a command could fail it. A command the fork point said twice (build's
    `config` and `fresh`) is said twice still, each where its text moved.

    ```sh
    uv run --quiet --group dev python - <<'EOF'
    import importlib.util
    import subprocess
    import sys
    from collections import Counter
    from pathlib import Path

    spec = importlib.util.spec_from_file_location("sdlc_checked", "scripts/sdlc.py")
    sdlc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sdlc)
    base = subprocess.run(["git", "merge-base", "HEAD", "main"], capture_output=True,
                          encoding="utf-8", check=True).stdout.strip()
    problems = []
    for skill in ("build", "land"):
        folder = Path(f"plugins/factory/skills/{skill}")
        old = Counter(sdlc.bash_commands(subprocess.run(
            ["git", "show", f"{base}:{folder.as_posix()}/SKILL.md"], capture_output=True,
            encoding="utf-8", check=True).stdout))
        new = Counter()
        for path in folder.glob("*.md"):
            new.update(sdlc.bash_commands(path.read_text(encoding="utf-8")))
        if not old or old != new:
            problems.append(f"{skill}: lost {sorted(old - new)}, added {sorted(new - old)}")
    print("\n".join(problems))
    sys.exit(1 if problems else 0)
    EOF
    ```

    ## No assertion lost

    R9: no file under `tests/` has fewer `assert` statements than it had at the fork point; only a
    removed assertion could fail it.

    ```sh
    uv run --quiet --group dev python - <<'EOF'
    import ast
    import subprocess
    import sys
    from pathlib import Path


    def asserts(text):
        return sum(isinstance(node, ast.Assert) for node in ast.walk(ast.parse(text)))


    base = subprocess.run(["git", "merge-base", "HEAD", "main"], capture_output=True,
                          encoding="utf-8", check=True).stdout.strip()
    listed = subprocess.run(["git", "ls-tree", "-r", "--name-only", base, "tests/"],
                            capture_output=True, encoding="utf-8", check=True).stdout.split()
    problems = []
    for rel in (r for r in listed if r.endswith(".py")):
        old = asserts(subprocess.run(["git", "show", f"{base}:{rel}"], capture_output=True,
                                     encoding="utf-8", check=True).stdout)
        now = asserts(Path(rel).read_text(encoding="utf-8")) if Path(rel).exists() else 0
        if now < old:
            problems.append(f"{rel}: {old} asserts at the fork point, {now} now")
    print("\n".join(problems))
    sys.exit(1 if problems else 0)
    EOF
    ```

    ## The skills say the hook prints it

    R15: build's *Keep the person oriented* and land's Step 0 each say to `Read` `orienting.md` at the
    session's first build or landing and that after a summary the hook prints it, and neither says
    the hook names it; only a revert of the wording could fail it.

    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF "at this session's first build; after a context summary the factory's hook prints it, so no \`Read\` is needed then." && tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF "\`Read\` it at this session's first landing; after a context summary the factory's hook prints it, so no \`Read\` is needed then." && ! tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF "hook names it" && ! tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF "hook names it"
    ```

    ## No doc says the hook points

    R16: no tracked file outside the change folders still says the hook points the session back or
    prints only `orienting.md`'s path, each doc R16 lists says it prints the file, and the retro docs
    name `factory_skills`; only a revert of a doc could fail it.

    ```sh
    ! git grep -n -e "points the session back" -e "points a session back" -e "prints the path of \`prompts/orienting.md\`" -e "when the factory's hook names it" -e "the file's path and the open instructions" -- . ':!.sdlc/work' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "which prints the supervisor's \`prompts/orienting.md\` whole" && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "it prints the file whole, then the open instructions" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "it prints \`prompts/orienting.md\` whole, then the open lines" && grep -qF "prints it whole, then the open instructions" docs/FEATURES.md && grep -qF "prints the factory's prompts/orienting.md whole" plugins/factory/hooks/hooks.json && tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF "\`instruct --hook\` prints whole" && tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF "and the file's text whole, so the session needs no \`Read\` of it" && tr -s '[:space:]' ' ' < tests/test_skills.py | grep -qF "which prints \`prompts/orienting.md\` whole, then the open instructions" && grep -qF "factory_skills" skills/retro/SKILL.md && grep -qF "prose.factory_skills" docs/REFERENCE.md
    ```
    CHECKS
    uv run --quiet --script scripts/sdlc.py accept 508 | uv run --group dev python -c "import json,sys; d=json.load(sys.stdin); [print(c['name'], c['passed'], c['output'][-300:]) for c in d['checks']]; print(d['passed'], d['problems'])"
Exit: 0
Output:
    The order of picks True
    orienting.md trimmed True
    Build's side files True
    Land's side files True
    Side files are read whole True
    The WAITs are unchanged True
    Frontmatter unchanged True
    Every command said once True
    No assertion lost True
    The skills say the hook prints it True
    No doc says the hook points True
    True []

### Call 94

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/retro.py
     M skills/retro/SKILL.md
     M tests/test_factory_docs.py
     M tests/test_factory_seed.py
     M tests/test_holding.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_supervisor.py
    ?? .sdlc/work/508-supervisor-reads-less/
    ?? plugins/factory/skills/build/answers.md
    ?? plugins/factory/skills/build/hold.md
    ?? plugins/factory/skills/build/park.md
    ?? plugins/factory/skills/build/patch-round.md
    ?? plugins/factory/skills/build/rerun.md
    ?? plugins/factory/skills/build/seed.md
    ?? plugins/factory/skills/build/words.md
    ?? plugins/factory/skills/land/cases.md
    ?? plugins/factory/skills/land/resume.md

### Call 95

Command:
    cd <path-to-clone>/.claude/worktrees/508-supervisor-reads-less/plugins/factory/skills && sed -n 1,12p build/words.md; sed -n 50,80p build/words.md; echo ======; sed -n 1,40p build/hold.md; echo =====; sed -n 1,12p land/resume.md; grep -n "^## \|^### " land/resume.md build/*.md
Exit: 0
Output:
    build/park.md:7:## Step 0
    build/park.md:13:## Step 3
    build/park.md:26:### A busy gate, or an agent that parked
    build/park.md:34:### The `parked` step
    build/park.md:48:### A stop whose `way` is `parked`
    build/patch-round.md:6:## A patch round — what a built change doesn't follow yet
    build/rerun.md:7:## Step 0
    build/rerun.md:41:## Step 1
    build/rerun.md:55:## Step 3
    build/seed.md:8:## A seed — opened and built behind the one question
    build/seed.md:136:## Step 3 — open the change
    build/SKILL.md:113:## Step 0 — The change and the run (mechanical, no confirmation needed)
    build/SKILL.md:236:## Step 1 — Show it
    build/SKILL.md:311:## Step 2 — WAIT for explicit approval
    build/SKILL.md:422:## Step 3 — Run it
    build/SKILL.md:684:## Step 4 — Report it ready to land
    build/SKILL.md:720:## Out of scope
    build/words.md:7:## Words for a running change
    build/words.md:58:## A finding's answer
    build/words.md:76:## Words about the queue

### Call 96

Command:
    cd <path-to-clone>/.claude/worktrees/508-supervisor-reads-less && uv run --group dev python /tmp/split508/reflow.py plugins/factory/skills/build/words.md "When the person answers a" && sed -n 58,63p plugins/factory/skills/build/words.md
Exit: 0
Output:
    60 62 -> 2
    ## A finding's answer

    When the person answers a finding while the change is at `stage: build`, `Write` their words, as
    they gave them, to `.sdlc/work/NNN-slug/runs/tell.md` and record them on that line:

    ```bash

### Call 97

Command:
    uv run --group dev ruff check scripts/retro.py plugins/factory/scripts/factory.py tests/test_skills.py tests/test_retro.py tests/test_supervisor.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py && uv run --group dev ruff format --check scripts/retro.py plugins/factory/scripts/factory.py tests/test_skills.py tests/test_retro.py tests/test_supervisor.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
       --> tests/test_supervisor.py:650:41
        |
    649 |     assert code == 0 and out.startswith(f"{head}\n{text}"), out[:200]
        -     rest = out[len(head) + 1 + len(text):]
    650 +     rest = out[len(head) + 1 + len(text) :]
    651 |     assert rest.lstrip("\n").startswith("Your open instructions, ranked first:"), rest
        |

    1 file would be reformatted, 7 files already formatted

### Call 98

Command:
    uv run --group dev ruff format --check scripts/retro.py plugins/factory/scripts/factory.py tests/test_skills.py tests/test_retro.py tests/test_supervisor.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py
Exit: 0
Output:
    8 files already formatted

### Call 99

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 508
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/508-supervisor-reads-less/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 100

Command:
    uv run --group dev pytest -q tests/test_supervisor.py::test_the_hook_prints_orienting_and_is_silent_in_an_agents_session tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills tests/test_skills.py
Exit: 0
Output:
    ........................................................................ [ 12%]
    ........................................................................ [ 24%]
    ........................................................................ [ 37%]
    ........................................................................ [ 49%]
    ........................................................................ [ 62%]
    ........................................................................ [ 74%]
    ........................................................................ [ 87%]
    ........................................................................ [ 99%]
    ..                                                                       [100%]
    578 passed in 6.04s

### Call 101

Command:
    uv run --group dev pytest -q tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py
Exit: 0
Output:
    ........................................................................ [ 34%]
    ........................................................................ [ 68%]
    ..................................................................       [100%]
    210 passed in 120.90s (0:02:00)

### Call 102

Command:
    uv run --quiet --script scripts/sdlc.py accept 508
Exit: 0
Output:
          "command": "tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF \"at this session's first build; after a context summary the factory's hook prints it, so no \\`Read\\` is needed then.\" && tr -s '[:space:]' ' ' <
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "No doc says the hook points",
          "command": "! git grep -n -e \"points the session back\" -e \"points a session back\" -e \"prints the path of \\`prompts/orienting.md\\`\" -e \"when the factory's hook names it\" -e \"the file's path and the open instructions\" -- . '
          "exit": 0,
          "passed": true,
          "seconds": 0.2,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 103

Command:
    ! git grep -n -e "points the session back" -e "points a session back" -e "prints the path of" -e "hook names it" -e "Recording instructions" -- . ':!.sdlc/work'
Exit: 0
Output:
    (Bash completed with no output)

### Call 104

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_build_skill_handles_every_step_verdicts_names 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: steps verdicts names with no bullet in the build skill: ['parked']
    E       assert ['parked'] == []
    E

### Call 105

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_build_skill_handles_every_step_verdicts_names tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.10s

### Call 106

Command:
    wc -c plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       50565 plugins/factory/skills/build/SKILL.md
       32892 plugins/factory/skills/land/SKILL.md
       83457 total

## Run 2

Session: f1a28b97-3a29-4a32-9b4c-26da7c510b9c
Task: direct

### Call 1

Command:
    cat .sdlc/work/508-supervisor-reads-less/decisions.md; ls .sdlc/work/508-supervisor-reads-less/build/ .sdlc/work/508-supervisor-reads-less/reviews 2>/dev/null; git status --short | head -30
Exit: 0
Output:
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/retro.py
     M skills/retro/SKILL.md
     M tests/test_factory_docs.py
     M tests/test_factory_seed.py
     M tests/test_holding.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_supervisor.py
    ?? .sdlc/work/508-supervisor-reads-less/
    ?? plugins/factory/skills/build/answers.md
    ?? plugins/factory/skills/build/hold.md
    ?? plugins/factory/skills/build/park.md
    ?? plugins/factory/skills/build/patch-round.md
    ?? plugins/factory/skills/build/rerun.md
    ?? plugins/factory/skills/build/seed.md
    ?? plugins/factory/skills/build/words.md
    ?? plugins/factory/skills/land/cases.md
    ?? plugins/factory/skills/land/resume.md

### Call 2

Command:
    ! grep -n "current conversation\|design conversation" plugins/factory/prompts/orienting.md
Exit: 0
Output:
    (Bash completed with no output)

## Run 3

Session: f1a28b97-3a29-4a32-9b4c-26da7c510b9c
Task: decided

### Call 1

Command:
    grep -n "^R1[0-9]\|added by" .sdlc/work/508-supervisor-reads-less/spec.md | tail -4; sed -n "$(grep -n '### The order of picks' plugins/factory/prompts/orienting.md | cut -d: -f1),+45p" plugins/factory/prompts/orienting.md; grep -n "Next for you" plugins/factory/prompts/orienting.md
Exit: 0
Output:
    9. A retrospective that is due, or milestones with nothing left in their groups.
    10. Grooming the register (themes, retirements with reasons, `Priority:` lines the work has
        overtaken, nits whose code has moved), only proposed, each edit through the person's yes in
        `/sdlc:idea` or `/sdlc:bug`.

    Its rules:

    - Ranked instructions order the items within every rank and never lift one into a higher rank.
    - A standing instruction may change a pick at any rank (*Standing instructions*, below); it never
      moves a rank of its own.
    - Before the person leaves, whatever would need them in the next hours goes first, in one dialog
      where it can.
    - Findings and version notes are said once and are never a pick.

    ### One change or several

    The other side of landing is the start: before filing a seed or drafting an intent, the
    supervisor decides whether the work is one change or several. Keep parts together when they would
    166:**Next for you.** The person's own steps, numbered 1, 2, 3 in the order of picks, never
    200:session can read. *Next for you* is a numbered list in the reply's markdown.

### Call 2

Command:
    cat >> .sdlc/work/508-supervisor-reads-less/checks.md <<'CHECKS'

    ## The rules for conversations

    R18 (added by D2): *The order of picks* states the four rules for conversations with the person,
    each by its key phrase, and pick 2 names the open design conversation; only a revert of the section
    could fail it.

    ```sh
    uv run --quiet --group dev python - <<'EOF'
    import re
    import sys
    from pathlib import Path

    text = Path("plugins/factory/prompts/orienting.md").read_text(encoding="utf-8")
    part = text.split("### The order of picks", 1)[1].split("\n### ", 1)[0]
    flat = " ".join(part.split())
    picks = dict(re.findall(r"^(\d+)\. (.*(?:\n {3,}.*)*)", part, re.M))
    pick2 = " ".join(picks.get("2", "").split())
    rules = [
        "The person's current conversation comes first, outside the ranks",
        "the picks order only what the supervisor proposes when nothing is asked",
        "A design conversation still open",
        "a seed, intent, spec answer or list being worked out with the person that waits on their word",
        "each update's *Next for you* names it until the supervisor judges it resolved",
        "A thread with nothing drafted is no pick",
        "offers to file it as a seed",
        "What a conversation settles is written down as soon as it is settled",
        "in the seed's draft folder (its `notes.md`)",
        "proposed for its register entry through `/sdlc:idea`",
    ]
    problems = [f"rule missing: {r}" for r in rules if r not in flat]
    if "a design conversation still open" not in pick2:
        problems.append(f"pick 2 doesn't name the open design conversation: {pick2}")
    print("\n".join(problems))
    sys.exit(1 if problems else 0)
    EOF
    ```
    CHECKS
    uv run --quiet --script scripts/sdlc.py accept 508 | uv run --group dev python -c "import json,sys; d=json.load(sys.stdin); [print(c['name'], c['passed'], c['output'][-500:]) for c in d['checks']]"
Exit: 0
Output:
    The order of picks True
    orienting.md trimmed True
    Build's side files True
    Land's side files True
    Side files are read whole True
    The WAITs are unchanged True
    Frontmatter unchanged True
    Every command said once True
    No assertion lost True
    The skills say the hook prints it True
    No doc says the hook points True
    The rules for conversations False ule missing: A thread with nothing drafted is no pick
    rule missing: offers to file it as a seed
    rule missing: What a conversation settles is written down as soon as it is settled
    rule missing: in the seed's draft folder (its `notes.md`)
    rule missing: proposed for its register entry through `/sdlc:idea`
    pick 2 doesn't name the open design conversation: A running change waits on the person: a blocking decision, a stop the supervisor can't mend, or a drafted spec or build question awaiting its yes.

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py accept 508
Exit: 0
Output:
          "command": "! git grep -n -e \"points the session back\" -e \"points a session back\" -e \"prints the path of \\`prompts/orienting.md\\`\" -e \"when the factory's hook names it\" -e \"the file's path and the open instructions\" -- . '
          "exit": 0,
          "passed": true,
          "seconds": 0.2,
          "left": [],
          "output": ""
        },
        {
          "name": "The rules for conversations",
          "command": "uv run --quiet --group dev python - <<'EOF'\nimport re\nimport sys\nfrom pathlib import Path\n\ntext = Path(\"plugins/factory/prompts/orienting.md\").read_text(encoding=\"utf-8\")\npart = text.split(\"### The order of pick
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 4

Command:
    uv run --group dev pytest -q tests/test_supervisor.py::test_the_hook_prints_orienting_and_is_silent_in_an_agents_session
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.92s

### Call 5

Command:
    grep -n "R1[0-7]\|checks.md\|As built" .sdlc/work/508-supervisor-reads-less/plan.md | head -40; git grep -n -i "design conversation\|current conversation\|order of picks" -- README.md docs plugins/factory/README.md | head
Exit: 0
Output:
    62:3. **`retro`'s `factory_skills` (R10).** The test first (red on a missing key), then
    65:4. **Build's split (R1, R3, R4, R5, R6, R7, R15).** Move each branch into its side file, one file
    67:   Then the checks.md sections for build, and the tests in the R9 list that read build's text,
    69:5. **Land's split (R2, R3, R4–R6, R15).** The same for `cases.md` and `resume.md`.
    72:7. **Docs (R16).** Each doc that says the hook names or points, reworded; `prose` lines name
    75:### As built: where the build departs from the plan and the spec's Design
    102:- R1, R2: `test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate` (unchanged) and checks.md
    104:- R3: checks.md *Side files are read whole*.
    105:- R4: checks.md *The WAITs are unchanged*.
    106:- R5: checks.md *Frontmatter unchanged*.
    107:- R6: checks.md *Every command said once*, plus the unchanged rule tests.
    110:- R9: the R9 test files green; checks.md *No assertion lost*.
    111:- R10: `tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play`, and
    113:- R11: checks.md *The order of picks*.
    114:- R12: checks.md *orienting.md trimmed*.
    115:- R13, R14: `tests/test_supervisor.py::test_the_hook_prints_orienting_and_is_silent_in_an_agents_session`.
    116:- R15: checks.md *The skills say the hook prints it*.
    117:- R16: checks.md *No doc says the hook points*, and `test_the_factory_has_one_hook_after_a_summary`.
    118:- R17: `factory.py check 508` (the whole gate).
    docs/FEATURES.md:83:- **`orienting`**: the supervisor's own prompt, `plugins/factory/prompts/orienting.md`, which the build and land skills name and no agent is sent: what to read, the order of picks, one change or several, landing now or w

### Call 6

Command:
    sed -n 18,24p .sdlc/work/508-supervisor-reads-less/plan.md && sed -n 45,49p .sdlc/work/508-supervisor-reads-less/plan.md && sed -n 112,120p .sdlc/work/508-supervisor-reads-less/plan.md
Exit: 0
Output:
      docstring and the `SESSION_PROMPTS` comment say it prints the file (R16).
    - `plugins/factory/prompts/orienting.md`: *The order of picks* rewritten as four groups and ten
      picks with four rules (R11); *Recording instructions* gone, *How to check* cut to what the build
      skill doesn't say plus a pointer to `skills/build/words.md`, the example update gone, *Status is
      one input*, the opening note and *After a summary* reworded (R12).
    - `plugins/factory/skills/build/SKILL.md`: the branches moved out, each replaced by a pointer
        `test_holding.py`, `test_land.py`, `test_factory_decisions.py`: each assertion on moved text
        reads the skill whole (a local `_skill_text()` copy) or the side file it moved to (R9).
    - `.sdlc/work/508-supervisor-reads-less/checks.md` (new): the acceptance checks R1 to R6, R11,
      R12, R15, R16 and R9's assertion count name.

      `test_prose_counts_each_of_the_plugins_skills` unchanged.
    - R11: checks.md *The order of picks*.
    - R12: checks.md *orienting.md trimmed*.
    - R13, R14: `tests/test_supervisor.py::test_the_hook_prints_orienting_and_is_silent_in_an_agents_session`.
    - R15: checks.md *The skills say the hook prints it*.
    - R16: checks.md *No doc says the hook points*, and `test_the_factory_has_one_hook_after_a_summary`.
    - R17: `factory.py check 508` (the whole gate).

    ## Rollback

### Call 7

Command:
    sed -n 70,76p .sdlc/work/508-supervisor-reads-less/plan.md
Exit: 0
Output:
    6. **Budgets (R8).** Measure the two `SKILL.md` files, set each ceiling to the next 500 bytes
       above, write the test, prove it fails with the ceiling lowered.
    7. **Docs (R16).** Each doc that says the hook names or points, reworded; `prose` lines name
       `factory_skills`; the *No doc says the hook points* check.

    ### As built: where the build departs from the plan and the spec's Design

### Call 8

Command:
    git grep -ln "orienting.md" -- tests
Exit: 0
Output:
    tests/test_skills.py
    tests/test_supervisor.py

### Call 9

Command:
    uv run --group dev pytest -q tests/test_supervisor.py tests/test_skills.py
Exit: 0
Output:
    ........................................................................ [ 11%]
    ........................................................................ [ 23%]
    ........................................................................ [ 34%]
    ........................................................................ [ 46%]
    ........................................................................ [ 57%]
    ........................................................................ [ 69%]
    ........................................................................ [ 80%]
    ........................................................................ [ 92%]
    ..................................................                       [100%]
    626 passed in 12.28s

