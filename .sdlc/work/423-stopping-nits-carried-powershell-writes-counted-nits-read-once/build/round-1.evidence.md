# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f0a1e6ea-d993-4180-85a3-1fe716e5dd74
Task: build

### Call 1

Command:
    cd .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once && ls -la && cat intent.md spec.md && cat plan.md
Exit: 1
Output:
      its trailer format is extended, never redefined; the agents' briefs share pinned wording.

    ## Constraints

    - No new trailer or record; `shell_edits=` keeps its meaning, only more complete.
    - The guard's decisions don't change.

    ## Open questions

    - None.

    ## Approach

    Add one clause to the approver's and arbiter's briefs, in the same words, that a nit predicting a
    stop is never minor and goes to `notes.md`; pin it with the brief-wording test. Extend `_shell()`'s
    PowerShell branch with the four cmdlets and their unambiguous aliases, with tests. In
    `cmd_open_seed()`, read `sdlc.py nits` once and hand the result to `_group_closed()` and
    `beyond_refusals()`, with a test counting the call.
    Nits taken in: 2026-12-17-9.
    cat: spec.md: No such file or directory

### Call 2

Command:
    ls .sdlc/work/423-*/runs; grep -n "_shell\b\|def _shell\|shell_edits\|Set-Content\|PowerShell" scripts/metrics.py | head -50
Exit: 0
Output:
    builder.sessions
    machine-use.jsonl
    machine-waits.jsonl
    68:`shell_edits=` its shell commands (`SHELL_TOOLS`: `Bash`, or `PowerShell`, 330) that write a file
    69:by a named shape (`_shell()`), `bg=` those that went to the background (a result's
    92:`Bash:git:push`, `PowerShell:git:push`. It is written as an `Sdlc-Prompt` line and `prompts=`; a
    287:# The shell tools a session may be given (330): `Bash`, or `PowerShell` where it is the primary
    289:SHELL_TOOLS = ("Bash", "PowerShell")
    623:BEHAVIOURS = ("edits", "shell_edits", "bg", "tool_errors", "test_runs", "broke")
    646:            writes, bg, test = _shell(str(inp.get("command") or ""), check)
    648:                count["shell_edits"] += 1
    774:    `PowerShell:sdlc.py:accept`, `Edit`, or `unknown` for what can't be read."""
    858:def _shell(command: str, check: str | None) -> tuple[bool, bool, bool]:
    859:    """What a shell command did (`Bash` or `PowerShell`), by its shape alone: whether it wrote a
    863:    `TEST_RUNNERS`). Each is a lower bound: a shape not named is missed, PowerShell's own cmdlets
    864:    that write (`Set-Content`, `Out-File`) among them."""

### Call 3

Command:
    sed -n 55,80p scripts/metrics.py; sed -n 820,900p scripts/metrics.py; grep -n "WRITE_SHAPES\|_WRITES\|WRITES =" scripts/metrics.py
Exit: 0
Output:
                    writes = writes or bool(SCRIPT_WRITES.search(rest[rest.index("-c") + 1]))
                elif (
                    program in ("tee", "patch")
                    or (program == "git" and _subcommand(rest) == "apply")
                    or (program in ("sed", "perl") and any(
                        re.match(r"^-[A-Za-z]*i", w) or w == "--in-place" for w in rest
                    ))
                ):  # fmt: skip
                    writes = True
                two = f"{program} {rest[0]}" if rest else program
                test = test or program in TEST_RUNNERS or two in TEST_RUNNERS
        # Quoted text is never a redirect: its shell characters are neutralised, its quotes dropped.
        bare = QUOTED_RE.sub(lambda m: re.sub(r"[<>|;&\s]", "_", m.group(0)[1:-1]) or "_", shell)
        for target in REDIRECT_RE.findall(bare):
            if target and not target.startswith(SCRATCH):
                writes = True
        # A lone `&` anywhere: never `&&`, `>&`, `<&`, `&>`, `|&` or an escaped `\&`.
    825:SCRIPT_WRITES = re.compile(
    875:            writes = writes or bool(SCRIPT_WRITES.search(m.group(3)))
    884:                writes = writes or bool(SCRIPT_WRITES.search(rest[rest.index("-c") + 1]))

### Call 4

Command:
    grep -n "def _segments" -A25 scripts/metrics.py; grep -rn "_shell(" tests/*.py | head -30
Exit: 0
Output:
    812-# Test runners by program, or program and subcommand, looked up past `uv run`, `npx` and kin.
    813-TEST_RUNNERS = (
    814-    "pytest", "tox", "nox", "jest", "vitest", "mocha", "rspec",
    815-    "go test", "cargo test", "npm test", "pnpm test", "yarn test", "make test",
    816-)  # fmt: skip
    817-# A run that couldn't even parse or import the code: `broke=` once an edit came before it.
    818-BROKE_RE = re.compile(
    819-    r"SyntaxError|IndentationError|ImportError|ModuleNotFoundError|ERROR collecting|"
    820-    r"Cannot find module|syntax error"
    821-)
    822-# Where a redirect writes nothing the change keeps.
    tests/test_evidence_record.py:1462:def test_the_behaviour_brief_cites_only_what_ran_in_a_shell() -> None:
    tests/test_hand_gate.py:474:    def no_shell(command: str) -> list[str]:
    tests/test_metrics.py:1627:    assert metrics._shell(command, None)[0] is writes
    tests/test_metrics.py:1656:    assert metrics._shell(command, check)[2] is test
    tests/test_metrics.py:1669:    assert metrics._shell(command, None)[1] is bg
    tests/test_metrics.py:1811:    background runs and test runs counted by `_shell()` as a `Bash` call's, and its run of the
    tests/test_machine.py:1658:def test_a_script_runs_in_the_bash_tools_shell(monkeypatch, env, shell) -> None:
    tests/test_machine.py:1665:    assert factory._agent_shell("x") == [shell, "-c", "x"]
    tests/test_machine.py:1930:        if list(argv[:2]) != list(factory._agent_shell("x")[:2]) or "CHECK" not in argv[-1]:

### Call 5

Command:
    sed -n 1580,1630p tests/test_metrics.py
Exit: 0
Output:
            ("python3 -c \"from pathlib import Path; Path('a').write_text('x')\"", True),
            ("uv run python -c \"open('a', 'w').write('x')\"", True),
            ("python3 - <<'EOF'\nimport pathlib\npathlib.Path('a').write_text('x')\nEOF", True),
            ("cat > lib.py <<'EOF'\nx = 1\nEOF", True),
            ("pytest -q 2>&1 | tail", False),
            ("make > /dev/null", False),
            ("echo x > /tmp/scratch.txt", False),
            ('echo x > "$TMPDIR/scratch.txt"', False),
            ("grep '>' lib.py", False),
            ("sed -n '1,5p' lib.py", False),
            ("python3 -c \"print(open('lib.py').read())\"", False),
            ("cat <<'EOF'\nx > y\nEOF", False),
        ],
    )
    def test_a_shell_edit_is_known_by_its_command(command: str, writes: bool) -> None:
        """R3: a `Bash` command writes a file by the named shapes alone."""
        assert metrics._shell(command, None)[0] is writes


    @pytest.mark.parametrize(

### Call 6

Command:
    grep -n "_shell\|metrics\." scripts/guard.py | head; grep -n "def _group_closed\|def beyond_refusals\|def cmd_open_seed" -A40 plugins/factory/scripts/factory.py | grep -n "nits\|def \|_group_closed\|beyond_refusals" 
Exit: 0
Output:
    7:11473-    beyond = nits_beyond(folder, tier)
    10:11476-    code, data, said = _sdlc(["nits"], main)
    12:11478-        return beyond, [f"sdlc.py nits couldn't be read: {said.strip()[-300:] or f'exit {code}'}"]
    13:11479-    held = {n.get("id"): n.get("building") or n.get("taken_by") for n in data.get("nits") or []}
    22:11488-def _group_has_nit(folder: Path) -> bool:
    29:11495-def missing_waits(folder: Path, seeds: dict) -> list[str]:
    41:11507-def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
    43:11720:def _group_closed(main: Path, group: list[dict]) -> list[str]:
    45:11722-    as `seed` says it (`not_open()`), or a nit an open change took (`_seed_nits()`, read only
    54:11731-    nits = [e["id"] for e in group if e["kind"] == "nit"]
    55:11732-    if nits:
    56:11733-        free, why = _seed_nits(main)
    59:11736-            for i in nits if i not in free
    64:11741-def _shown_setup(folder: Path) -> str | None:
    73:11750-def _listed_value(ids: list[str]) -> str:
    79:11756:def cmd_open_seed(root: Path, seed: str) -> int:
    84:11761-    (`_group_closed()`), or a nit its drafts take in beyond the group is no longer free
    85:11762-    (`beyond_refusals()`, 412). Then `sdlc.py new` makes the change (its worktree, branch and,
    113:11790-            out["refusals"] += _group_closed(main, _group_of(folder))
    116:11793-            out["refusals"] += beyond_refusals(main, folder, int(meta["tier"]), seed)[1]

### Call 7

Command:
    sed -n 11460,11490p plugins/factory/scripts/factory.py; sed -n 11715,11800p plugins/factory/scripts/factory.py; grep -n "def _seed_nits" -A25 plugins/factory/scripts/factory.py; grep -n "beyond_refusals(\|_group_closed(\|_seed_nits(" plugins/factory/scripts/*.py tests/*.py
Exit: 0
Output:
    11003-    `taken_by` both null), not in `exclude`, with a path that is a file `holding.named_paths()`
    11004-    reads in `texts` on `base`, sits under a directory it reads, or is a directory holding one;
    11005-    each with its id, title, theme, cost, value and paths, in the register's order. `sdlc.py nits`
    11006-    is read once, and only when `texts` name a path. ([], why) when it can't be read: never a
    11007-    stop."""
    11008-    files, dirs = holding.named_paths(holding._tracked(main, base), texts) if base else ((), ())
    11009-    named = set(files) | set(dirs)
    11010-    if not named:
    11011-        return [], None
    plugins/factory/scripts/factory.py:10986:def _seed_nits(main: Path) -> tuple[list[str], str | None]:
    plugins/factory/scripts/factory.py:11154:    free_nits, why_nits = _seed_nits(main) if nits and not out["refusals"] else ([], None)
    plugins/factory/scripts/factory.py:11467:def beyond_refusals(main: Path, folder: Path, tier: int, seed: str) -> tuple[list[str], list[str]]:
    plugins/factory/scripts/factory.py:11552:    beyond, held = beyond_refusals(main, folder, tier, seed) if not refusals else ([], [])
    plugins/factory/scripts/factory.py:11720:def _group_closed(main: Path, group: list[dict]) -> list[str]:
    plugins/factory/scripts/factory.py:11722:    as `seed` says it (`not_open()`), or a nit an open change took (`_seed_nits()`, read only
    plugins/factory/scripts/factory.py:11733:        free, why = _seed_nits(main)
    plugins/factory/scripts/factory.py:11761:    (`_group_closed()`), or a nit its drafts take in beyond the group is no longer free
    plugins/factory/scripts/factory.py:11762:    (`beyond_refusals()`, 412). Then `sdlc.py new` makes the change (its worktree, branch and,
    plugins/factory/scripts/factory.py:11790:            out["refusals"] += _group_closed(main, _group_of(folder))
    plugins/factory/scripts/factory.py:11793:            out["refusals"] += beyond_refusals(main, folder, int(meta["tier"]), seed)[1]

### Call 8

Command:
    grep -rn "\"nits\"\]\|'nits'\|== \[\"nits\"\]\|argv\[:1\] == \[\"nits\"\]" tests/*.py | head -20; grep -rln "open_seed\|open-seed" tests/ | head
Exit: 0
Output:
    tests/test_factory_loop.py:1202:    land["reviews"]["code"]["nits"] = [
    tests/test_factory_seed.py:302:    assert (out["idea"], out["fixes"], out["nits"]) == ([IDEA, FILED], [], [])
    tests/test_factory_seed.py:323:    assert (out["idea"], out["fixes"], out["nits"], out["closes"]) == ([], [], [NIT, NIT_2], [])
    tests/test_factory_seed.py:929:    nits = ", ".join(out["nits"])
    tests/test_factory_seed.py:1015:    assert spy.ran == ["status", "nits"], spy.ran
    tests/test_next_up.py:151:    assert [i["rule"] for i in _next(root)["items"]] == ["nits"]
    tests/test_preflight.py:164:    assert [n["id"] for n in out["nits"]["nits"]] == ["2026-10-04-1"]
    tests/test_nits.py:121:    assert code == 0 and out["nits"] == [] and out["problems"] == []
    tests/test_nits.py:143:    found = [p for p in sdlc.analyze(root)["problems"] if p["kind"] == "nits"]
    tests/test_nits.py:158:    assert code == 0 and [n["id"] for n in out["nits"]] == ["2026-10-04-1", "2026-10-10-1"]
    tests/test_nits.py:160:    assert [n["id"] for n in out["nits"]] == ["2026-10-20-1"]
    tests/test_nits.py:161:    assert all(isinstance(n["age_days"], int) for n in out["nits"])
    tests/test_nits.py:175:    assert code == 0 and [n["id"] for n in out["nits"]] == ["2026-10-20-1"]
    tests/test_nits.py:189:    assert out["nits"] == got
    tests/test_nits.py:191:    assert sdlc.retro.retro(empty, sdlc.load_config(empty)[0])["nits"] == {"open": 0, "themes": {}}
    tests/test_nits.py:228:    assert [(n["id"], n["building"]) for n in out["nits"]] == [
    tests/test_nits.py:252:    assert [(n["id"], n["building"], n["taken_by"]) for n in out["nits"]] == [
    tests/test_land.py:3637:    assert entry["nits"] == [TERSE_FILED]
    tests/test_board.py
    tests/test_factory_seed.py

### Call 9

Command:
    sed -n 960,1030p tests/test_factory_seed.py; grep -n "beyond\|def test.*open.*nit\|class .*Spy\|def _spy\|spy =" tests/test_factory_seed.py | head -40
Exit: 0
Output:
        return f'[commands]\nworktree_setup = "{command}"\n'


    @needs_uv
    def test_worktree_setup_runs_once_after_new_and_never_before_the_yes(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """285 R10: no step before the yes runs the setup; `open-seed` runs it once from the main
        checkout, its placeholders filled, and a rerun after a stop past `new` never runs it again,
    943:class SdlcSpy:
    987:    spy = SdlcSpy()
    1011:    spy = SdlcSpy()
    1109:    spy = SdlcSpy()
    1732:def test_seed_offers_the_open_nits_on_the_entries_paths(tmp_path, capsys) -> None:
    1767:def test_seed_question_names_the_nits_taken_in_beyond_the_group(tmp_path, capsys, tier) -> None:
    1800:def test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start(
    1803:    """412: `start` passes drafts that take in a free nit beyond the group; another change claims
    1829:def test_nits_beyond_reads_a_tier_2_intents_approach_too(tmp_path) -> None:
    1846:    assert factory.nits_beyond(folder, 2) == [N_FILE, N_UNDER]
    1847:    assert factory.nits_beyond(folder, 1) == [N_UNDER]

### Call 10

Command:
    sed -n 940,958p tests/test_factory_seed.py; sed -n 1700,1830p tests/test_factory_seed.py
Exit: 0
Output:
        ran = []
        real_sdlc = factory._sdlc

        def sdlc_spy(args, cwd):
            ran.append(args[0])
            return real_sdlc(args, cwd)

        monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
        code, out = _run(capsys, factory.cmd_open_seed, root, O_IDEA)
        assert code == 1, out
        [why] = [r for r in out["refusals"] if N_TAKEN in r]
        assert "009-keep-drafts" in why and f"start {O_IDEA}" in why, why
        assert "new" not in ran, ran
        assert _git_state(root) == git and _tree(root) == files
        assert not (folder / "opened").exists()


    @pytest.mark.portable
    def test_nits_beyond_reads_a_tier_2_intents_approach_too(tmp_path) -> None:
        """371 R13, R14: a Tier 2's ids taken in on the intent's Approach line, which the landing

### Call 11

Command:
    cd plugins/factory/agents && grep -n "minor\|notes.md\|nit" approver.md arbiter.md
Exit: 0
Output:
    approver.md:3:description: Reads one change's spec, plan, diff, every review round and notes.md after the factory's last round, and recommends READY or ESCALATE with the reasons, for the person who decides at the landing (/sdlc-factory:land
    approver.md:21:`reviews/round-N/*.md` in order, and `notes.md`: its unticked `- [ ]` lines include what the last
    approver.md:38:all `VERDICT: PASS` or what is left is minor and written down in `notes.md`, and nothing in the
    approver.md:127:  `- IMPACT: <major|minor|patch|none> — <why>`: what someone holding the previous release has to do
    approver.md:128:  differently (`major`), can newly do (`minor`), merely gets better (`patch`), or `none` when
    approver.md:131:- **Each undone item's disposition**, one line per unticked `- [ ]` item in `notes.md`, its text
    approver.md:141:  `- UNDONE: <item text> → nit: <path>[, <path>…]: <title> {<theme> <cost> <value>}` rather
    approver.md:143:  take in, weighed as a reviewer weighs a nit, its cost `S` or `M` and its value `med` or `low`:
    approver.md:144:  it is filed as a `[nit]`, offered to the next change on its paths. One with no path, no weights,

### Call 12

Command:
    cd <path-to-clone>/.claude/worktrees/423-stopping-nits-carried-powershell-writes-counted-nits-read-once && sed -n 15,50p plugins/factory/agents/approver.md; echo ====; cat plugins/factory/agents/arbiter.md
Exit: 0
Output:
    - it's in `repeats` and nothing new shows it: say which earlier answer settled it.

    When in doubt, read more before you decide; a dropped change that was real is worse than a kept one
    that wasn't, since a dropped change gets no second review at `/sdlc-factory:land`, whose question
    stands on the factory's rounds; only a change shipped by hand is reviewed again, at `/sdlc:ship`.

    ## What you return

    One line per change, every change exactly once: its role, then its id, then the change in your
    own words, short:

    ```
    - KEPT: code: C1: src/drafts.py:42: the save writes twice
    - DROPPED: security: C2: src/drafts.py:10: token logged — the line logs the draft id, not a token
    ```

    Write each line as plain text, exactly in that shape: no bold or other emphasis around `KEPT:` or
    `DROPPED:`, which the script can't read. The id is how `factory.py` knows which change you answered:
    one it doesn't know, or another role's, is a stop. A dropped line's reason follows the last ` — `.
    Then `## Notes`: what you ran, and anything you were unsure of and what would settle it.

### Call 13

Command:
    grep -rn "arbiter.md" tests/*.py | head -20
Exit: 0
Output:
    tests/test_factory_agent.py:412:    files = [*sorted(agents.glob("reviewer-*.md")), agents / "arbiter.md"]
    tests/test_factory_decisions.py:284:    "  - NOTICE lists `agents/arbiter.md`.\n"
    tests/test_factory_decisions.py:294:    "`agents/arbiter.md`. Going ahead with all of it."

### Call 14

Command:
    sed -n 380,460p tests/test_factory_agent.py; grep -n "approver.md\|_brief\|SHARED\|same words" tests/test_factory_agent.py | head -30
Exit: 0
Output:
        """140 R6: `preamble()`'s cases as they stood, each read as its answer where it stands, the
        prose kept in the file, with no mend; a reply with no verdict is still a stop, mended (301)."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _round(root, 1)
        reply = folder / "reviews" / "round-1" / "code.md"
        text = "Both kept changes are in the code.\n\nVERDICT: PASS\n"
        reply.write_text(text, encoding="utf-8")
        out = _verdicts(root, capsys)
        assert out["next"] == "approve" and not out["problems"], out
        assert reply.read_text(encoding="utf-8") == text, "read in place, never rewritten"
        reply.write_text("Status: reviewed\nVERDICT: CHANGES\n- CHANGE: code fix 1\n", "utf-8")
        out = _verdicts(root, capsys)
        assert out["next"] == "arbitrate" and out["rounds"][0]["reviews"]["code"]["changes"] == [
            "code fix 1"
        ], out
        reply.write_text("VERDICT: PASS\n", encoding="utf-8")
        decision = folder / "decision.md"
        decision.write_text("I read every round.\n\nDECISION: READY\n", encoding="utf-8")
        out = _verdicts(root, capsys)

### Call 15

Command:
    grep -rln "approver.md\|\"approver\.md\"\|/ \"approver" tests/ ; grep -rn "approver.md\"\|agents\" / \"approver" tests/*.py | head
Exit: 0
Output:
    tests/test_factory_agent.py
    tests/test_archive.py
    tests/test_factory_decisions.py
    tests/test_skills.py
    tests/test_land.py
    tests/test_archive.py:655:            ["agents/reviewer.md", "plugins/factory/agents/approver.md"],
    tests/test_land.py:3135:    approver = (ROOT / "plugins" / "factory" / "agents" / "approver.md").read_text(encoding="utf-8")
    tests/test_land.py:3346:    approver = (ROOT / "plugins" / "factory" / "agents" / "approver.md").read_text(encoding="utf-8")
    tests/test_skills.py:1673:    approver = (FACTORY / "agents" / "approver.md").read_text(encoding="utf-8")
    tests/test_skills.py:2023:    approver = (FACTORY / "agents" / "approver.md").read_text(encoding="utf-8")
    tests/test_skills.py:2042:        "approver": FACTORY / "agents" / "approver.md",
    tests/test_skills.py:2069:    flat = " ".join((FACTORY / "agents" / "approver.md").read_text(encoding="utf-8").split())
    tests/test_skills.py:2080:    flat = " ".join((FACTORY / "agents" / "approver.md").read_text(encoding="utf-8").split())
    tests/test_skills.py:2112:    flat = " ".join((FACTORY / "agents" / "approver.md").read_text(encoding="utf-8").split())
    tests/test_skills.py:2125:    flat = " ".join((FACTORY / "agents" / "approver.md").read_text(encoding="utf-8").split())

### Call 16

Command:
    sed -n 2015,2140p tests/test_skills.py
Exit: 0
Output:
    def test_the_approver_raises_a_look_only_for_what_no_one_approved() -> None:
        """182: a published interface the approved spec's Contracts touched or the person's answers
        already cover is named for ship, not filed as a look; the kinds that stay looks stay; each
        look's reason starts with what to look at."""
        flat = " ".join((FACTORY / "agents" / "approver.md").read_text(encoding="utf-8").split())
        assert "*Contracts touched*" in flat and "under *For the person at ship*" in flat
        assert "no ledger line and no ESCALATE on that ground alone" in flat
        assert (
            "A Critical or High finding still open, a disagreement, a departure from the spec, a "
            "requirement with neither a test that would fail without it nor a `checks.md` check that "
            "proves it (only a revert could fail it), a destructive operation and a secret stay looks"
            in flat
        )
        assert "`- ESCALATED: look: <what to look at> — <why>`" in flat


    def test_decide_names_what_a_look_asks_to_see() -> None:
        """182: decide's look question names the look's target and says what each answer records."""
        flat = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
        assert "names what to look at" in flat and "the reason's text before ` — `" in flat

### Call 17

Command:
    sed -n 115,175p plugins/factory/agents/approver.md
Exit: 0
Output:
      guess a word: with none that fits, carry it as a seed. A word that isn't the doc's, no paths, or
      a bug on any other item keeps the change out of the landing, for `/sdlc:ship`. Use
      `- UNDONE: <item text> → nit: <path>[, <path>…]: <title> {<theme> <cost> <value>}` rather
      than `→ seed:` for a small, local fix on named paths that a later change on those paths can
      take in, weighed as a reviewer weighs a nit, its cost `S` or `M` and its value `med` or `low`:
      it is filed as a `[nit]`, offered to the next change on its paths. One with no path, no weights,
      or weights outside those is carried as a seed, saying why. A long line may
      wrap onto lines indented under it, its `→` and disposition among them: they are read joined with
      single spaces, up to the first line that isn't indented deeper or starts `- UNDONE:` or
      `- RECOVER:`. `/sdlc-factory:land` shows them in its question and writes them on the person's yes; an item
      with no line is carried as a seed titled by its own text, never dropped or filed as a bug.
    - **How to recover**, when the prompt names irreversible paths the diff touches: one line per path
      or group, `- RECOVER: <path or glob>: <the way back>`, the command that reverses it or
      `fix forward:` and what the follow-up change would do. The subject is a path, a directory ending
      in `/`, a glob, a comma-separated list of them, or a brace list (`skills/{intent,spec}/SKILL.md`);
      a `(…)` note after one is ignored. A way back that takes steps ends its line with a colon and
      gives them as a list indented under it, each step on its own line; every indented line is shown
      and committed with the item. Start from `plan.md`'s Rollback, checked against the paths actually
      touched. It goes into the commit as `How to recover:`; a path with no item, or an item whose
      subject covers none of the paths, keeps the change out of the landing, for `/sdlc:ship`.

### Call 18

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_a_nit_that_predicts_a_stop_is_never_minor 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_a_nit_that_predicts_a_stop_is_never_minor
    1 failed in 1.27s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_a_nit_that_predicts_a_stop_is_never_minor
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 32.29s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command 2>&1 | tail -12
Exit: 0
Output:
    tests/test_metrics.py:1641: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[Set-Content -Path lib.py -Value 'x = 1'-True]
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[set-content lib.py 'x = 1'-True]
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command['x' | Out-File -FilePath notes.txt -Encoding utf8-True]
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[Add-Content notes.txt 'more'-True]
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[ac notes.txt 'more'-True]
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[New-Item -ItemType File -Path notes.txt-True]
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[New-Item notes.txt -Value 'x'-True]
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[ni notes.txt-True]
    8 failed, 24 passed in 0.55s

### Call 21

Command:
    cat > /tmp/423_edit.py <<'EOF'
    from pathlib import Path
    p = Path("scripts/metrics.py")
    t = p.read_text(encoding="utf-8")
    old_const = '''# `uv run`'s options that take a value, so the value isn't the program.'''
    new_const = '''# PowerShell's own cmdlets that write a file, and their aliases where no program shares them
    # (`sc` is `sc.exe` in PowerShell 7, so never read as `Set-Content`), matched case-insensitively.
    PS_WRITES = ("set-content", "out-file", "add-content", "ac", "new-item", "ni")
    # `uv run`'s options that take a value, so the value isn't the program.'''
    assert t.count(old_const) == 1
    t = t.replace(old_const, new_const)
    old_doc = '''    file (a redirect outside `SCRATCH`, `tee`, `sed -i`, `perl -i`, `patch`, `git apply`, or an
        inline interpreter script that writes), whether it went to the background (a lone `&`), and
        whether it ran tests (the host's check, the hand gate, the factory's `check`, or
        `TEST_RUNNERS`). Each is a lower bound: a shape not named is missed, PowerShell's own cmdlets
        that write (`Set-Content`, `Out-File`) among them."""'''
    new_doc = '''    file (a redirect outside `SCRATCH`, `tee`, `sed -i`, `perl -i`, `patch`, `git apply`, an
        inline interpreter script that writes, or a PowerShell cmdlet in `PS_WRITES`, `New-Item` but
        of a directory), whether it went to the background (a lone `&`), and whether it ran tests (the
        host's check, the hand gate, the factory's `check`, or `TEST_RUNNERS`). Each is a lower bound:
        a shape not named is missed."""'''
    assert t.count(old_doc) == 1
    t = t.replace(old_doc, new_doc)
    old_branch = '''            ):  # fmt: skip
                    writes = True
                two = f"{program} {rest[0]}" if rest else program'''
    new_branch = '''            ):  # fmt: skip
                    writes = True
                elif program.lower() in PS_WRITES:
                    # `-ItemType Directory` (or `-ItemType:Directory`) makes no file.
                    writes = writes or not any(
                        w.lower().rsplit(":", 1)[-1] == "directory" for w in rest
                    )
                two = f"{program} {rest[0]}" if rest else program'''
    assert t.count(old_branch) == 1
    t = t.replace(old_branch, new_branch)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    python3 /tmp/423_edit.py && uv run --group dev pytest -q tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command 2>&1 | tail -3
Exit: 1
Output:
    Traceback (most recent call last):
      File "/tmp/423_edit.py", line 36, in <module>
        p.write_text(t, encoding="utf-8", newline="\n")
    TypeError: write_text() got an unexpected keyword argument 'newline'

### Call 22

Command:
    uv run python /tmp/423_edit.py && uv run --group dev pytest -q tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command 2>&1 | tail -3
Exit: 0
Output:
    ................................                                         [100%]
    32 passed in 0.12s

### Call 23

Command:
    grep -rn "Set-Content\|Out-File" --include=*.md --include=*.py . | grep -v "^./tests/test_metrics.py\|\.claude/worktrees" | head
Exit: 0
Output:
    tests/test_metrics.py:1624:        ("Set-Content -Path lib.py -Value 'x = 1'", True),
    tests/test_metrics.py:1626:        ("'x' | Out-File -FilePath notes.txt -Encoding utf8", True),
    tests/test_guard.py:333:    here = "$body = @'\nthen run sdlc.py new x\n'@\nSet-Content notes.md $body"
    .sdlc/work/inbox.md:192:Left undone by 330-agents-shell-on-windows, carried forward when it landed: `metrics._shell()` misses PowerShell's own cmdlets that write a file (`Set-Content`, `Out-File`, `New-Item`, `Add-Content`): `shell_edits=`
    .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/plan.md:13:  unambiguous aliases (`Set-Content`/`sc`, `Out-File`, `Add-Content`/`ac`, `New-Item`/`ni` of a
    .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/intent.md:30:  `Set-Content`, `Out-File`, `New-Item` and `Add-Content`, so `shell_edits=` is only a lower bound on
    .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/intent.md:42:- `metrics._shell()` counts PowerShell's `Set-Content`, `Out-File`, `New-Item` (of a file) and
    scripts/metrics.py:832:# (`sc` is `sc.exe` in PowerShell 7, so never read as `Set-Content`), matched case-insensitively.

### Call 24

Command:
    uv run --group dev pytest -q -n 4 tests/test_guard.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 63%]
    ..........................................                               [100%]
    114 passed in 0.69s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start 2>&1 | tail -4
Exit: 0
Output:
    tests/test_factory_seed.py:1825: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start
    1 failed in 3.16s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start 2>&1 | grep -m3 "AssertionError\|assert"
Exit: 0
Output:
            assert code == 0, out
            assert code == 1, out
            assert "009-keep-drafts" in why and f"start {O_IDEA}" in why, why

### Call 27

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start 2>&1 | grep -B2 -A3 "^E "
Exit: 0
Output:
            # 423: the group's nit and the one beyond it are checked against one reading of `nits`.
    >       assert ran.count("nits") == 1, ran
    E       AssertionError: ['status', 'nits', 'nits']
    E       assert 2 == 1
    E        +  where 2 = <built-in method count of list object at 0x107209080>('nits')
    E        +    where <built-in method count of list object at 0x107209080> = ['status', 'nits', 'nits'].count

    tests/test_factory_seed.py:1825: AssertionError
    =========================== short test summary info ============================

### Call 28

Command:
    cat > /tmp/423_factory.py <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text(encoding="utf-8")

    def sub(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)

    sub('''def _seed_nits(main: Path) -> tuple[list[str], str | None]:
        """The ids of the register's nits no open change claims (`sdlc.py nits`'s `building` and
        `taken_by` both null), or why they can't be read."""
        code, data, said = _sdlc(["nits"], main)
    ''', '''def _nits_reader(main: Path):
        """One reading of `sdlc.py nits`, taken at the first call and kept for every later one, so
        two checks of one step share it (423)."""
        kept: list = []

        def read() -> tuple:
            if not kept:
                kept.append(_sdlc(["nits"], main))
            return kept[0]

        return read


    def _seed_nits(main: Path, read=None) -> tuple[list[str], str | None]:
        """The ids of the register's nits no open change claims (`sdlc.py nits`'s `building` and
        `taken_by` both null), or why they can't be read; from `read` (`_nits_reader()`) when
        given."""
        code, data, said = (read or _nits_reader(main))()
    ''')

    sub('''def beyond_refusals(main: Path, folder: Path, tier: int, seed: str) -> tuple[list[str], list[str]]:''',
    '''def beyond_refusals(
        main: Path, folder: Path, tier: int, seed: str, read=None
    ) -> tuple[list[str], list[str]]:''')
    sub('''    the same nit (412). `sdlc.py nits` is read only when the drafts take one in."""
        beyond = nits_beyond(folder, tier)
        if not beyond:
            return [], []
        code, data, said = _sdlc(["nits"], main)''',
    '''    the same nit (412). `sdlc.py nits` is read only when the drafts take one in, from `read`
        (`_nits_reader()`) when given."""
        beyond = nits_beyond(folder, tier)
        if not beyond:
            return [], []
        code, data, said = (read or _nits_reader(main))()''')

    sub('''def _group_closed(main: Path, group: list[dict]) -> list[str]:
        """Why the group can't open now: an idea or bug no longer among `status`'s open seeds, said
        as `seed` says it (`not_open()`), or a nit an open change took (`_seed_nits()`, read only
        when the group holds a nit)."""''',
    '''def _group_closed(main: Path, group: list[dict], read=None) -> list[str]:
        """Why the group can't open now: an idea or bug no longer among `status`'s open seeds, said
        as `seed` says it (`not_open()`), or a nit an open change took (`_seed_nits()`, read only
        when the group holds a nit, from `read` when given)."""''')
    sub('''        free, why = _seed_nits(main)
            found += [why] if why else [''',
    '''        free, why = _seed_nits(main, read)
            found += [why] if why else [''')

    sub('''    (`beyond_refusals()`, 412). Then `sdlc.py new` makes the change''',
    '''    (`beyond_refusals()`, 412), the two reading `sdlc.py nits` once between them (423). Then
        `sdlc.py new` makes the change''')
    sub('''        out["refusals"] = _shown_refusals(main, folder, seed, meta.get("tier"))
            if not out["refusals"]:
                out["refusals"] += _group_closed(main, _group_of(folder))
            if not out["refusals"] and meta.get("tier") in ("1", "2"):
                # A nit beyond the group claimed between `start`'s question and the yes (412).
                out["refusals"] += beyond_refusals(main, folder, int(meta["tier"]), seed)[1]''',
    '''        out["refusals"] = _shown_refusals(main, folder, seed, meta.get("tier"))
            nits = _nits_reader(main)
            if not out["refusals"]:
                out["refusals"] += _group_closed(main, _group_of(folder), nits)
            if not out["refusals"] and meta.get("tier") in ("1", "2"):
                # A nit beyond the group claimed between `start`'s question and the yes (412).
                out["refusals"] += beyond_refusals(main, folder, int(meta["tier"]), seed, nits)[1]''')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run python /tmp/423_factory.py && sed -n 11760,11775p plugins/factory/scripts/factory.py
Exit: 0
Output:
        try:
            shown = json.loads((folder / SEED_SHOWN).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
        return shown.get("setup") if isinstance(shown, dict) else None


    def _listed_value(ids: list[str]) -> str:
        """A frontmatter value as intent writes it: `[a, b]`."""
        return f"[{', '.join(ids)}]"


    @memo_call
    def cmd_open_seed(root: Path, seed: str) -> int:
        """After the person's yes, open seed group `seed` (its lead) as the change its drafts
        describe: refused, running nothing, under a live autopilot run (`autopilot_running()`), and,

### Call 29

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_seed.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [100%]
    72 passed in 23.83s

### Call 30

Command:
    uv run --group dev ruff check scripts/metrics.py plugins/factory/scripts/factory.py tests/test_metrics.py tests/test_skills.py tests/test_factory_seed.py && uv run --group dev ruff format --check scripts/metrics.py plugins/factory/scripts/factory.py tests/test_metrics.py tests/test_skills.py tests/test_factory_seed.py
Exit: 0
Output:
    All checks passed!
    5 files already formatted

### Call 31

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 423
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/plugins/factory. The plugin directory is the catalog that plugins are submitted to; thi

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 32

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command
Exit: 0
Output:
    ................................                                         [100%]
    32 passed in 0.17s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 2.81s

### Call 34

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/agents/approver.md
     M plugins/factory/agents/arbiter.md
     M plugins/factory/scripts/factory.py
     M scripts/metrics.py
     M tests/test_factory_seed.py
     M tests/test_metrics.py
     M tests/test_skills.py
    ?? .sdlc/work/423-stopping-nits-carried-powershell-writes-counted-nits-read-once/

