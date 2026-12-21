# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c5ccda79-240e-4de5-a1c0-eaa575472cac
Task: build

### Call 1

Command:
    ls .sdlc/work/517-retire-factory-spec/ && cat .sdlc/work/517-retire-factory-spec/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    517-retire-factory-spec: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/517-retire-factory-spec/
Exit: 0
Output:
    intent.md
    plan.md
    runs
    spec.md

### Call 3

Command:
    git status --short; git log --oneline -3; ls .sdlc/work/517-retire-factory-spec/runs; echo $SDLC_CPUS
Exit: 0
Output:
    ?? .sdlc/work/517-retire-factory-spec/
    aab61523 Close 512-product-doc-horizon
    86dd32d8 A Horizon section in the product doc for long-term ideas
    eef812fe Close 511-checks-know-their-base
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    1

### Call 4

Command:
    grep -rn "sdlc-factory:spec\b\|factory:spec[^-]" --include=* -r . 2>/dev/null | grep -v "^./.sdlc/work/517-retire-factory-spec\|^./.git/\|\.sdlc/retros/\|^./.sdlc/work/inbox.md" | grep -v "spec-writer" | head -80
Exit: 0
Output:
    .sdlc/work/517-retire-factory-spec/runs/spec-questions.md:6:- **Where do the board and `metrics.py` still name `sdlc-factory:spec`?** `scripts/board.py` lines 1367–1376 are next-step advice, so they change to `/sdlc-factory:build` (R6). `sc
    .sdlc/DIRECTION.md:171:None planned: 2.0.0 went out today. 2026-12-20-17, retiring `sdlc-factory:spec` and `lookup`,
    scripts/board.py:1370:                "answer the spec draft's question in the session running /sdlc-factory:spec "
    scripts/board.py:1375:            f"/sdlc-factory:spec {entry['id']} if its session ended"
    .sdlc/work/517-retire-factory-spec/intent.md:16:# 517 — Retire `sdlc-factory:spec`, and let a factory build change or drop a requirement on the person's answer
    .sdlc/work/517-retire-factory-spec/intent.md:25:- **A skill nobody runs.** `/sdlc-factory:spec` (`plugins/factory/skills/spec/`) hasn't run here
    .sdlc/work/517-retire-factory-spec/intent.md:42:- `/sdlc-factory:spec` is gone from the plugin, with a `.sdlc/deprecations.toml` entry pointing at
    .sdlc/work/517-retire-factory-spec/intent.md:73:- **Downstream:** hosts that installed the factory, whose sessions offer `/sdlc-factory:spec` today;
    .sdlc/work/517-retire-factory-spec/intent.md:98:- ~~Where does the board or `metrics.py` still name `sdlc-factory:spec`, and does each read history
    scripts/metrics.py:324:    "design": ("sdlc:spec", "sdlc-factory:spec"),
    scripts/metrics.py:335:    "sdlc-factory:spec": "design",
    scripts/metrics.py:359:    "sdlc-factory:spec": "last",
    scripts/metrics.py:1594:SPEC_SKILLS = ("sdlc:spec", "sdlc-factory:spec")
    .sdlc/work/517-retire-factory-spec/runs/spec-draft.md:9:# 517 — Retire `sdlc-factory:spec`, and let a factory build change or drop a requirement on the person's answer · spec
    .sdlc/work/517-retire-factory-spec/runs/spec-draft.md:20:R1. `plugins/factory/skills/spec/` is removed. Every test that was about that skill alone is removed or narrowed to the build skill: the factory's entry in `tests/test_skills.py`'s se
    .sdlc/work/517-retire-factory-spec/runs/spec-draft.md:24:R5. What history holds keeps reading. `scripts/metrics.py` keeps `sdlc-factory:spec` in `BY_HAND_OPENERS`, `SKILL_STAGE`, `GATES` and `SPEC_SKILLS`, with a comment saying the name is
    .sdlc/work/517-retire-factory-spec/runs/spec-draft.md:86:- **A skill's WAIT step** (SDLC.md: always Tier 2). Removing `/sdlc-factory:spec` removes one WAIT a host could use. The build skill's WAIT already covers the factory's spec draft, an
    .sdlc/work/517-retire-factory-spec/runs/spec-draft.md:87:- **A change to what something a host already has means** (SDLC.md: always Tier 2). Hosts with the factory installed stop being offered `/sdlc-factory:spec`. Nothing a host wrote chan
    .sdlc/work/517-retire-factory-spec/runs/spec-draft.md:100:- **A stub `sdlc-factory:spec` skill that only points to the build.** That is a shim with its own upkeep: a skill folder, `allowed-tools`, and a row in every skills test. It would al
    .sdlc/work/517-retire-factory-spec/runs/spec-draft.md:116:- For the person, optionally: in a host with the factory, a session's skill list no longer offers `/sdlc-factory:spec` once it reads this version. On a factory build whose builder ra

### Call 5

Command:
    cd plugins/factory/scripts && wc -l factory.py run_state.py autopilot.py && grep -n "MOVE_ANSWER_RE\|AMEND_ANSWER\|def amend_answers\|def move_answers\|def added_by\|def amend_spec\|def move_spec\|def cmd_amend\|def cli_amend\|def cmd_move\|def cli_move\|def requirement_items\|REQ_ITEM_RE\|REQ_ID_RE =\|STARTS\b\|def spec_question\|purpose == \"spec\"\|\"move\"\|\"amend\"\|OWED_WRITERS\|^STEPS" factory.py | head -80
Exit: 0
Output:
    7158:    if state["next"] != "amend":
    7177:    "amend",
    7181:def cli_amend(root: Path, args) -> int:
    7936:STEPS = (
    7937:    "build", "gate", "fix", "review", "arbitrate", "rework", "approve", "decide", "move",
    7938:    "amend", "upgrade", "spec", "parked", "direct", "precheck", "handback", "done", "stop",
    7940:OWED_WRITERS = (
    7941:    "agent", "gate", "check", "precheck", "tell", "move", "amend", "upgrade", "restart", "park",
    9568:        if state["next"] == "move":
    10181:        why := _unvouched_refusal(root, folder, folder / run_records.SESSION_STARTS)
    10490:    if why := _unvouched_refusal(main, run, run / run_records.SESSION_STARTS):
    10815:    elif (tier, stage) not in STARTS["build"]:
    10816:        allowed = " or ".join(f"tier {t} at stage: {s}" for t, s in sorted(STARTS["build"]))
    11360:    run_records.MACHINE_WAITS, run_records.MACHINE_USE, run_records.SESSION_STARTS,
    11561:    run_records.SESSION_STARTS,
    12119:        why := _unvouched_refusal(main, folder, folder / run_records.SESSION_STARTS)
    12761:    starts = folder / run_records.SESSION_STARTS
    12769:            _vouch(main, change, change / run_records.SESSION_STARTS, trusted)
    13535:    a `cmd_*` in-process takes none; and a command in `OWED_WRITERS`, or `verdicts --record`,
    13540:    owes = args.cmd in OWED_WRITERS or (args.cmd == "verdicts" and getattr(args, "record", False))

### Call 6

Command:
    grep -n "_moves\|_amends\|moving\|amending\|def early_stop\|moved\|def loop_state\|\"upgrade\"" run_state.py | head -60
Exit: 0
Output:
    380:        problems.append(f"HEAD moved from {head} to {tip}: no agent may commit")
    387:            "ship" if moved
    400:    elif out["moving"]:
    402:    elif out["amending"]:
    406:        out["next"] = "upgrade"
    508:def _moves(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
    509:    """The first move the person answered whose requirement still stands unmoved in `spec.md`, as
    514:    moving, problems = None, []
    524:        elif not found[0]["moved"] and moving is None:
    525:            moving = {"decision": d["id"], "requirement": req}
    526:    return moving, problems
    529:def _amends(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
    535:    amending, problems = None, []
    544:        elif amending is None:
    545:            amending = {"decision": d["id"], "words": d["words"]}
    546:    return amending, problems
    619:def early_stop(folder: Path, rounds: list[dict], first: int) -> tuple[list[str], list[str]]:
    638:    # A requirement the person already moved to Verification stops nothing (241 R16).
    641:    moved = {item["id"] for item in factory.requirement_items(text) if item["moved"]}
    642:    untestable = [u for u in untestable if (u.split(":", 1)[0].split() or [""])[0] not in moved]

### Call 7

Command:
    cd ../../.. && grep -n "def test.*amend\|def test.*move\|def test_only_the_persons\|def test_decided_waits\|def test_a_decided\|def test_.*untestable.*moved\|def test_.*trips_the_builder\|def test_autopilot_never_moves\|def test_tell_and_amend\|def test_the_build_skill_names\|def test_the_direction_part\|def test_.*table\|WRITERS =\|OWED_BY =" tests/*.py | head -60
Exit: 0
Output:
    tests/test_factory_loop.py:450:def test_record_writes_a_stop_and_removes_it_once_clear(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1430:def test_an_untestable_requirement_escalates_after_its_round(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1453:def test_an_empty_untestable_answer_is_no_requirement(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1817:def test_only_the_persons_answer_moves_a_requirement(tmp_path, ledger, moves) -> None:
    tests/test_factory_loop.py:1826:def test_a_decided_move_names_the_move_step(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1853:def test_a_move_the_spec_cannot_place_stops(tmp_path, capsys, spec, why) -> None:
    tests/test_factory_loop.py:1864:def test_move_edits_the_spec_exactly(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1892:def test_move_refuses_and_writes_nothing(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1918:def test_decided_waits_for_the_move(tmp_path, capsys, claude) -> None:
    tests/test_factory_loop.py:1935:def test_move_never_trips_the_builder_s_next_session(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_loop.py:1951:def test_an_untestable_line_for_a_moved_requirement_stops_nothing(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2034:def test_an_untestable_line_still_stops_beside_a_person_step(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2592:def test_only_the_persons_answer_amends_the_spec(tmp_path, ledger, amends) -> None:
    tests/test_factory_loop.py:2602:def test_a_decided_amendment_names_the_amend_step(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2628:def test_amend_adds_one_numbered_requirement_and_nothing_else(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2667:def test_amend_numbers_past_every_requirement(nits, k) -> None:
    tests/test_factory_loop.py:2681:def test_amend_rerun_adds_nothing(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2692:def test_amend_refuses_autopilots_line_and_tier_1(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2784:def test_a_decided_before_build_step_leaves_the_persons_steps(tmp_path, capsys, answer, listed):
    tests/test_factory_park.py:298:def test_a_stale_park_is_passed_over_and_removed(tmp_path, capsys, monkeypatch) -> None:

### Call 8

Command:
    sed -n 1,110p tests/test_factory_loop.py
Exit: 0
Output:
        """354: `[evidence] redact` is read from the base branch alone; unset, nothing is; a pattern
        that isn't a regular expression, or matches nothing at all, is a warning naming it and left
        out, the good ones kept; a change's own setting is ignored, with a warning."""
        root = _change(tmp_path)
        cfg, warnings = factory.load_config(root)
        assert cfg["evidence"] == {"redact": []} and factory.evidence_redact(root) == ()
        assert not [w for w in warnings if "evidence" in w], warnings
        base_redacts(root, HOST_PATTERN, "(unclosed", "x*")
        cfg, warnings = factory.load_config(root)
        assert cfg["evidence"] == {"redact": [HOST_PATTERN]}, cfg["evidence"]
        assert [p.pattern for p in factory.evidence_redact(root)] == [HOST_PATTERN]
        bad = [w for w in warnings if w.startswith("evidence.redact")]
        assert len(bad) == 2 and "'(unclosed'" in bad[0] and "'x*'" in bad[1], bad
        (root / ".sdlc" / "factory.toml").write_text("[evidence]\nredact = []\n", encoding="utf-8")
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "a change turns its own redaction off")
        cfg, warnings = factory.load_config(root)
        assert cfg["evidence"] == {"redact": [HOST_PATTERN]}, "never the change's own"
        assert any(w.startswith("evidence is read from the base branch") for w in warnings), warnings
        for table in ("redact = 'x'", "redact = [1]", "[evidence.redact]"):

### Call 9

Command:
    sed -n 1720,1760p tests/test_factory_loop.py; sed -n 2530,2560p tests/test_factory_loop.py
Exit: 0
Output:
        assert (out["next"], out["findings"]) == ("decide", want), out
        _git(root, "commit", "-q", "--allow-empty", "-m", "an agent committed")
        out = _verdicts(root, capsys, head="0000000")
        assert (out["next"], out["findings"]) == ("stop", want), out
        ledger = folder / "decisions.md"
        ledger.write_text(ledger.read_text().replace("- [ ] D1", "- [x] D1"), encoding="utf-8")
        assert _verdicts(root, capsys)["findings"] == []


    # ---------------------------------------------------------------- a requirement added (378)

    AMEND_Q = "R1 doesn't cover the archive page the person asked for. Add a requirement?"
    AMEND_WORDS = "The archive page lists drafts older than 30 days, and `test_archive` fails without."
    AMEND_LINE = (
        f"- [x] D1 (builder round 1, blocking): {AMEND_Q} → decided: add a requirement: {AMEND_WORDS}\n"
    )
    AMENDED_SPEC = MOVE_SPEC.replace(
        "`test_old_drafts` fails if one stays.\n\n## Design",
        f"`test_old_drafts` fails if one stays.\nR4. {AMEND_WORDS} (added by D1)\n\n## Design",
    )

### Call 10

Command:
    cd plugins/factory/scripts && grep -n "purpose" factory.py | sed -n 1,80p
Exit: 0
Output:
    5771:def fable_refusals(root: Path, purpose: str, stage: str | None, start: dict) -> list[str]:
    5778:    if purpose != "build":
    5780:                   f"{purpose}")  # fmt: skip
    6363:# nearest rank of its last `HISTORY_ROWS` runs, once `HISTORY_MIN` exist (R1). High on purpose:
    7965:# Each task's purpose, but those `purpose_of()` reads from the round (`ROUND_PURPOSE`).
    7971:    # A patch round's (456 R11): the purposes a build's rework, fix and mend already have.
    8064:# never a change's, so no change's purposes count it. The planner picks the next wave of seeds;
    9158:def purpose_of(
    9165:    `rework` after it. A row with no `task`, from before purposes, never matches. A run whose
    9203:    what `tagged` says it was for: its `purpose`, `task`, and `round` or `land` (`cmd_agent()`).
    10283:        purpose = purpose_of(task, role, rnd, first, land, cost_rows(folder))
    10284:        tagged = {"purpose": purpose, "task": task, **where}
    10518:                    {"purpose": "autopilot", "task": task}, effort=effort)  # fmt: skip
    12148:        tagged = {"purpose": purpose_of("spec", role, None, 1, None, cost_rows(folder)),
    12383:def cmd_seed_start(root: Path, seed: str, purpose: str, model: str | None = None) -> int:
    12391:    any purpose but a build, with no `entry.md` or no draft, a tier that isn't 1 or 2, no slug, a
    12408:    out: dict = {"seed": seed, "folder": folder.relative_to(main).as_posix(), "for": purpose,
    12424:    if purpose != "build":
    12425:        refusals.append(f"a seed starts only a build, not a {purpose}: /sdlc-factory:build {seed}")
    12441:        refusals += fable_refusals(main, purpose, None, out)

### Call 11

Command:
    grep -n "AUTOPILOT_MOVES\|AUTOPILOT_AMEND\|MOVE_ANSWER_RE\|AMEND_ANSWER_RE\|\"move\", \"amend\"\|\"move\"\|\"amend\"" autopilot.py | head; grep -n "def autopilot_answer" -A60 autopilot.py | grep -n "MOVE\|AMEND\|move\|amend" 
Exit: 0
Output:
    738:    if nxt in ("stop", "upgrade", "spec", "move", "amend"):
    739:        why = {"upgrade": factory.AUTOPILOT_UPGRADES, "move": factory.AUTOPILOT_MOVES,
    740:               "amend": factory.AUTOPILOT_AMENDS,

### Call 12

Command:
    sed -n 720,760p autopilot.py; grep -n "AUTOPILOT_MOVES\|AUTOPILOT_AMENDS\|AUTOPILOT_UPGRADES" factory.py
Exit: 0
Output:
        if nxt == "decide":
            return {**out, **answer_calls(main, name, tree, num, reading.get("pending") or [], True)}
        if nxt in ("handback", "done"):
            return {**out, **finish(main, name, mine, tree, num)}
        if nxt == "review":
            argvs = commands("review", num=num, roles=reading.get("missing"))
            out["results"] += run_all(main, argvs, tree, together=True)
            return out
        if nxt not in AUTOPILOT_STEPS:
            return {**out, "hold": f"the loop can't take the step {nxt!r}"}
        results = []
        for argv in commands(nxt, num=num, round="{round}"):
            if argv[0] == "snapshot":
                n = _round_of(results[-1]) if results else None
                argv = argv[:3] + [str(n or rnd or 1)]
    4412:AUTOPILOT_UPGRADES = (
    4416:AUTOPILOT_MOVES = "moving a requirement to Verification is the person's"
    4424:AUTOPILOT_AMENDS = "adding a requirement to the spec is the person's"
    4450:        return None, AUTOPILOT_UPGRADES
    4452:        return None, AUTOPILOT_MOVES

### Call 13

Command:
    cd ../../.. && sed -n 1600,1680p tests/test_autopilot.py; sed -n 3395,3440p tests/test_autopilot.py
Exit: 0
Output:
    @pytest.mark.parametrize("task", ["wave", "intent"])
    @pytest.mark.parametrize("redact", [True, False])
    def test_autopilots_replies_are_filed_redacted(tmp_path, capsys, monkeypatch, task, redact) -> None:
        """440: with the base branch's `[evidence] redact` set, the planner's `waves/wave-<n>.md` and
        the intent-writer's `intents/<seed>.md` hold no match of it, each written `<redacted>` as a
        change's reply is; with none set, the reply is filed as `_placeholders()` alone leaves it."""
        root = _repo(tmp_path, ENABLED + (REDACTS if redact else ""))
        reply = "Planned: Widget-7 first, then widget-42.\n"
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [reply], None, None))
        (_common(root) / factory.run_records.AUTOPILOT_STATE).write_text(
            '{"id": "run-1"}', encoding="utf-8"
        )
        run = root / factory.run_records.REPORTS / "autopilot" / "run-1"
        (run / "briefs").mkdir(parents=True)
        brief = "wave.md" if task == "wave" else f"intent-{S1}.md"
        (run / "briefs" / brief).write_text("Do it.\n", encoding="utf-8")
        with _under_lock(root, monkeypatch) as held:
            assert held
            seed = None if task == "wave" else S1

### Call 14

Command:
    ls plugins/factory/skills/build/ plugins/factory/skills/spec/; grep -n "amend\|move R\|\bmove\b" plugins/factory/skills/build/*.md | head -50
Exit: 0
Output:
    plugins/factory/skills/build/answers.md:18:its words (`done`, `not needed`, `upgrade to Tier 2`, `move R<n> to Verification`, an option
    plugins/factory/skills/build/answers.md:38:requirement the factory can't check goes to Verification (a builder offers it as `move R<n>
    plugins/factory/skills/build/answers.md:39:to Verification`), write their answer starting with exactly those words, `→ decided: move
    plugins/factory/skills/build/answers.md:41:names `move`. Only the person's answer moves a requirement, never an agent's question or your
    plugins/factory/skills/build/answers.md:48:run no `decided` yet: the next `verdicts` names `amend`. Only the person's answer adds a
    plugins/factory/skills/build/answers.md:53:- **`move`**: the person's answer to `moving`'s `decision` moves its `requirement` to the
    plugins/factory/skills/build/answers.md:56:  `## Verification`. It commits nothing, and a rerun finds nothing left to move. Then the
    plugins/factory/skills/build/answers.md:60:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
    plugins/factory/skills/build/answers.md:63:- **`amend`**: the person's answer to `amending`'s `decision` adds a requirement to the spec.
    plugins/factory/skills/build/answers.md:71:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py amend <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
    plugins/factory/skills/build/SKILL.md:31:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move *)'
    plugins/factory/skills/build/SKILL.md:32:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py amend *)'
    plugins/factory/skills/build/SKILL.md:299:already written by `upgrade`; `spec.md`, edited by `move` on your answer, when a builder asks to
    plugins/factory/skills/build/SKILL.md:300:move a requirement the factory can't check to Verification and you say so;
    plugins/factory/skills/build/SKILL.md:552:     `upgrade to Tier 2`, `move R<n> to Verification` or `add a requirement:`, when they answer once
    plugins/factory/skills/build/SKILL.md:553:     the reading holds a `decision`, or when `verdicts` names `move`, `amend`, `upgrade` or
    plugins/factory/skills/build/SKILL.md:567:   - **`move`**: the person's answer moves a requirement to the spec's Verification: `answers.md`
    plugins/factory/skills/build/SKILL.md:569:   - **`amend`**: the person's answer adds a requirement to the spec: `answers.md` says what runs.
    plugins/factory/skills/build/SKILL.md:639:     Hand it back, then ask the script again (step 2), which names `done` once the move is made:
    plugins/factory/skills/build/SKILL.md:665:     Never write the evidence or the verdict yourself, and never move a verdict to the first line.

### Call 15

Command:
    sed -n 1,45p plugins/factory/skills/build/SKILL.md; sed -n 290,305p plugins/factory/skills/build/SKILL.md; sed -n 355,370p plugins/factory/skills/build/SKILL.md; sed -n 545,575p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
       - **`direct`**: the builder has a direction of the person's it hasn't been sent (`directing`'s
         `R` ids), or raised again a line the person already answered (its `D` ids, `again`): never
         ask the person that one again. The builder is resumed, told the words or the answer, and
         its report goes where a `decided` one's goes; snapshot that round after it, and the script
         gates it again before any reviewer reads it. A review or an arbitration in flight finishes
         first, and the next rework carries the words.

         ```bash
         uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task direct
         ```

       - **`move`**: the person's answer moves a requirement to the spec's Verification: `answers.md`
         says what runs.
       - **`amend`**: the person's answer adds a requirement to the spec: `answers.md` says what runs.
       - **`upgrade`**: the person's answer makes this Tier 1 change a Tier 2: `answers.md` says what
         runs.
       - **`spec`**: an upgraded change owes its spec before round `round` builds: `answers.md` says
         what runs.

       - **`review`**: start every reviewer in `missing` **in one message**, so they run in parallel,

### Call 16

Command:
    grep -n "follow R" -r plugins/ docs/ README.md AGENTS.md tests/ .sdlc/SDLC.md .sdlc/REVIEW.md | grep -v "^.sdlc/work"; sed -n 360,500p tests/test_factory_docs.py
Exit: 0
Output:
        never by `Edit` on decisions.md; a finding is reported once, without a stop, and answered by
        `tell --to <D>`."""
        text = " ".join(_skill_text(BUILD_SKILL).split())
        words = _joined(BUILD_SKILL.parent / "words.md").split("## Words for a running change", 1)[1]
        assert "runs/tell.md" in words and f"{SCRIPT} tell <NNN> --to direction" in words
        assert "Never `Edit` `decisions.md` for a direction" in words
        assert "with `Edit` at the end" not in words
        assert "**Findings.**" in text and "the first time a reading lists it" in text
        assert "without stopping the run" in text and f"{SCRIPT} tell <NNN> --to <D>" in text


    def test_the_build_skill_names_the_amend_step() -> None:
        """378 R15, R16: the `amend` step runs `amend`, then `decided`; an answer that adds a
        requirement starts with exactly `add a requirement:`; `amend` is a step of the loop."""
        text = " ".join(_skill_text(BUILD_SKILL).split())
        assert "- **`amend`**:" in text
        assert f"{SCRIPT} amend <NNN> && {SCRIPT} agent <NNN> --task decided --decision <D>" in text
        assert "`→ decided: add a requirement:" in text
        assert factory.AMEND_ANSWER_RE.match("add a requirement: it lists drafts")
        assert "amend" in factory.STEPS

### Call 17

Command:
    sed -n 200,220p plugins/factory/agents/builder.md; grep -rn "direct.txt\|tests/prompts" tests/*.py | head -5
Exit: 0
Output:
    **The person's direction.** A prompt may carry the person's word for this build, given while it
    runs, in words they gave or a supervisor's wording they approved as shown: `- [x] R<n> (person,
    direction): ...` lines in `decisions.md`. A line with a `- CLARIFIED FROM:` line under it is the
    approved wording to build to, and the words under it are what the person said. Build to each from
    then on, the later word where two differ. A direction inside the spec (or a Tier 1's Approach)
    is built to. One that contradicts a numbered requirement is not yours to settle and
    never edits `spec.md`: stop where the tree still works and raise a `[blocking]` decision naming
    both ids, its first option `follow R<k> over R<n>`. At Tier 2, a direction that asks for what no numbered
    requirement covers is added scope the reviewers can't check: stop where the tree still works and
    raise a `[blocking]` decision whose first option is `add a requirement: <the requirement, worded
    to be checkable>`. On the person's answer the script adds it to `spec.md` as the next `R<n>`, and
    you are resumed with it. A prompt telling you a line you raised again is decided gives you its
    answer: build on it, and never raise it a third time.

    **A finding.** Something the person should know now, that stops nothing and asks them nothing (the
    spec's scope is wrong, a premise in it doesn't hold), is one line, `- FINDING: <what you found,
    and why it matters>`. `factory.py decisions` files it, and the supervisor tells the person at once
    while the run goes on. It is never a decision: what needs their answer is a `- DECISION:` line.
    tests/test_prompts.py:6:The recorded copies in `tests/prompts/` are snapshots: re-recorded (`SDLC_RECORD_PROMPTS=1`)
    tests/test_indicators.py:467:    goldens = ["tests/fixtures/close-output.json", "tests/prompts/land-review.txt"]

### Call 18

Command:
    cd plugins/factory && sed -n 100,112p README.md; echo ----; sed -n 285,330p README.md; echo ----; grep -n "A direction that adds scope\|It only adds\|stays a blocking decision\|| \`amend\`\|| \`move\`\|\`amend\`" README.md
Exit: 0
Output:
    the builder's `plan.md` is accepted by your approval of the run**, not read by you in plan mode
    first. That is the trade this layer makes; the reviewers check the build against the plan and the
    spec.

    ## Rounds that converge

    - **Built on current code.** Before its spec-writer or its question, `/sdlc-factory:build NNN`
      (and `/sdlc-factory:spec NNN`, before its spec-writer) runs `factory.py fresh`, which brings the
      change's branch up to the base branch through `sdlc`'s own `base` (and its `resolve` when the base
      changed what the change's uncommitted work changes), and shows how far behind it was, what moved
      and the undo. Only the change's own branch moves; never a stash, a merge of the base or a force. A
      real conflict is aborted and left for you (`/sdlc:ship` resolves it), and a run that stopped part
    ----
    747:| `move` | `build` | `factory.py move`, run on your `move R<n> to Verification` answer | you |
    748:| `amend` | `build` | `factory.py amend`, run on your `add a requirement: <words>` answer, then the builder resumed with it | you |
    938:**A direction that adds scope becomes a requirement.** At Tier 2, a direction that asks for what no
    941:checkable>`. When your answer starts with those words, `verdicts` names `amend` (after a `move`,
    948:never autopilot, whose answer of that kind holds the change. It only adds; changing an approved
    949:requirement's words stays a blocking decision, then a restart or a new spec by hand.
    1485:held as `a requirement only the person adds: D<n>`, and a run that names `amend`; and a blocking

### Call 19

Command:
    sed -n 930,952p README.md; sed -n 1478,1492p README.md; sed -n 735,752p README.md
Exit: 0
Output:
    **The budgets** are the script's, never a model's: review debt sums its calls' weights
    (`[autopilot.debt_weights]`), and change risk sums each landed change's signal kinds' weights
    in `/sdlc:status`.

    | Step | Stage | What moves it on | Bound |
    | --- | --- | --- | --- |
    | `build` | `build` | the builder's report, `build/round-<N>.md` | `AGENT_TIMEOUT` |
    | `gate` | `build` | the gate's attempt, green, red, or a busy answer that parks it | `GATE_TIMEOUT` (30 minutes) plus `SLOT_WAIT` (an hour) |
    | `fix` | `build` | the builder's fix, gated again; a third red gate in a round is a `stop` | `AGENT_TIMEOUT`, twice a round |
    | `review` | `build` | every reviewer's reply for the round | `AGENT_TIMEOUT`, the reviewers together |
    | `arbitrate` | `build` | the arbiter's `verified.md` | `AGENT_TIMEOUT` |
    | `rework` | `build` | the builder's report for the next round | `AGENT_TIMEOUT`, and the round limit |
    | `approve` | `build` | the approver's `decision.md` | `AGENT_TIMEOUT` |
    | `decide` | `build` | your answer to a blocking decision, in `decisions.md` | you |
    | `move` | `build` | `factory.py move`, run on your `move R<n> to Verification` answer | you |
    | `amend` | `build` | `factory.py amend`, run on your `add a requirement: <words>` answer, then the builder resumed with it | you |
    | `upgrade` | `build` | `factory.py upgrade`, run on your `upgrade to Tier 2` answer | you |
    | `spec` | `plan` or `design` | your yes to the upgraded change's spec | you |
    | `parked` | `build` | its retry, when the gate runs again; its deadline, a `stop` | `[park] deadline` (60 minutes, at most a day) |
    | `direct` | `build` | the builder's report on your direction, or on an answer it asked again, filed where a `decided` one goes and gated again | `AGENT_TIMEOUT` |

### Call 20

Command:
    cd ../.. && grep -n "amend\|factory:spec\|fspec\|wfspec" docs/FEATURES.md docs/PROCESS.md; grep -n "RETIRED_NAMES" -A25 tests/test_feature_map.py | head -80; grep -n "def test_tell_and_amend_are_on_both_maps" -A20 tests/test_feature_map.py
Exit: 0
Output:
    430-    """378 R16: the person's write mid-run, `tell`, and the spec's second fixed edit, `amend`,
    431-    each have an entry in the feature map and a place on the process map."""
    432-    entries = _entries()
    433-    [build] = [ln for ln in _text(PROCESS).splitlines() if 'fbuild["/sdlc-factory:build' in ln]
    434-    calls = build.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
    435-    for term in ("tell", "amend"):
    436-        assert term in entries, term
    437-        assert term in calls, term
    438-
    439-
    440-def test_instruct_is_on_both_maps() -> None:
    441-    """434 R15: the person's write about the queue, `instruct`, has an entry in the feature map,
    442-    and a place on the process map among the calls of the build and land skills, which read it."""
    443-    entries = _entries()
    444-    assert "instruct" in entries
    445-    lines = _text(PROCESS).splitlines()
    446-    for skill in ('fbuild["/sdlc-factory:build', 'land["/sdlc-factory:land'):
    447-        [line] = [ln for ln in lines if skill in ln]
    448-        calls = line.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
    449-        assert "instruct" in calls, skill

### Call 21

Command:
    sed -n 224,298p tests/test_feature_map.py; grep -n "def test_no_file_names_a_retired_name" -A30 tests/test_feature_map.py; sed -n 20,40p docs/PROCESS.md
Exit: 0
Output:
      setup["/sdlc:setup, once a repo<br/>calls: config, readiness, drift, update --installed, record, setup-commit, reset, vet<br/>writes: .sdlc/config.toml, the process and review docs"]
      setup --> wsetup["WAIT: /sdlc:setup"]
      uninstall["/sdlc:uninstall<br/>calls: config, uninstall<br/>removes what setup wrote"] --> wuninstall["WAIT: /sdlc:uninstall"]
      seeds["inbox.md: seeds"] --> intent
      intent["/sdlc:intent<br/>calls: config, status, next, lookup, groups, nits, new, sync"]
      intent --> wintent["WAIT: /sdlc:intent"]
      wintent --> plan["stage: plan<br/>writes: intent.md, the branch and its worktree"]
      plan -->|Tier 2| spec["/sdlc:spec<br/>calls: config, mark-spec, vet, lookup, nits, status, sync"]
      plan -->|Tier 2, factory| fspec["/sdlc-factory:spec<br/>calls: config, start, fresh, agent, write-spec, stage"]
      spec --> wspec["WAIT: /sdlc:spec"]
      fspec --> wfspec["WAIT: /sdlc-factory:spec"]
      wspec --> design["stage: design<br/>writes: spec.md"]
      wfspec --> design
      plan -->|Tier 1| build
      design --> build["stage: build<br/>plan mode writes plan.md, then the code, test first"]
      build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage, hold, tell, instruct, move, amend<br/>builder, reviewers, arbiter and approver in rounds"]
      fbuild --> wfbuild["WAIT: /sdlc-factory:build"]
      build -.->|any stage| spike["stage: spike<br/>thrown away; back to the stage it left"]
      build --> test["stage: test<br/>the gate: the host's check; the hand gate: sdlc.py gate"]
      wfbuild --> test

### Call 22

Command:
    sed -n 95,112p tests/test_skills.py; sed -n 210,245p tests/test_skills.py; sed -n 328,340p tests/test_skills.py; sed -n 1700,1790p tests/test_skills.py; sed -n 2610,2650p tests/test_skills.py
Exit: 0
Output:
        build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
        assert call in build, "the same call the build skill makes"
        fresh = spec.index("factory.py fresh <NNN>")
        assert fresh < spec.index("--task spec") and fresh < spec.index("## Step 2 — WAIT")
        assert "If `fresh` refuses, show its refusal and stop" in step0
        assert "named exception to" in step0 and "confirm-before-writing" in step0
        shown = spec.split("## Step 1")[1].split("## Step 2")[0]
        assert "`behind`" in shown and "`undo`" in shown


    def test_build_names_every_ui_key_start_gives() -> None:
        """111: the build skill's summary of `start`'s `ui` names each key a host sets, `fixture`
        too."""
        build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
        summary = build.split("the base\nbranch's `[ui]` (`ui`:")[1].split(")")[0]
        for key in ("serve", "shoot", "paths", "fixture"):
            assert f"`{key}`" in summary, key


    def test_build_brings_the_change_up_to_date_before_its_spec_writer() -> None:

### Call 23

Command:
    grep -n "\"spec\"" tests/test_factory_depth.py tests/test_factory_seed.py tests/test_factory_agent.py | head -30; grep -n "for spec\|spec_question\|purpose=\"spec\"\|STARTS" tests/*.py | head -30
Exit: 0
Output:
    tests/test_factory_seed.py:2008:    assert factory.prompt_refusal("spec") is None
    tests/test_factory_seed.py:2019:    part = factory.prompt_part("spec", "notes", path=SEED_NOTES)
    tests/test_factory_seed.py:2028:    revise = factory.prompt_part("spec", "revise", words="drop the table")
    tests/test_factory_seed.py:2033:    assert session.calls[-1]["argv"][2] == factory.prompt_part("spec", "recheck")
    tests/test_factory_seed.py:2066:    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    tests/test_autopilot.py:2050:    assert started == [] and not (folder / factory.run_records.SESSION_STARTS).exists(), (
    tests/test_board.py:5911:    assert sdlc.run_records.SESSION_STARTS.as_posix() == "runs/session-start.jsonl"
    tests/test_factory_agent.py:296:    path = folder / factory.run_records.SESSION_STARTS
    tests/test_factory_agent.py:313:    assert factory.vouched(root, folder, folder / factory.run_records.SESSION_STARTS)
    tests/test_factory_agent.py:324:    path = folder / factory.run_records.SESSION_STARTS
    tests/test_factory_agent.py:375:    the Fable effort, in a `fable` object, and writes no record; it refuses `--for spec`, a run
    tests/test_factory_depth.py:503:def test_start_words_the_spec_question(tmp_path, capsys) -> None:
    tests/test_factory_seed.py:759:    args = factory.argparse.Namespace(id="008", purpose="spec", model="fable")
    tests/test_factory_seed.py:2114:    """486 R7: `start --for spec|build` makes the change's checkout's `.sdlc/reports/` ignore
    tests/test_holding.py:1053:STARTS = ("all closed", "new edits wait", "new same-code wait")
    tests/test_holding.py:1111:    if case in STARTS:
    tests/test_holding.py:1125:    elif case in STARTS:
    tests/test_modules.py:657:    assert [spec[1] for spec in patch.specs] == [("id",), ("--words",)]
    tests/test_modules.py:658:    assert [spec[1] for spec in verdicts.specs] == [("id",), ("--record",)]
    tests/test_modules.py:990:    assert [spec[1] for spec in hold.specs] == [

### Call 24

Command:
    grep -n "PAUSES" plugins/factory/scripts/run_records.py scripts/run_records.py 2>/dev/null | head; grep -n '"move"' plugins/factory/scripts/*.py | head -20; grep -n "WRITERS\|OWED_BY" tests/test_factory_sweep.py | head; grep -n "def test.*table\|loop states\|STEPS" tests/test_factory_park.py | head
Exit: 0
Output:
    262:PAUSES = ("decide", "move", "amend", "upgrade", "spec")
    plugins/factory/scripts/autopilot.py:738:    if nxt in ("stop", "upgrade", "spec", "move", "amend"):
    plugins/factory/scripts/autopilot.py:739:        why = {"upgrade": factory.AUTOPILOT_UPGRADES, "move": factory.AUTOPILOT_MOVES,
    plugins/factory/scripts/factory.py:288:    "urgent", "restart", "upgrade", "move", "precheck",
    plugins/factory/scripts/factory.py:7115:    if state["next"] != "move":
    plugins/factory/scripts/factory.py:7132:    "move",
    plugins/factory/scripts/factory.py:7937:    "build", "gate", "fix", "review", "arbitrate", "rework", "approve", "decide", "move",
    plugins/factory/scripts/factory.py:7941:    "agent", "gate", "check", "precheck", "tell", "move", "amend", "upgrade", "restart", "park",
    plugins/factory/scripts/factory.py:9568:        if state["next"] == "move":
    plugins/factory/scripts/run_state.py:401:        out["next"] = "move"
    155:WRITERS = {
    170:@pytest.mark.parametrize("name", list(WRITERS))
    176:    argv = [a.format(head=head) for a in WRITERS[name]]
    213:OWED_BY = {
    237:            assert step in OWED_BY, f"{step} has no answer"
    238:            assert factory.owed_by({"next": step}, None) == OWED_BY[step], step
    370:    """R17: every `next` the reading names is in `STEPS`, and the README's table has a row for
    375:    assert assigned <= set(factory.STEPS), assigned - set(factory.STEPS)
    383:    assert set(rows) == set(factory.STEPS), set(factory.STEPS) ^ set(rows)

### Call 25

Command:
    sed -n 280,295p plugins/factory/scripts/factory.py; sed -n 9555,9585p plugins/factory/scripts/factory.py; grep -n "def owed_by" -A40 plugins/factory/scripts/factory.py | grep -n "move\|amend"; sed -n 150,240p tests/test_factory_sweep.py
Exit: 0
Output:
    }  # fmt: skip


    def test_owed_by_covers_every_step() -> None:
        """435 R3: whose each step `verdicts` can name is, over `STEPS`."""
        for step in factory.STEPS:
            if step == "spec":
                assert factory.owed_by({"next": "spec", "written": True}, None) == "person"
                assert factory.owed_by({"next": "spec", "written": False}, None) == "supervisor"
            elif step == "stop":
                for way in factory.WAYS:
                    out = {"next": "stop", "way": way}
                    assert factory.owed_by(out, None) == "supervisor", way
                    held = "supervisor" if way == "mend" else "person"
                    assert factory.owed_by(out, way) == held, way
                    other = next(w for w in factory.WAYS if w != way)
                    assert factory.owed_by(out, other) == "supervisor", (way, other)
            else:
                assert step in OWED_BY, f"{step} has no answer"
                assert factory.owed_by({"next": step}, None) == OWED_BY[step], step

### Call 26

Command:
    grep -rn "added by D\|Moved to Verification\|added_by\|moved by D" scripts/ plugins/factory/scripts/ --include=*.py | grep -v "^plugins/factory/scripts/factory.py:3[234]" | head -20
Exit: 0
Output:
    plugins/factory/scripts/run_state.py:531:    ends `(added by D<n>)`), as `{"decision", "words"}` (378 R11), and a problem for each one the
    plugins/factory/scripts/run_state.py:537:        if any(x["text"].endswith(factory.added_by(d["id"])) for x in items):
    plugins/factory/scripts/factory.py:465:# `amend` adds one numbered item to `## Requirements` (`amend_spec()`), marked `(added by D<n>)`,
    plugins/factory/scripts/factory.py:477:MOVED = "Moved to Verification by D"
    plugins/factory/scripts/factory.py:478:MOVED_LINE_RE = re.compile(r"^- R\d+ \(moved by D\d+\), ")
    plugins/factory/scripts/factory.py:7145:    the `(added by D<n>)` item, and `verdicts` names `amend` no more. Commits nothing, and writes

### Call 27

Command:
    grep -rn "\"amend\"\|'amend'\|\bamend\b" scripts/*.py plugins/factory/scripts/*.py plugins/factory/prompts/*.md | grep -v "^plugins/factory/scripts/factory.py:7[01]" | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7938:    "amend", "upgrade", "spec", "parked", "direct", "precheck", "handback", "done", "stop",
    plugins/factory/scripts/factory.py:7941:    "agent", "gate", "check", "precheck", "tell", "move", "amend", "upgrade", "restart", "park",
    plugins/factory/scripts/factory.py:9961:    leaves where it is (the amend that adds the landing's record keeps `HEAD`'s parent). Never
    plugins/factory/scripts/landing.py:6:list, every commit and amend (`_land_commit()`, `_amend_record()`, `_amend_patch()`) and the
    plugins/factory/scripts/landing.py:2692:    `factory._git_class()` calls a `write` (the commit, an amend, a rebase, a reset) empties an
    plugins/factory/scripts/landing.py:2771:    counts. With `message`, the commit's message becomes it in the same amend, or in one of its
    plugins/factory/scripts/landing.py:2772:    own with nothing to amend in (`_landed_gate()`, 484 R11)."""
    plugins/factory/scripts/landing.py:2789:        done = _git_run(root, ["commit", "-q", "--amend", *how, "--cleanup=whitespace", "-F", "-"],
    plugins/factory/scripts/landing.py:2795:        if factory._git(root, "commit", "-q", "--amend", "--no-edit") is None:
    plugins/factory/scripts/landing.py:2895:        done = _git_run(root, ["commit", "-q", "--amend", "-F", "-"], input=message)
    plugins/factory/scripts/landing.py:2908:    rebase it. Nothing has landed yet, so the commit is still the branch's own; an amend that
    plugins/factory/scripts/landing.py:2964:    # Before the amend, so the step is in the commit close merges.
    plugins/factory/scripts/landing.py:2967:    # passed: the script's rule, never only the skill's. Read before the amend moves `HEAD`. Only
    plugins/factory/scripts/landing.py:2990:    # recorded before the amend so the commit it was found on carries it.
    plugins/factory/scripts/landing.py:3148:        root, ["commit", "-q", "--amend", "--only", "--cleanup=whitespace", "-F", "-"], input=text
    plugins/factory/scripts/landing.py:3190:    """`land --close`'s amend of the landing's record into its commit (`_amend_record()`), its
    plugins/factory/scripts/landing.py:3191:    `Sdlc-Landed:` line given `gate=<kind>` (`gate_kind()`) in the same amend, written last, any
    plugins/factory/scripts/run_state.py:403:        out["next"] = "amend"
    plugins/factory/scripts/train.py:27:commit, and every amend, is `landing.py`'s, the factory's one place that commits, through
    plugins/factory/scripts/train.py:370:    for the caller to record over and amend in: the undo, and why it couldn't."""

### Call 28

Command:
    grep -rn "PAUSES\|\"move\"" scripts/*.py | head; sed -n 4755,4775p plugins/factory/scripts/factory.py; sed -n 1360,1380p scripts/board.py
Exit: 0
Output:
            return f"{decide}, then /sdlc:ship, or /sdlc-factory:land with the others ready"
        if entry.get("decision") and stage == "test":
            return "/sdlc:ship, or /sdlc-factory:land with the others ready"
        if entry["mode"] == "factory" and stage in ("design", "build") and entry.get("built"):
            return "the factory is building it: wait for its decision"
        # A spec the factory is drafting (319): never a second one by hand.
        if landing.get("kind") == "spec":
            if landing.get("paused"):
                return (
                    "answer the spec draft's question in the session running /sdlc-factory:spec "
                    f"{entry['id']} (rerun it if that session ended)"
                )
            return (
                "the factory is drafting its spec: wait for it, or "
                f"/sdlc-factory:spec {entry['id']} if its session ended"
            )
        gate = entry.get("gate")
        if gate and gate["current"] and gate["verdict"] == "FAIL":
            return f"the gate is red: read build/gate.md, fix it, then sdlc.py gate {entry['id']}"
        if step := sdlc.held_step(entry):

### Call 29

Command:
    cd plugins/factory/scripts && grep -n "def answer_version" -A15 factory.py
Exit: 0
Output:
    3484:def answer_version(answer: str) -> tuple[str, str | None]:
    3485-    """An answer's words and the version it approved (`VERSION_RE`), or the whole answer and
    3486-    None: the one place the ` @ <version>` form is parsed (274)."""
    3487-    m = run_records.VERSION_RE.match(answer)
    3488-    return (m.group(1), m.group(2)) if m else (answer, None)
    3489-
    3490-
    3491-def read_ledger(folder: Path) -> list[dict]:
    3492-    """`decisions.md` as records: id, who raised it and when, blocking or default, the question,
    3493-    the person's answer once the line is ticked, and `superseded_by`, the default that replaced
    3494-    it. `decided` is a ticked line the person answered, `open` an unticked one: a superseded line
    3495-    is neither, so no reader counts it as assumed or as the person's word, and nor is a line the
    3496-    approver `settled` (its reason). `options` (each `{"option", "notes"}`, the default first) and
    3497-    `why` are the indented lines under it (`sub_lines()`): empty on a line with none. A `look`
    3498-    line is `current` while it stands for a reason of the current decision (`look_current()`), and
    3499-    open only then: an old one is history, asked by no one. `version` is the version a line the

### Call 30

Command:
    cd ../../.. && grep -n "^def _verdicts\|^def _run\b\|^def _run(" tests/factory_helpers.py; grep -n "VERSION_RE =" scripts/run_records.py; sed -n 2700,2708p tests/test_factory_loop.py
Exit: 0
Output:
    132:def _run(capsys, fn, *args) -> tuple[int, dict]:
    232:def _verdicts(root, capsys, head=None) -> dict:
    1108:VERSION_RE = re.compile(r"^(.*\S) @ (\S+)$")
        root = _amend_run(tmp_path / "tier1")
        intent = root / ".sdlc" / "work" / NAME / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace("tier: 2", "tier: 1"), "utf-8")
        code, out = _amend(root, capsys)
        assert code == 1 and "Tier 2" in out["refusals"][0], out


    # ---------------------------------------------------------------- a step before the slow gate (448)

### Call 31

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "rewrite or rewrites or dropped_requirement or after_a_drop or added_requirement or changed_requirements" -n 1 2>&1 | tail -25
Exit: 0
Output:
    FAILED tests/test_factory_loop.py::test_only_the_persons_answer_rewrites_the_spec[drop-reason]
    FAILED tests/test_factory_loop.py::test_only_the_persons_answer_rewrites_the_spec[upper-case]
    FAILED tests/test_factory_loop.py::test_only_the_persons_answer_rewrites_the_spec[version]
    FAILED tests/test_factory_loop.py::test_a_decided_rewrite_names_the_rewrite_step
    FAILED tests/test_factory_loop.py::test_rewrite_changes_one_requirement_and_nothing_else[bare]
    FAILED tests/test_factory_loop.py::test_rewrite_changes_one_requirement_and_nothing_else[numbered-bold-two-lines]
    FAILED tests/test_factory_loop.py::test_rewrite_changes_one_requirement_and_nothing_else[sub-bullet]
    FAILED tests/test_factory_loop.py::test_rewrite_drops_one_requirement_and_keeps_its_number
    FAILED tests/test_factory_loop.py::test_rewrite_rerun_writes_nothing - Attrib...
    FAILED tests/test_factory_loop.py::test_rewrite_refuses_and_writes_nothing - ...
    FAILED tests/test_factory_loop.py::test_a_rewrite_the_spec_cannot_place_stops[missing]
    FAILED tests/test_factory_loop.py::test_a_rewrite_the_spec_cannot_place_stops[twice]
    FAILED tests/test_factory_loop.py::test_a_rewrite_the_spec_cannot_place_stops[moved]
    FAILED tests/test_factory_loop.py::test_amend_after_a_drop_numbers_past_it - ...
    FAILED tests/test_factory_loop.py::test_changing_an_added_requirement_never_adds_it_again
    FAILED tests/test_factory_loop.py::test_move_takes_a_changed_requirements_words
    FAILED tests/test_factory_loop.py::test_an_untestable_line_for_a_dropped_requirement_stops_nothing
    FAILED tests/test_factory_loop.py::test_decided_waits_for_the_rewrite - Asser...
    FAILED tests/test_factory_loop.py::test_rewrite_never_trips_the_builder_s_next_session
    27 failed, 1 passed in 5.27s

### Call 32

Command:
    sed -n 686,693p plugins/factory/scripts/run_state.py
Exit: 0
Output:
        # A requirement the person already moved to Verification (241 R16), or dropped (517 R13),
        # stops nothing.
        spec = folder / "spec.md"
        text = spec.read_text(encoding="utf-8") if spec.is_file() else ""
        items = factory.requirement_items(text)
        moved = {item["id"] for item in items if item["moved"] or item["dropped"]}
        untestable = [u for u in untestable if (u.split(":", 1)[0].split() or [""])[0] not in moved]
        return stuck, untestable

### Call 33

Command:
    sed -n 8040,8050p plugins/factory/scripts/factory.py; grep -n "^STEPS = (" -A5 plugins/factory/scripts/factory.py; grep -n "^OWED_WRITERS = (" -A4 plugins/factory/scripts/factory.py
Exit: 0
Output:
        "reask": "rerun /sdlc-factory:build {id} to ask afresh, once, or /sdlc:ship {id}",
        "hand": "ship it by hand: /sdlc:ship {id}",
    }
    # The longer sentence under it, in the record's body, which the board's drawer shows. No reader
    # parses it: it matches none of `STOPPED_RE`, `NEXT_RE` or `PROBLEM_RE`.
    WAYS_WHY = {
        "ship": "An agent committed, which no agent may: read the commit, then ship it by hand with"
        " /sdlc:ship {id}.",
        "mend": (
    8081:STEPS = (
    8082-    "build", "gate", "fix", "review", "arbitrate", "rework", "approve", "decide", "move",
    8083-    "amend", "upgrade", "spec", "parked", "direct", "precheck", "handback", "done", "stop",
    8084-)  # fmt: skip
    8085-OWED_WRITERS = (
    8086-    "agent", "gate", "check", "precheck", "tell", "move", "amend", "upgrade", "restart", "park",
    8085:OWED_WRITERS = (
    8086-    "agent", "gate", "check", "precheck", "tell", "move", "amend", "upgrade", "restart", "park",
    8087-)  # fmt: skip
    8088-# The steps the person takes, and those that wait on the clock or are done: every other is the
    8089-# supervisor's (R3).

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    s = s.replace('''    "build", "gate", "fix", "review", "arbitrate", "rework", "approve", "decide", "move",
        "amend", "upgrade", "spec", "parked", "direct", "precheck", "handback", "done", "stop",
    )  # fmt: skip''', '''    "build", "gate", "fix", "review", "arbitrate", "rework", "approve", "decide", "move",
        "amend", "rewrite", "upgrade", "spec", "parked", "direct", "precheck", "handback", "done",
        "stop",
    )  # fmt: skip''', 1)
    s = s.replace('''    "agent", "gate", "check", "precheck", "tell", "move", "amend", "upgrade", "restart", "park",
    )  # fmt: skip''', '''    "agent", "gate", "check", "precheck", "tell", "move", "amend", "rewrite", "upgrade",
        "restart", "park",
    )  # fmt: skip''', 1)
    s = s.replace('''    "urgent", "restart", "upgrade", "move", "precheck",''', '''    "urgent", "restart", "upgrade", "move", "rewrite", "precheck",''', 1)
    p.write_text(s)
    p = Path("scripts/run_records.py")
    s = p.read_text()
    s = s.replace('PAUSES = ("decide", "move", "amend", "upgrade", "spec")', 'PAUSES = ("decide", "move", "amend", "rewrite", "upgrade", "spec")', 1)
    p.write_text(s)
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/scripts/factory.py   | 159 ++++++++++++++++++-
     plugins/factory/scripts/run_state.py |  58 ++++++-
     scripts/run_records.py               |   2 +-
     tests/test_factory_loop.py           | 296 +++++++++++++++++++++++++++++++++++
     4 files changed, 504 insertions(+), 11 deletions(-)

### Call 35

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "rewrite or rewrites or dropped_requirement or after_a_drop or added_requirement or changed_requirements" -n 1 2>&1 | tail -25
Exit: 0
Output:
    ____________ test_changing_an_added_requirement_never_adds_it_again ____________
    [gw0] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/517-retire-factory-spec/.venv/bin/python

    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-3734/popen-gw0/test_changing_an_added_require0')
    capsys = <_pytest.capture.CaptureFixture object at 0x1062318b0>

        @pytest.mark.portable
        def test_changing_an_added_requirement_never_adds_it_again(tmp_path, capsys) -> None:
            """517 R13: an item whose `(added by D<n>)` is followed by a change's mark still counts as
            added, so `amend` never adds it a second time."""
            change = CHANGE_LINE.replace("D1", "D2").replace("R2", "R4")
            root = _amend_run(tmp_path, AMEND_LINE + change)
            spec = root / ".sdlc" / "work" / NAME / "spec.md"
    >       assert _amend(root, capsys)[0] == 0
    E       assert 1 == 0

    tests/test_factory_loop.py:2931: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_changing_an_added_requirement_never_adds_it_again
    1 failed, 27 passed in 5.77s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "rewrite or rewrites or dropped_requirement or after_a_drop or added_requirement or changed_requirements or amend or move" -n 1 2>&1 | tail -4
Exit: 0
Output:
    bringing up nodes...

    ...............................................................          [100%]
    63 passed in 11.37s

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_sweep.py")
    s = p.read_text()
    s = s.replace('''    "amend": ["amend", "008"],
        "upgrade": ["upgrade", "008"],''', '''    "amend": ["amend", "008"],
        "rewrite": ["rewrite", "008"],
        "upgrade": ["upgrade", "008"],''', 1)
    s = s.replace('''    "direct": "supervisor", "move": "supervisor", "amend": "supervisor", "upgrade": "supervisor",
        "precheck": "supervisor",''', '''    "direct": "supervisor", "move": "supervisor", "amend": "supervisor", "rewrite": "supervisor",
        "upgrade": "supervisor", "precheck": "supervisor",''', 1)
    p.write_text(s)
    EOF
    git diff --stat tests/test_factory_sweep.py; uv run --group dev pytest -q tests/test_factory_sweep.py tests/test_factory_park.py -n 1 2>&1 | tail -6
Exit: 0
Output:
     tests/test_factory_sweep.py | 5 +++--
     1 file changed, 3 insertions(+), 2 deletions(-)
    E         Use -v to get more diff

    tests/test_factory_park.py:383: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_park.py::test_every_step_has_a_row_and_a_bound - As...
    1 failed, 66 passed in 30.40s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_factory_park.py::test_every_step_has_a_row_and_a_bound -n 0 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.52s

### Call 39

Command:
    grep -n "def _one_change\|def _only\|def _writes_ledger" -A22 tests/test_autopilot.py | head -80
Exit: 0
Output:
    1460-        if not path.is_file():
    1461-            path.write_text("# Decisions\n\n" + text, encoding="utf-8")
    1462-
    1463-    return hook
    1464-
    1465-
    1466-def test_escalations_are_answered_as_defaults_and_recorded(tmp_path, capsys, monkeypatch) -> None:
    1467-    """R17: a blocking line is answered with its first option and the builder told; an open
    1468-    default at the decision is answered with the kept answer; each `→ decided by autopilot:`,
    1469-    never ` → decided: `, and each in the run's `escalations.md` with its options and why."""
    1470-    root, steps = _one_change(
    1471-        tmp_path,
    1472-        capsys,
    1473-        monkeypatch,
    1474-        ["build", {"next": "decide", "pending": ["D2"]}, "gate", "review", "approve", "done"],
    1475-    )
    1476-    steps.hooks["decisions"] = _writes_ledger(LEDGER_BLOCKING + LEDGER_DEFAULT)
    1477-    _loop(root, capsys)
    1478-    name, mine, folder = _only(root)
    1479-    assert mine["place"] == "landed", mine

### Call 40

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "rewrites_a_requirement" -n 0 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_autopilot_never_rewrites_a_requirement[change R3 to: the list fits 320 pixels]
    FAILED tests/test_autopilot.py::test_autopilot_never_rewrites_a_requirement[drop R3]
    FAILED tests/test_autopilot.py::test_autopilot_never_rewrites_a_requirement[Change R3 to:]
    3 failed, 140 deselected in 1.54s

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''AUTOPILOT_AMENDS = "adding a requirement to the spec is the person's"
    '''
    new = '''AUTOPILOT_AMENDS = "adding a requirement to the spec is the person's"

    AUTOPILOT_REWRITES = "changing or dropping a requirement is the person's"
    '''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    recommendation. A blocking line with none, or whose first is `upgrade to Tier 2` (216 R18) or
        `move R<n> to Verification` (241 R15), is the person's; so is a look, and the reconsider line
        (465 R12): an actionable look and the approach are the person's choice."""'''
    new = '''    recommendation. A blocking line with none, or whose first is `upgrade to Tier 2` (216 R18),
        `move R<n> to Verification` (241 R15), or `change R<n> to:` or `drop R<n>` (517 R15), is the
        person's; so is a look, and the reconsider line (465 R12): an actionable look and the approach
        are the person's choice."""'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    if MOVE_ANSWER_RE.match(answer):
            return None, AUTOPILOT_MOVES
        return answer, None'''
    new = '''    if MOVE_ANSWER_RE.match(answer):
            return None, AUTOPILOT_MOVES
        if REWRITE_OPTION_RE.match(answer):
            return None, AUTOPILOT_REWRITES
        return answer, None'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    p = Path("plugins/factory/scripts/autopilot.py")
    s = p.read_text()
    old = '''    if nxt in ("stop", "upgrade", "spec", "move", "amend"):
            why = {"upgrade": factory.AUTOPILOT_UPGRADES, "move": factory.AUTOPILOT_MOVES,
                   "amend": factory.AUTOPILOT_AMENDS,'''
    new = '''    if nxt in ("stop", "upgrade", "spec", "move", "amend", "rewrite"):
            why = {"upgrade": factory.AUTOPILOT_UPGRADES, "move": factory.AUTOPILOT_MOVES,
                   "amend": factory.AUTOPILOT_AMENDS, "rewrite": factory.AUTOPILOT_REWRITES,'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''finished at `stage: test` (or held, R19), and `stop`, `upgrade`, `spec` or `move` held (R18;
        241 R15)."""'''
    new = '''finished at `stage: test` (or held, R19), and `stop`, `upgrade`, `spec`, `move`, `amend` or
        `rewrite` held (R18; 241 R15; 517 R15)."""'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "rewrites_a_requirement or moves_a_requirement or upgrade" -n 0 2>&1 | tail -3
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 138 deselected in 3.80s

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_docs.py")
    s = p.read_text()
    old = '''def test_the_direction_part_says_a_departure_is_a_blocking_decision() -> None:
        """273 R9: the `direction` part and the builder's own file both say a direction that departs
        from a numbered requirement is a blocking decision, `follow R<k> over R<n>` first, never an
        edit of `spec.md`."""
        part = factory._prompt_file("common")["direction"]
        builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
        section = builder.split("## Decisions that aren't yours", 1)[1].split("\\n## ", 1)[0]
        for text in (part, section):
            assert "`follow R<k> over R<n>`" in text
            assert "[blocking]" in text and "never edits spec.md" in text.replace("`", "")
            assert "Tier 1's Approach" in text
    '''
    new = '''def test_the_direction_part_says_a_departure_is_a_blocking_decision() -> None:
        """273 R9, 517 R16: the `direction` part and the builder's own file both say a direction that
        departs from a numbered requirement is a blocking decision, `change R<n> to:` (or `drop R<n>`)
        first and `keep R<n>` second, never `follow R<k> over R<n>`, and never an edit of `spec.md`."""
        part = factory._prompt_file("common")["direction"]
        builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
        section = builder.split("## Decisions that aren't yours", 1)[1].split("\\n## ", 1)[0]
        for text in (part, " ".join(section.split())):
            assert "its first option `change R<n> to: <the requirement, reworded" in text, text
            assert "or `drop R<n>` when the direction removes it" in text, text
            assert "its second `keep R<n>`" in text, text
            assert "follow R<k> over R<n>" not in text, text
            assert "[blocking]" in text and "never edits spec.md" in text.replace("`", "")
            assert "Tier 1's Approach" in text
    '''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    """378 R13: the builder's direction prompt, and its own file, raise added scope at Tier 2 as a
        blocking decision whose first option is `add a requirement:`, and keep the contradiction
        rule."""
        told = factory.direction_text({"directions": [{"id": "R1", "words": "add an archive page"}]})
        for text in (told, _joined(FACTORY / "agents" / "builder.md")):
            assert "Tier 2" in text and "first option is `add a requirement:" in text, text
            assert "follow R<k> over R<n>" in text
    '''
    new = '''    """378 R13, 517 R16: the builder's direction prompt, and its own file, raise added scope at
        Tier 2 as a blocking decision whose first option is `add a requirement:`, and keep the
        contradiction rule, offered as `change R<n> to:`, never `follow R<k> over R<n>`."""
        told = factory.direction_text({"directions": [{"id": "R1", "words": "add an archive page"}]})
        for text in (told, _joined(FACTORY / "agents" / "builder.md")):
            assert "Tier 2" in text and "first option is `add a requirement:" in text, text
            assert "`change R<n> to:" in text and "follow R<k> over R<n>" not in text, text
    '''
    assert old in s; s = s.replace(old, new, 1)
    old = '''def test_the_build_skill_names_the_amend_step() -> None:'''
    new = '''def test_the_build_skill_names_the_rewrite_step() -> None:
        """517 R17: the `rewrite` step runs `rewrite`, then `decided`; an answer that changes or drops
        a requirement starts with exactly `change R<n> to:` or `drop R<n>`, its words clarified and a
        drop never; the lookup line names both and the step; `rewrite` is a step of the loop."""
        text = " ".join(_skill_text(BUILD_SKILL).split())
        assert "- **`rewrite`**:" in text
        assert f"{SCRIPT} rewrite <NNN> && {SCRIPT} agent <NNN> --task decided --decision <D>" in text
        assert "**An answer that changes or drops a requirement.**" in text
        assert "`→ decided: change R<n> to:" in text and "`→ decided: drop R<n>" in text
        assert "clarify only the words after `change R<n> to:`, and never a `drop R<n>`" in text
        skill = " ".join(BUILD_SKILL.read_text(encoding="utf-8").split())
        lookup = skill.split("**When the person's answer to a `decide` question", 1)[1]
        lookup = lookup.split("read `answers.md`", 1)[0]
        assert "`change R<n> to:`" in lookup and "`drop R<n>`" in lookup, lookup
        assert "`rewrite`" in lookup, lookup
        rule = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py rewrite *)'
        assert rule in frontmatter.load(BUILD_SKILL)["allowed-tools"]
        assert factory.CHANGE_ANSWER_RE.match("change R2 to: it lists drafts")
        assert factory.DROP_ANSWER_RE.match("drop R2") and "rewrite" in factory.STEPS


    def test_the_build_skill_names_the_amend_step() -> None:'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    grep -n "^import\|^from" tests/test_factory_docs.py
Exit: 75
Output:
    517-retire-factory-spec: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 43

Command:
    git diff --stat tests/test_factory_docs.py; grep -n "^import\|^from" tests/test_factory_docs.py
Exit: 0
Output:
    8:from __future__ import annotations
    10:import re
    11:from pathlib import Path
    13:import pytest
    14:from factory_helpers import (

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_docs.py")
    s = p.read_text()
    old = '''def test_the_direction_part_says_a_departure_is_a_blocking_decision() -> None:
        """273 R9: the `direction` part and the builder's own file both say a direction that departs
        from a numbered requirement is a blocking decision, `follow R<k> over R<n>` first, never an
        edit of `spec.md`."""
        part = factory._prompt_file("common")["direction"]
        builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
        section = builder.split("## Decisions that aren't yours", 1)[1].split("\\n## ", 1)[0]
        for text in (part, section):
            assert "`follow R<k> over R<n>`" in text
            assert "[blocking]" in text and "never edits spec.md" in text.replace("`", "")
            assert "Tier 1's Approach" in text
    '''
    new = '''def test_the_direction_part_says_a_departure_is_a_blocking_decision() -> None:
        """273 R9, 517 R16: the `direction` part and the builder's own file both say a direction that
        departs from a numbered requirement is a blocking decision, `change R<n> to:` (or `drop R<n>`)
        first and `keep R<n>` second, never `follow R<k> over R<n>`, and never an edit of `spec.md`."""
        part = factory._prompt_file("common")["direction"]
        builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
        section = builder.split("## Decisions that aren't yours", 1)[1].split("\\n## ", 1)[0]
        for text in (part, " ".join(section.split())):
            assert "its first option `change R<n> to: <the requirement, reworded" in text, text
            assert "or `drop R<n>` when the direction removes it" in text, text
            assert "its second `keep R<n>`" in text, text
            assert "follow R<k> over R<n>" not in text, text
            assert "[blocking]" in text and "never edits spec.md" in text.replace("`", "")
            assert "Tier 1's Approach" in text
    '''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    """378 R13: the builder's direction prompt, and its own file, raise added scope at Tier 2 as a
        blocking decision whose first option is `add a requirement:`, and keep the contradiction
        rule."""
        told = factory.direction_text({"directions": [{"id": "R1", "words": "add an archive page"}]})
        for text in (told, _joined(FACTORY / "agents" / "builder.md")):
            assert "Tier 2" in text and "first option is `add a requirement:" in text, text
            assert "follow R<k> over R<n>" in text
    '''
    new = '''    """378 R13, 517 R16: the builder's direction prompt, and its own file, raise added scope at
        Tier 2 as a blocking decision whose first option is `add a requirement:`, and keep the
        contradiction rule, offered as `change R<n> to:`, never `follow R<k> over R<n>`."""
        told = factory.direction_text({"directions": [{"id": "R1", "words": "add an archive page"}]})
        for text in (told, _joined(FACTORY / "agents" / "builder.md")):
            assert "Tier 2" in text and "first option is `add a requirement:" in text, text
            assert "`change R<n> to:" in text and "follow R<k> over R<n>" not in text, text
    '''
    assert old in s; s = s.replace(old, new, 1)
    old = '''def test_the_build_skill_names_the_amend_step() -> None:'''
    new = '''def test_the_build_skill_names_the_rewrite_step() -> None:
        """517 R17: the `rewrite` step runs `rewrite`, then `decided`; an answer that changes or drops
        a requirement starts with exactly `change R<n> to:` or `drop R<n>`, its words clarified and a
        drop never; the lookup line names both and the step; `rewrite` is a step of the loop."""
        text = " ".join(_skill_text(BUILD_SKILL).split())
        assert "- **`rewrite`**:" in text
        assert f"{SCRIPT} rewrite <NNN> && {SCRIPT} agent <NNN> --task decided --decision <D>" in text
        assert "**An answer that changes or drops a requirement.**" in text
        assert "`→ decided: change R<n> to:" in text and "`→ decided: drop R<n>" in text
        assert "clarify only the words after `change R<n> to:`, and never a `drop R<n>`" in text
        skill = " ".join(BUILD_SKILL.read_text(encoding="utf-8").split())
        lookup = skill.split("**When the person's answer to a `decide` question", 1)[1]
        lookup = lookup.split("read `answers.md`", 1)[0]
        assert "`change R<n> to:`" in lookup and "`drop R<n>`" in lookup, lookup
        assert "`rewrite`" in lookup, lookup
        rule = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py rewrite *)'
        assert rule in frontmatter.load(BUILD_SKILL)["allowed-tools"]
        assert factory.CHANGE_ANSWER_RE.match("change R2 to: it lists drafts")
        assert factory.DROP_ANSWER_RE.match("drop R2") and "rewrite" in factory.STEPS


    def test_the_build_skill_names_the_amend_step() -> None:'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    git diff --stat tests/test_factory_docs.py
Exit: 0
Output:
     tests/test_factory_docs.py | 42 +++++++++++++++++++++++++++++++++---------
     1 file changed, 33 insertions(+), 9 deletions(-)

### Call 45

Command:
    uv run --group dev pytest -q tests/test_factory_docs.py -k "direction_part or rewrite_step" -n 0 2>&1 | tail -6
Exit: 0
Output:
    tests/test_factory_docs.py:488: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_docs.py::test_the_direction_part_says_a_departure_is_a_blocking_decision
    FAILED tests/test_factory_docs.py::test_the_direction_part_offers_a_requirement_for_added_scope
    FAILED tests/test_factory_docs.py::test_the_build_skill_names_the_rewrite_step
    3 failed, 1 passed, 34 deselected in 0.14s

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/prompts/common.md")
    s = p.read_text()
    old = "raise a `- DECISION: [blocking]` naming both ids, its first option `follow R<k> over R<n>`, and stop where the tree still works."
    new = "raise a `- DECISION: [blocking]` naming both ids, its first option `change R<n> to: <the requirement, reworded to the direction and checkable>`, or `drop R<n>` when the direction removes it, and its second `keep R<n>`, and stop where the tree still works; on the person's answer the script changes or strikes the requirement in spec.md, its number kept."
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_factory_docs.py -k "direction_part" -n 0 2>&1 | tail -3
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 35 deselected in 0.37s

### Call 47

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -n 0 2>&1 | tail -2 && git diff --stat tests/prompts/
Exit: 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[train-resolve-deleted]
    83 failed, 23 passed in 2.61s
     tests/prompts/direct.txt | 2 +-
     1 file changed, 1 insertion(+), 1 deletion(-)

### Call 48

Command:
    uv run --group dev pytest -q tests/test_prompts.py -n 0 2>&1 | tail -2
Exit: 0
Output:
    ..................................                                       [100%]
    106 passed in 1.22s

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/answers.md")
    s = p.read_text()
    reps = [
    ("""Read when the person's answer to a `decide` question needs clarifying, or is or starts with `upgrade
    to Tier 2`, `move R<n> to Verification` or `add a requirement:`; when they answer once the reading
    holds a `decision`; or when `verdicts` names `move`, `amend`, `upgrade` or `spec`. Each adds to the
    step of `SKILL.md`'s loop it names.""",
    """Read when the person's answer to a `decide` question needs clarifying, or is or starts with `upgrade
    to Tier 2`, `move R<n> to Verification`, `add a requirement:`, `change R<n> to:` or `drop R<n>`; when
    they answer once the reading holds a `decision`; or when `verdicts` names `move`, `amend`,
    `rewrite`, `upgrade` or `spec`. Each adds to the step of `SKILL.md`'s loop it names."""),
    ("""its words (`done`, `not needed`, `upgrade to Tier 2`, `move R<n> to Verification`, an option
    chosen); for `add a requirement:` keep those exact leading words, and clarify only the
    requirement after them.""",
    """its words (`done`, `not needed`, `upgrade to Tier 2`, `move R<n> to Verification`, `drop R<n>`,
    an option chosen); for `add a requirement:` keep those exact leading words, and clarify only the
    requirement after them, and likewise for `change R<n> to:`."""),
    ("""run no `decided` yet: the next `verdicts` names `amend`. Only the person's answer adds a
    requirement, never an agent's question or your reading of it.
    """,
    """run no `decided` yet: the next `verdicts` names `amend`. Only the person's answer adds a
    requirement, never an agent's question or your reading of it.

    **An answer that changes or drops a requirement.** When the person chooses, or types, that a
    Tier 2 requirement takes new words or no longer binds (a builder offers it as `change R<n> to:
    <the requirement>` or `drop R<n>`, for a direction that contradicts it), write their answer
    starting with exactly those words, `→ decided: change R<n> to: <the requirement, in their words
    or the option's>` or `→ decided: drop R<n>: <their reason, if any>`, and run no `decided` yet: the
    next `verdicts` names `rewrite`. Offer a clarified text as above only for the requirement's words:
    clarify only the words after `change R<n> to:`, and never a `drop R<n>`. Only the person's answer
    changes or drops a requirement, never an agent's question or your reading of it, and you never
    edit `spec.md` yourself.
    """),
    ("""- **`upgrade`**: the person's answer to `upgrading` makes""",
    """- **`rewrite`**: the person's answer to `rewriting`'s `decision` changes or drops its
      `requirement` (`kind` `change` or `drop`). The script makes one fixed edit to `spec.md`: the
      requirement becomes one line, its number kept, either the person's words marked `(changed by
      D<n>)` or its old words struck through marked `(dropped by D<n>)`. It commits nothing, and a
      rerun finds the mark and edits nothing. Then the builder carries on with the answer, and the
      next review reads the spec as it now stands. A refusal from either is a stop for the change,
      reported.

      ```bash
      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py rewrite <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
      ```

    - **`upgrade`**: the person's answer to `upgrading` makes"""),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)
    p.write_text(s)

    p = Path("plugins/factory/skills/build/SKILL.md")
    s = p.read_text()
    reps = [
    ("""  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py amend *)'
    """,
    """  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py amend *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py rewrite *)'
    """),
    ("""     `upgrade to Tier 2`, `move R<n> to Verification` or `add a requirement:`, when they answer once
         the reading holds a `decision`, or when `verdicts` names `move`, `amend`, `upgrade` or
         `spec`,** read `answers.md`: it says how each is recorded and what runs.""",
    """     `upgrade to Tier 2`, `move R<n> to Verification`, `add a requirement:`, `change R<n> to:` or
         `drop R<n>`, when they answer once the reading holds a `decision`, or when `verdicts` names
         `move`, `amend`, `rewrite`, `upgrade` or `spec`,** read `answers.md`: it says how each is
         recorded and what runs."""),
    ("""   - **`amend`**: the person's answer adds a requirement to the spec: `answers.md` says what runs.
    """,
    """   - **`amend`**: the person's answer adds a requirement to the spec: `answers.md` says what runs.
       - **`rewrite`**: the person's answer changes or drops a requirement of the spec: `answers.md`
         says what runs.
    """),
    ("""already written by `upgrade`; `spec.md`, edited by `move` on your answer, when a builder asks to
    move a requirement the factory can't check to Verification and you say so;""",
    """already written by `upgrade`; `spec.md`, edited by `move`, `amend` or `rewrite` on your answer,
    when a builder asks to move a requirement the factory can't check to Verification, to add one, or
    to change or drop one, and you say so;"""),
    ("""sound; the person comes back to it with `/sdlc-factory:build`, `/sdlc-factory:spec` or
    `/sdlc:spec`.""",
    """sound; the person comes back to it with `/sdlc-factory:build` or `/sdlc:spec`."""),
    ("""(/sdlc:ship by hand only for a change land refuses), not for drafting a spec alone (/sdlc-factory:spec), and never""",
    """(/sdlc:ship by hand only for a change land refuses), not for drafting a spec alone (/sdlc:spec), and never"""),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_docs.py tests/test_skills.py -n 1 2>&1 | tail -4
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 88, in <module>
    AssertionError: (/sdlc:ship by hand only for a change land refuses), not for
    FAILED tests/test_factory_docs.py::test_the_build_skill_names_the_rewrite_step
    FAILED tests/test_skills.py::test_every_command_a_skill_runs_has_a_rule[sdlc-factory:build]
    FAILED tests/test_skills.py::test_the_build_skill_handles_every_step_verdicts_names
    3 failed, 611 passed in 8.80s

### Call 50

Command:
    grep -o "not for committing.*never to merge or push." plugins/factory/skills/build/SKILL.md
Exit: 75
Output:
    517-retire-factory-spec: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 51

Command:
    grep -o "not for committing.*never to merge or push." plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 52

Command:
    grep -o "Not for committing.*" plugins/factory/skills/build/SKILL.md | head -2
Exit: 0
Output:
    Not for committing or landing (/sdlc-factory:land, which the person runs, or /sdlc:ship by hand only for a change land refuses), not for drafting a spec alone (/sdlc-factory:spec), and never to merge or push.

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    s = p.read_text()
    reps = [
    ("""  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py amend *)'
    """,
    """  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py amend *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py rewrite *)'
    """),
    ("""     `upgrade to Tier 2`, `move R<n> to Verification` or `add a requirement:`, when they answer once
         the reading holds a `decision`, or when `verdicts` names `move`, `amend`, `upgrade` or
         `spec`,** read `answers.md`: it says how each is recorded and what runs.""",
    """     `upgrade to Tier 2`, `move R<n> to Verification`, `add a requirement:`, `change R<n> to:` or
         `drop R<n>`, when they answer once the reading holds a `decision`, or when `verdicts` names
         `move`, `amend`, `rewrite`, `upgrade` or `spec`,** read `answers.md`: it says how each is
         recorded and what runs."""),
    ("""   - **`amend`**: the person's answer adds a requirement to the spec: `answers.md` says what runs.
    """,
    """   - **`amend`**: the person's answer adds a requirement to the spec: `answers.md` says what runs.
       - **`rewrite`**: the person's answer changes or drops a requirement of the spec: `answers.md`
         says what runs.
    """),
    ("""already written by `upgrade`; `spec.md`, edited by `move` on your answer, when a builder asks to
    move a requirement the factory can't check to Verification and you say so;""",
    """already written by `upgrade`; `spec.md`, edited by `move`, `amend` or `rewrite` on your answer,
    when a builder asks to move a requirement the factory can't check to Verification, to add one, or
    to change or drop one, and you say so;"""),
    ("""sound; the person comes back to it with `/sdlc-factory:build`, `/sdlc-factory:spec` or
    `/sdlc:spec`.""",
    """sound; the person comes back to it with `/sdlc-factory:build` or `/sdlc:spec`."""),
    ("""not for drafting a spec alone (/sdlc-factory:spec)""",
    """not for drafting a spec alone (/sdlc:spec)"""),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_docs.py tests/test_skills.py -n 1 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 82%]
    ........................................................................ [ 93%]
    ......................................                                   [100%]
    614 passed in 6.26s

### Call 54

Command:
    sed -n 530,565p tests/test_surface.py; grep -n "def test_build_brings_the_change_up_to_date_before_its_spec_writer" -A16 tests/test_skills.py
Exit: 0
Output:
    def test_the_share_leaves_out_the_unmeasured(tmp_path: Path) -> None:
        """R7: used / (used + unused) per kind and overall, the unmeasured in neither; and the window's
    2650:def test_build_brings_the_change_up_to_date_before_its_spec_writer() -> None:
    2651-    """101 R6: Step 0 runs `fresh` once `start` refuses nothing, before the spec-writer or the
    2652-    WAIT, and keeps `fresh`'s `head` for `verdicts`; Step 1 shows what it did."""
    2653-    build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
    2654-    step0 = build.split("## Step 0")[1].split("## Step 1")[0]
    2655-    blocks = re.findall(r"```bash\n(.*?)```", step0, re.S)
    2656-    assert any("factory.py fresh <NNN>" in b for b in blocks), "fresh runs in Step 0's bash"
    2657-    fresh = build.index("factory.py fresh <NNN>")
    2658-    assert fresh < build.index("--task spec") and fresh < build.index("## Step 2 — WAIT")
    2659-    assert "`head`" in step0 and "fresh" in step0.split("Keep")[-1], "fresh's head is kept"
    2660-    step1 = build.split("## Step 1")[1].split("## Step 2")[0]
    2661-    assert "`behind`" in step1 and "`undo`" in step1 and "held" in step1
    2662-
    2663-
    2664-def test_the_build_skill_handles_every_step_verdicts_names() -> None:
    2665-    """112 R14: every step `loop_state()` (in `run_state.py`, 171) can name has a bullet in the
    2666-    build skill's loop, saying what the supervisor does there: a step with none is one it has no

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py")
    s = p.read_text()
    reps = [
    ('''    ),
        "sdlc-factory:spec",
        "sdlc-factory:build",
        "sdlc-factory:eval",''', '''    ),
        "sdlc-factory:build",
        "sdlc-factory:eval",'''),
    ('''    "sdlc-factory:spec": ["factory.models"],
        "sdlc-factory:build": [''', '''    "sdlc-factory:build": ['''),
    ('''        "sdlc-factory:spec", "sdlc-factory:build", "sdlc-factory:eval", "sdlc-factory:review",
            "sdlc-factory:land", "sdlc-factory:decide", "sdlc-factory:autopilot",''',
    '''        "sdlc-factory:build", "sdlc-factory:eval", "sdlc-factory:review", "sdlc-factory:land",
            "sdlc-factory:decide", "sdlc-factory:autopilot",'''),
    ('''    "sdlc-factory:spec": ["`agent`'s `preview`"],
    ''', ''),
    ('''def test_judging_agents_return_text_the_skill_writes() -> None:
        """The spec-writer, reviewers and approver have no Write, so the skill writes what they
        return, and the spec only after its WAIT."""
        spec = BY_ID["sdlc-factory:spec"].read_text(encoding="utf-8")
        after_wait = spec.split("## Step 2 — WAIT")[1]
        assert "factory.py write-spec <NNN>" in after_wait and "spec.md" in after_wait
        build = BY_ID["sdlc-factory:build"].read_text(encoding="utf-8")''',
    '''def test_judging_agents_return_text_the_skill_writes() -> None:
        """The spec-writer, reviewers and approver have no Write, so the build skill writes what they
        return, and the spec only after its WAIT."""
        build = BY_ID["sdlc-factory:build"].read_text(encoding="utf-8")
        after_wait = build.split("## Step 2 — WAIT")[1]
        assert "factory.py write-spec <NNN>" in after_wait and "spec.md" in after_wait'''),
    ('''@pytest.mark.parametrize("name", ["sdlc-factory:spec", "sdlc-factory:build"])
    def test_the_spec_draft_reaches_spec_md_only_through_write_spec(name: str) -> None:
        """105 R4: each skill shows the draft from the files `agent` wrote, and after the yes copies it
        with `write-spec`; no model types it out again with `Edit`. The spec skill drafts through
        `factory.py agent`, so the `Agent` tool leaves it."""''',
    '''@pytest.mark.parametrize("name", ["sdlc-factory:build"])
    def test_the_spec_draft_reaches_spec_md_only_through_write_spec(name: str) -> None:
        """105 R4: the build skill shows the draft from the files `agent` wrote, and after the yes
        copies it with `write-spec`; no model types it out again with `Edit`."""'''),
    ('''    assert "Edit` the scaffolded" not in text
        if name == "sdlc-factory:spec":
            assert "Agent" not in post["allowed-tools"]
            assert "agent <NNN> --task spec" in before and "run_in_background" in before
    ''', '''    assert "Edit` the scaffolded" not in text
    '''),
    ('''def test_factory_spec_brings_the_change_up_to_date_before_its_spec_writer() -> None:
        """111: the factory's spec skill makes the build skill's own `fresh` call once `start` refuses
        nothing, before the spec-writer and the WAIT, stops on its refusal, and shows `behind`."""
        spec = frontmatter.load(BY_ID["sdlc-factory:spec"]).content
        step0 = spec.split("## Step 0")[1].split("## Step 1")[0]
        blocks = re.findall(r"```bash\\n(.*?)```", step0, re.S)
        call = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>'
        assert any(call in b for b in blocks), "fresh runs in Step 0's bash"
        build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
        assert call in build, "the same call the build skill makes"
        fresh = spec.index("factory.py fresh <NNN>")
        assert fresh < spec.index("--task spec") and fresh < spec.index("## Step 2 — WAIT")
        assert "If `fresh` refuses, show its refusal and stop" in step0
        assert "named exception to" in step0 and "confirm-before-writing" in step0
        shown = spec.split("## Step 1")[1].split("## Step 2")[0]
        assert "`behind`" in shown and "`undo`" in shown


    ''', ''),
    ('''    blocks = re.findall(r"```bash\\n(.*?)```", step0, re.S)
        assert any("factory.py fresh <NNN>" in b for b in blocks), "fresh runs in Step 0's bash"
        fresh = build.index("factory.py fresh <NNN>")''',
    '''    blocks = re.findall(r"```bash\\n(.*?)```", step0, re.S)
        assert any("factory.py fresh <NNN>" in b for b in blocks), "fresh runs in Step 0's bash"
        call = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>'
        assert call in build, "the script's own call, through the plugin's root (111)"
        fresh = build.index("factory.py fresh <NNN>")'''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    p = Path("tests/test_surface.py")
    s = p.read_text()
    old = '''    for name in ("sdlc:spec", "sdlc-factory:spec"):'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, '''    for name in ("sdlc:spec", "sdlc-factory:eval"):'''))
    EOF
    uv run --group dev pytest -q tests/test_skills.py tests/test_surface.py -n 1 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_skills_were_found - AssertionError: assert ...
    FAILED tests/test_surface.py::test_a_skill_is_measured_by_its_own_runs - Asse...
    2 failed, 603 passed in 15.26s

### Call 56

Command:
    uv run --group dev pytest -q tests/test_surface.py::test_a_skill_is_measured_by_its_own_runs -n 0 2>&1 | grep -E "^E " | head -5
Exit: 0
Output:
    E           AssertionError: sdlc-factory:eval
    E           assert 'unmeasured' == 'unused'
    E
    E             - unused
    E             + unmeasured

### Call 57

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, sys
    sys.path.insert(0, "tests")
    from pathlib import Path
    import test_surface as t
    import tempfile
    d = Path(tempfile.mkdtemp())
    t.sdlc.factory_enabled = lambda home: (True, "project")
    root = t._repo(d)
    t._close(root, "001-reopen-drafts", t.SHIP_RAN, t.TOOLS)
    s = t._surface(root)
    for it in s["items"] if isinstance(s, dict) and "items" in s else s:
        if it.get("kind") == "skill":
            print(it["name"], it["state"], it.get("why"))
    EOF
Exit: 0
Output:
    sdlc:health unmeasured runs outside a change's sessions
    sdlc:idea unmeasured runs outside a change's sessions
    sdlc:intent unused None
    sdlc:publish unmeasured runs outside a change's sessions
    sdlc:release unmeasured runs outside a change's sessions
    sdlc:retro unmeasured runs outside a change's sessions
    sdlc:setup unmeasured runs outside a change's sessions
    sdlc:ship used None
    sdlc:spec unused None
    sdlc:status unmeasured runs outside a change's sessions
    sdlc:triage unmeasured runs outside a change's sessions
    sdlc:uninstall unmeasured runs outside a change's sessions
    sdlc:update unmeasured runs outside a change's sessions
    sdlc-factory:autopilot unmeasured runs outside a change's sessions
    sdlc-factory:build unused None
    sdlc-factory:decide unmeasured runs outside a change's sessions
    sdlc-factory:eval unmeasured runs outside a change's sessions
    sdlc-factory:land unused None
    sdlc-factory:review unmeasured runs outside a change's sessions
    sdlc-factory:spec unused None

### Call 58

Command:
    sed -i '' 's/    for name in ("sdlc:spec", "sdlc-factory:eval"):/    for name in ("sdlc:spec", "sdlc-factory:build"):/' tests/test_surface.py 2>/dev/null; grep -n '"sdlc:spec", "sdlc-factory' tests/test_surface.py
Exit: 0
Output:
    545:    for name in ("sdlc:spec", "sdlc-factory:build"):

### Call 59

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/prompts/common.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/build/answers.md
     M scripts/run_records.py
     M tests/prompts/direct.txt
     M tests/test_autopilot.py
     M tests/test_factory_docs.py
     M tests/test_factory_loop.py
     M tests/test_factory_sweep.py
     M tests/test_skills.py
     M tests/test_surface.py
    ?? .sdlc/work/517-retire-factory-spec/

### Call 60

Command:
    sed -n 486,520p tests/test_factory_depth.py; echo ----; sed -n 696,722p tests/test_factory_depth.py
Exit: 75
Output:
    517-retire-factory-spec: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    s = p.read_text()
    reps = [
    ('''def test_no_build_question_for_a_refusal_or_a_tier_1_spec(tmp_path, capsys) -> None:
        root = _change(tmp_path, 2, "test")
        assert _question(root, capsys) is None, "a test change with no decision is refused"
        _, out = _run(capsys, factory.cmd_start, _change(tmp_path / "b", 1, "plan"), "008", "spec")
        assert out["refusals"] and out["question"] is None, "a Tier 1 change has no spec to ask about"
    ''', '''def test_no_build_question_for_a_refusal(tmp_path, capsys) -> None:
        root = _change(tmp_path, 2, "test")
        assert _question(root, capsys) is None, "a test change with no decision is refused"
    '''),
    ('''def test_start_words_the_spec_question(tmp_path, capsys) -> None:
        """2026-11-18-10: the spec gate's question is the script's, as the build gate's is."""
        _, out = _run(capsys, factory.cmd_start, _change(tmp_path, 2, "plan"), "008", "spec")
        assert out["question"] == (
            f"Write this as .sdlc/work/{NAME}/spec.md and advance the change to stage: design? "
            "(yes / revise a requirement)"
        )


    ''', ''),
    ('''def test_no_preview_for_spec_or_a_refusal(tmp_path, capsys) -> None:
        out = _preview(_change(tmp_path, 2, "plan"), capsys, "spec")
        assert out["question"] and out["preview"] is None, "the draft doesn't exist yet"
        out = _preview(_change(tmp_path / "b", 2, "test"), capsys)
    ''', '''def test_no_preview_for_a_refusal(tmp_path, capsys) -> None:
        out = _preview(_change(tmp_path / "b", 2, "test"), capsys)
    '''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "def _preview" -A6 tests/test_factory_depth.py
Exit: 0
Output:
    514:def _preview(root: Path, capsys, purpose: str = "build") -> dict:
    515-    _, out = _run(capsys, factory.cmd_start, root, "008", purpose)
    516-    return out
    517-
    518-
    519-def test_start_build_previews_the_run(tmp_path, capsys) -> None:
    520-    """210 R6: the run the yes approves, from the same `start` output and base-branch check as

### Call 62

Command:
    grep -n "_preview(.*capsys, \"" tests/test_factory_depth.py; grep -n "NAME\b" tests/test_factory_depth.py | head -3
Exit: 0
Output:
    21:    NAME,
    157:    _git(root, "checkout", "-q", NAME)
    281:    folder = root / ".sdlc" / "work" / NAME

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    s = p.read_text()
    reps = [
    ('''    assert json.loads((folder / "shown").read_text(encoding="utf-8"))["spec"] is None
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "spec")
        assert code == 1 and out["refusals"], "a seed starts only a build"
    ''', '''    assert json.loads((folder / "shown").read_text(encoding="utf-8"))["spec"] is None
    '''),
    ('''    args = factory.argparse.Namespace(id="008", purpose="spec", model="fable")
        assert factory.cli_start(tmp_path, args) == 0
        assert started == [(tmp_path, "008", "spec", "fable")] and len(seen) == 2''',
    '''    args = factory.argparse.Namespace(id="008", purpose="build", model="fable")
        assert factory.cli_start(tmp_path, args) == 0
        assert started == [(tmp_path, "008", "build", "fable")] and len(seen) == 2'''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 2100,2140p tests/test_factory_seed.py
Exit: 0
Output:
        root = _change(tmp_path, tier=2, stage="plan")
        files, status = _tree(root), _git(root, "status", "--porcelain", "--untracked-files=all")
        code, out = _run(capsys, factory.cmd_start, root, "008", purpose)
        assert code == 0 and out["refusals"] == [], out
        notes = out["notes"]
        assert Path(notes["path"]).is_absolute(), notes
        assert Path(notes["path"]).resolve() == (root / CHANGE_NOTES).resolve()
        assert (notes["exists"], notes["lines"]) == (False, None)
        after = _tree(root)
        assert {k for k in after if files.get(k) != after[k]} == {REPORTS_IGNORE}
        Path(notes["path"]).write_text(NOTES, encoding="utf-8", newline="\n")
        assert _git(root, "status", "--porcelain", "--untracked-files=all") == status
        code, out = _run(capsys, factory.cmd_start, root, "008", purpose)
        assert code == 0 and (out["notes"]["exists"], out["notes"]["lines"]) == (True, 3), out


    def _notes_line(rel: str, lines: int) -> str:
        return (
            f"Design notes: {rel} ({lines} lines), read by the spec-writer and kept, ignored, in the "
            "change's worktree"

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    s = p.read_text()
    old = '''@pytest.mark.parametrize("purpose", ["spec", "build"])
    def test_start_gives_a_change_the_notes_path(tmp_path, capsys, purpose) -> None:
        """486 R7: `start --for spec|build` makes the change's checkout's `.sdlc/reports/` ignore
        itself, writing nothing else, and gives `notes`: the absolute path to write, whether they
        exist, their line count; a notes file written there is never in `git status`. A refused
        start writes nothing and gives none."""
        refused = _change(tmp_path / "t1", tier=1, stage="plan")
        if purpose == "spec":
            code, out = _run(capsys, factory.cmd_start, refused, "008", purpose)
            assert code == 1 and out["notes"] is None, out
            assert not (refused / ".sdlc" / "reports").exists()
        root = _change(tmp_path, tier=2, stage="plan")'''
    new = '''def test_start_gives_a_change_the_notes_path(tmp_path, capsys) -> None:
        """486 R7: `start --for build` makes the change's checkout's `.sdlc/reports/` ignore itself,
        writing nothing else, and gives `notes`: the absolute path to write, whether they exist, their
        line count; a notes file written there is never in `git status`. A refused start writes
        nothing and gives none."""
        purpose = "build"
        refused = _change(tmp_path / "t2", tier=2, stage="test")
        code, out = _run(capsys, factory.cmd_start, refused, "008", purpose)
        assert code == 1 and out["notes"] is None, out
        assert not (refused / ".sdlc" / "reports").exists()
        root = _change(tmp_path, tier=2, stage="plan")'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    sed -n 370,400p tests/test_factory_agent.py
Exit: 0
Output:
        fable = out["fable"]
        assert (fable["chosen"], fable["round"], fable["roles"]) == (True, 1, ["builder"])
        assert (fable["offered"], fable["recommended"], fable["why"]) == (False, False, [])
        assert fable["preview"] == out["preview"]
        for level in ("light", "full"):
            assert out["models_at"][level]["builder"] == "fable"
            assert out["efforts_at"][level]["builder"] == "high"
            assert out["models_at"][level]["approver"] == "opus", "only the builder"
        assert not (folder / factory.FABLE_RECORD).exists(), "start shows it; fable records it"
        code, out = _run(capsys, factory.cmd_start, root, "008", "build")
        assert code == 0 and out["fable"] is None and out["models_at"]["full"]["builder"] == "opus"

        spec = _change(tmp_path / "spec", tier=2, stage="plan")
        code, out = _run(capsys, factory.cmd_start, spec, "008", "spec", "fable")
        assert code == 1 and any("--model fable" in r for r in out["refusals"]), out

        _staged(root, "build")
        code, out = _run(capsys, factory.cmd_start, root, "008", "build", "fable")
        assert code == 1 and any("Fable starts only with a new session" in r
                                 for r in out["refusals"]), out  # fmt: skip

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_agent.py")
    s = p.read_text()
    reps = [
    ('''    the Fable effort, in a `fable` object, and writes no record; it refuses `--for spec`, a run
        whose next builder session is resumed, and autopilot, writing nothing."""''',
    '''    the Fable effort, in a `fable` object, and writes no record; it refuses a run whose next
        builder session is resumed, and autopilot, writing nothing."""'''),
    ('''    spec = _change(tmp_path / "spec", tier=2, stage="plan")
        code, out = _run(capsys, factory.cmd_start, spec, "008", "spec", "fable")
        assert code == 1 and any("--model fable" in r for r in out["refusals"]), out

    ''', ''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -rn '"spec", "fable"\|, "spec")$\|"--for", "spec"\|--for spec' tests/*.py | head
Exit: 0
Output:
    tests/test_factory_seed.py:2167:    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "spec")
    tests/test_factory_decisions.py:1422:    code, out = _run(capsys, factory.cmd_start, root, "008", "spec")
    tests/test_factory_loop.py:185:    _, out = _run(capsys, factory.cmd_start, root, "008", "spec")

### Call 66

Command:
    sed -n 2155,2175p tests/test_factory_seed.py; echo ----; sed -n 1410,1430p tests/test_factory_decisions.py; echo -----; sed -n 170,195p tests/test_factory_loop.py
Exit: 0
Output:
        _git(root, "merge", "-q", "--ff-only", "main")
        _, out = _run(capsys, factory.cmd_start, root, "008", purpose)
        assert (out["base"], out["behind"]) == ("main", 0)
        _git(root, "branch", "-q", "-m", "main", "trunk")
        _, out = _run(capsys, factory.cmd_start, root, "008", purpose)
        assert (out["base"], out["behind"]) == (None, None), "no base, no count"


    def test_a_tier_1_spec_is_told_its_approach_is_the_spec(tmp_path, capsys) -> None:
        root = _change(tmp_path, 1, "plan")
        _, out = _run(capsys, factory.cmd_start, root, "008", "spec")
        assert any("Approach is the spec" in r for r in out["refusals"])


    def test_start_refuses_outside_the_changes_own_worktree(tmp_path, capsys) -> None:
        root = _change(tmp_path, branch="main-ish")
        code, out = _run(capsys, factory.cmd_start, root, "008", "build")
        assert code == 1 and "own worktree" in out["refusals"][0]
        code, out = _run(capsys, factory.cmd_start, _change(tmp_path / "b"), "9", "build")
        assert code == 1, "id 9 doesn't name 008-reopen-drafts"

### Call 67

Command:
    sed -n 155,170p tests/test_factory_loop.py; grep -n '"spec"' tests/test_factory_loop.py | head; grep -n "purpose" tests/test_factory_decisions.py | head
Exit: 0
Output:
    )
    def test_start_checks_the_tier_and_stage(tmp_path, capsys, tier, stage, purpose, ok) -> None:
        root = _change(tmp_path, tier, stage)
        code, out = _run(capsys, factory.cmd_start, root, "008", purpose)
        assert (code == 0) is ok and (not out["refusals"]) is ok, out["refusals"]
        assert out["head"] == _git(root, "rev-parse", "--short", "HEAD")
        if ok:
            assert out["change"] == NAME and out["max_runs"] == 29, "2 + 3 rounds × (4 + 1 + 2 + 2)"


    @pytest.mark.parametrize("purpose", ["build", "spec"])
    def test_start_says_how_far_behind_the_base_the_change_is(tmp_path, capsys, purpose) -> None:
        """101 R1: the base branch and how many of its commits `HEAD` lacks, writing nothing."""
        root = _change(tmp_path, 2, "plan")
        _main_moves(root, "one.txt", "two.txt")
    147:        (2, "plan", "spec", True),
    148:        (2, "design", "spec", False),
    149:        (1, "plan", "spec", False),
    166:@pytest.mark.parametrize("purpose", ["build", "spec"])
    185:    _, out = _run(capsys, factory.cmd_start, root, "008", "spec")

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    ('''# What each step may start from. A build left at `stage: build` by a run that stopped resumes; a
    # Tier 2 at `plan` starts with the spec-writer's draft, shown before the run's one gate.
    STARTS = {
        "spec": {(2, "plan")},
        "build": {(2, "plan"), (2, "design"), (2, "build"), (1, "plan"), (1, "build")},
    }''',
    '''# What each step may start from: a build alone, since the factory's spec skill was retired (517).
    # A build left at `stage: build` by a run that stopped resumes; a Tier 2 at `plan` starts with the
    # spec-writer's draft, shown before the run's one gate.
    STARTS = {
        "build": {(2, "plan"), (2, "design"), (2, "build"), (1, "plan"), (1, "build")},
    }'''),
    ('''def spec_question(root: Path, change: str) -> str:
        """The spec gate's question, worded here as `build_question()` is, so the skill never words
        its own: the folder its yes writes `spec.md` into, and the stage it moves to."""
        return (
            f"Write this as {work_rel(root)}/{change}/spec.md and advance the change to stage: design? "
            "(yes / revise a requirement)"
        )


    ''', ''),
    ('''    `model` `fable` shows the run with the builder on Fable (454 R8), recorded by `fable` after the
        yes, never here. A spec or a build that may start gives `notes`, the design notes' absolute''',
    '''    `model` `fable` shows the run with the builder on Fable (454 R8), recorded by `fable` after the
        yes, never here. A build that may start gives `notes`, the design notes' absolute'''),
    ('''    if purpose in ("spec", "build") and not out["refusals"]:
            _reports(root)''',
    '''    if purpose == "build" and not out["refusals"]:
            _reports(root)'''),
    ('''            f"{purpose} starts from {allowed}; {folder.name} is tier {tier} at stage: {stage}"
            )
            if purpose == "spec" and tier == 1:
                out["refusals"].append("a Tier 1 change has no spec: its intent's Approach is the spec")
    ''',
    '''            f"{purpose} starts from {allowed}; {folder.name} is tier {tier} at stage: {stage}"
            )
    '''),
    ('''    # Each gate's question, worded by the script. The build gate's gate and depth clauses are the
        # base branch's, so with none it refuses rather than say there is no gate.
        if purpose == "spec" and not out["refusals"]:
            out["question"] = spec_question(root, folder.name)
        if purpose == "build"''',
    '''    # The gate's question, worded by the script. Its gate and depth clauses are the base
        # branch's, so with none it refuses rather than say there is no gate.
        if purpose == "build"'''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "spec_question" -r plugins scripts tests | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 69

Command:
    grep -n "fable_refusals(" plugins/factory/scripts/*.py; grep -n 'if purpose != "build":' -B2 -A4 plugins/factory/scripts/factory.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2573:    `--model fable` names, or why it can't (`fable_refusals()`, 454 R8); `fable` (the command)
    plugins/factory/scripts/factory.py:2639:        out["refusals"] += fable_refusals(root, purpose, stage, out)
    plugins/factory/scripts/factory.py:5864:def fable_refusals(root: Path, purpose: str, stage: str | None, start: dict) -> list[str]:
    plugins/factory/scripts/factory.py:12591:        refusals += fable_refusals(main, purpose, None, out)
    5869-    if autopilot_running(root):
    5870-        out.append("autopilot never runs a session on Fable: only the person's word puts one there")
    5871:    if purpose != "build":
    5872-        out.append(f"--model fable is for --for build: the builder alone runs on Fable, not a "
    5873-                   f"{purpose}")  # fmt: skip
    5874-    if stage == "build" or start.get("upgraded") or start.get(REASK) or start.get("patch"):
    5875-        out.append(
    --
    12572-    spec_draft = folder / run_records.SPEC_DRAFT
    12573-    no_spec = f"no spec draft yet: run agent {seed} --task spec first"
    12574:    if purpose != "build":
    12575-        refusals.append(f"a seed starts only a build, not a {purpose}: /sdlc-factory:build {seed}")
    12576-    elif ids is None:
    12577-        refusals.append(f"no entry.md in {out['folder']}: run seed {seed} first")
    12578-    elif text is None:

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    ('''        out["refusals"] += fable_refusals(root, purpose, stage, out)''',
     '''        out["refusals"] += fable_refusals(root, stage, out)'''),
    ('''        refusals += fable_refusals(main, purpose, None, out)''',
     '''        refusals += fable_refusals(main, None, out)'''),
    ('''def fable_refusals(root: Path, purpose: str, stage: str | None, start: dict) -> list[str]:''',
     '''def fable_refusals(root: Path, stage: str | None, start: dict) -> list[str]:'''),
    ('''    if purpose != "build":
            out.append(f"--model fable is for --for build: the builder alone runs on Fable, not a "
                       f"{purpose}")  # fmt: skip
    ''', ''),
    ('''    if purpose != "build":
            refusals.append(f"a seed starts only a build, not a {purpose}: /sdlc-factory:build {seed}")
        elif ids is None:''',
     '''    if ids is None:'''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 5862,5870p plugins/factory/scripts/factory.py; grep -n "def cmd_seed_start" -A12 plugins/factory/scripts/factory.py | head -14
Exit: 0
Output:
    def fable_refusals(root: Path, stage: str | None, start: dict) -> list[str]:
        """Why `--model fable` can't name Fable for this run (454 R8): autopilot's run, a spec's
        gate, or a next builder session that would be resumed, not new: a patch round's always is
        (456 R9)."""
        out = []
        if autopilot_running(root):
            out.append("autopilot never runs a session on Fable: only the person's word puts one there")
    12530:def cmd_seed_start(root: Path, seed: str, purpose: str, model: str | None = None) -> int:
    12531-    """Whether a build may start on seed `seed`'s drafts, and what it will run with, as `start`
    12532-    says for a change: the run's fields for the draft's tier, the seed's, and the question and
    12533-    preview the script words (`seed_question()`, `seed_preview()`), for the group `entry.md` holds
    12534-    (`ids`) and the base branch's `commands.worktree_setup`. Its one write is `shown`, in the seed
    12535-    folder: the hashes of the draft intent and a Tier 2's spec draft, the ids and the setup
    12536-    command, and the design notes' hash or null, which `open-seed` checks before it makes the
    12537-    change. Refused, writing nothing, for
    12538-    any purpose but a build, with no `entry.md` or no draft, a tier that isn't 1 or 2, no slug, a
    12539-    Tier 2 with no spec draft, a nit of the group missing from the drafts' `Nits taken in:` line
    12540-    (`missing_nits()`), a `depends_on:` that leaves out a change the group's `After:` seeds wait
    12541-    on (`missing_waits()`), or no base. A Tier 2 with no spec draft, no nit in the group and a
    12542-    `depends_on:` wait is asked the hold alone (`hold_only`, 294 R9): it opens with no spec,

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    ('''    """Why `--model fable` can't name Fable for this run (454 R8): autopilot's run, a spec's
        gate, or a next builder session that would be resumed, not new: a patch round's always is
        (456 R9)."""''',
    '''    """Why `--model fable` can't name Fable for this run (454 R8): autopilot's run, or a next
        builder session that would be resumed, not new: a patch round's always is (456 R9). `start`
        takes `--for build` alone, so the run is always a build's."""'''),
    ('''    change. Refused, writing nothing, for
        any purpose but a build, with no `entry.md` or no draft,''',
    '''    change. Refused, writing nothing, with no `entry.md` or no draft,'''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_factory_seed.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_holding.py -n 1 2>&1 | grep -E "FAILED|passed|failed" | head -30
Exit: 0
Output:
    FAILED tests/test_factory_loop.py::test_start_checks_the_tier_and_stage[2-plan-spec-True]
    FAILED tests/test_factory_loop.py::test_start_checks_the_tier_and_stage[2-design-spec-False]
    FAILED tests/test_factory_loop.py::test_start_checks_the_tier_and_stage[1-plan-spec-False]
    FAILED tests/test_factory_loop.py::test_start_says_how_far_behind_the_base_the_change_is[spec]
    FAILED tests/test_factory_loop.py::test_a_tier_1_spec_is_told_its_approach_is_the_spec
    FAILED tests/test_factory_decisions.py::test_start_refuses_a_ready_or_unreadable_test_change
    FAILED tests/test_factory_seed.py::test_the_seed_question_shows_the_notes - a...
    7 failed, 828 passed in 272.75s (0:04:32)

### Call 72

Command:
    sed -n 138,156p tests/test_factory_loop.py
Exit: 0
Output:
        assert factory.max_runs(cfg) == 2 + 3 * (3 + 1 + 2 + 2)


    # ---------------------------------------------------------------- start


    @pytest.mark.parametrize(
        "tier, stage, purpose, ok",
        [
            (2, "plan", "spec", True),
            (2, "design", "spec", False),
            (1, "plan", "spec", False),
            (2, "design", "build", True),
            (2, "plan", "build", True),  # the supervisor has the spec-writer draft the spec first
            (1, "plan", "build", True),
            (2, "build", "build", True),
            (2, "test", "build", False),
        ],
    )

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_loop.py")
    s = p.read_text()
    reps = [
    ('''        (2, "plan", "spec", True),
            (2, "design", "spec", False),
            (1, "plan", "spec", False),
            (2, "design", "build", True),''', '''        (2, "design", "build", True),'''),
    ('''@pytest.mark.parametrize("purpose", ["build", "spec"])
    def test_start_says_how_far_behind_the_base_the_change_is(tmp_path, capsys, purpose) -> None:
        """101 R1: the base branch and how many of its commits `HEAD` lacks, writing nothing."""
    ''', '''def test_start_says_how_far_behind_the_base_the_change_is(tmp_path, capsys) -> None:
        """101 R1: the base branch and how many of its commits `HEAD` lacks, writing nothing."""
        purpose = "build"
    '''),
    ('''def test_a_tier_1_spec_is_told_its_approach_is_the_spec(tmp_path, capsys) -> None:
        root = _change(tmp_path, 1, "plan")
        _, out = _run(capsys, factory.cmd_start, root, "008", "spec")
        assert any("Approach is the spec" in r for r in out["refusals"])


    ''', ''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    p = Path("tests/test_factory_decisions.py")
    s = p.read_text()
    old = '''    assert code == 1 and any("no decision.md" in r for r in out["refusals"])
        decision.write_text(RECONSIDERED, encoding="utf-8")
        code, out = _run(capsys, factory.cmd_start, root, "008", "spec")
        assert code == 1 and "restart" not in out, "a spec never restarts"
    '''
    new = '''    assert code == 1 and any("no decision.md" in r for r in out["refusals"])
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    p = Path("tests/test_factory_seed.py")
    s = p.read_text()
    old = '''    root, folder = _seeded(tmp_path, capsys, 1)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "spec")
        assert code == 1 and out["notes"] == {"path": SEED_NOTES, "exists": False, "lines": None}
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")'''
    new = '''    root, folder = _seeded(tmp_path, capsys, 1)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "RECONSIDERED" tests/test_factory_decisions.py | head -3
Exit: 0
Output:
    21:    RECONSIDERED,
    1399:    assert restart["reasons"] == RECONSIDERED and out["spec"] is False
    1607:    (folder / "decision.md").write_text(RECONSIDERED, encoding="utf-8")

### Call 74

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_factory_seed.py -n 1 -k "start or notes" 2>&1 | grep -E "FAILED|passed|failed" | head
Exit: 0
Output:
    65 passed in 42.87s

### Call 75

Command:
    git rm -rq plugins/factory/skills/spec && git reset -q -- plugins/factory/skills/spec && ls plugins/factory/skills/ && uv run --group dev pytest -q tests/test_skills.py tests/test_surface.py -n 1 2>&1 | tail -2
Exit: 0
Output:
    autopilot
    build
    decide
    eval
    land
    review
    FAILED tests/test_surface.py::test_a_command_whose_recorded_callers_never_ran_is_unmeasured
    2 failed, 591 passed in 19.25s

### Call 76

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_surface.py -n 1 2>&1 | grep -E "^(E  |FAILED)" | head -20
Exit: 0
Output:
    E       AssertionError: assert {'sdlc-factor...lc:ship', ...} <= {'sdlc-factor...:review', ...}
    E
    E         Extra items in the left set:
    E         'sdlc-factory:spec'
    E           AssertionError: factory.py:write-spec
    E           assert ('unmeasured'...e's sessions") == ('unmeasured'...ts calls ran')
    E
    E             At index 1 diff: "runs outside a change's sessions" != 'no skill that records its calls ran'
    E             Use -v to get more diff
    FAILED tests/test_surface.py::test_every_skill_says_where_it_runs - Assertion...
    FAILED tests/test_surface.py::test_a_command_whose_recorded_callers_never_ran_is_unmeasured

### Call 77

Command:
    grep -n "sdlc-factory:spec\|factory:spec\|write-spec" tests/test_surface.py scripts/retro.py | head; grep -n "def test_every_skill_says_where_it_runs" -A16 tests/test_surface.py; grep -n "def test_a_command_whose_recorded_callers_never_ran_is_unmeasured" -A20 tests/test_surface.py
Exit: 0
Output:
    507-    tmp_path: Path, monkeypatch
    508-) -> None:
    509-    """345 R2: a command no call counted, whose every caller that records its calls didn't run
    510-    in a window that recorded skills, is unmeasured: no record could have shown its call."""
    511-    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))
    512-    root = _repo(tmp_path)
    513-    _close(root, "001-reopen-drafts", SHIP_RAN, TOOLS)
    514-    s = _surface(root)
    515-    assert sdlc.retro.IDLE_CALLER_WHY == "no skill that records its calls ran"
    516-    for name in ("sdlc.py:mark-spec", "factory.py:write-spec"):
    517-        item = _item(s, "command", name)
    518-        assert (item["state"], item["why"]) == ("unmeasured", sdlc.retro.IDLE_CALLER_WHY), name
    519-
    520-
    521-def test_a_command_its_recorded_caller_ran_without_is_unused(tmp_path: Path) -> None:
    522-    """345 R3: a recorded caller that ran and never called it leaves a command unused."""
    523-    root = _repo(tmp_path)
    524-    _close(root, "001-reopen-drafts", SKILLS, TOOLS)
    525-    assert _item(_surface(root), "command", "sdlc.py:mark-spec")["state"] == "unused"
    526-

### Call 78

Command:
    grep -n "IDLE_CALLER_WHY\|OUTSIDE_WHY\|runs outside a change's sessions\|def _callers\|SKILL_RUNS = " scripts/retro.py | head; grep -n "SKILL_RUNS = {" -A30 scripts/retro.py | grep -n "factory" 
Exit: 0
Output:
    3970:SKILL_RUNS = {
    4005:OUTSIDE_WHY = "runs outside a change's sessions"
    4012:IDLE_CALLER_WHY = "no skill that records its calls ran"
    4067:def _callers(factory: bool) -> dict[str, set[str]]:
    4375:    be known (`UNRECORDED_WHY`), and with none of them run it is `IDLE_CALLER_WHY`.
    4378:    `no change recorded it` when that is a reader's why, else `IDLE_CALLER_WHY` when that is,
    4387:            why = OUTSIDE_WHY
    4391:            why = OUTSIDE_WHY
    4395:            why = IDLE_CALLER_WHY
    4412:                window = (UNRECORDED_WHY, IDLE_CALLER_WHY)
    16:3985-    "sdlc-factory:autopilot": "outside",
    17:3986-    "sdlc-factory:build": "supervised",
    18:3987-    "sdlc-factory:decide": "outside",
    19:3988-    "sdlc-factory:eval": "outside",
    20:3989-    "sdlc-factory:land": "supervised",
    21:3990-    "sdlc-factory:review": "outside",
    25:3994-# name on the next line. `factory.py` is never imported; the copy is pinned to both registries.
    28:3997-SCRIPT_CALL_RE = re.compile(r"scripts/(sdlc\.py|factory\.py)['\"]?\s+([a-z][a-z0-9-]*)")
    31:4000-TOOL_CALL_RE = re.compile(r"^(?:Bash|PowerShell):(sdlc\.py|factory\.py):([a-z][a-z0-9-]*)$")

### Call 79

Command:
    sed -n 3960,4012p scripts/retro.py; sed -n 4370,4400p scripts/retro.py
Exit: 0
Output:
        recorded = {k: any(_recorded(c, k) for c in changes) for k in ("skill", "command")}

        def measured(kind: str, name: str) -> tuple[int, str | None]:
            n = uses[(kind, name)]
            inside = [s for s in callers.get(name, ()) if _skill_where(s) == "inside"]
            if kind == "skill" and _skill_where(name) == "outside":
                why = OUTSIDE_WHY
            elif kind == "command" and not callers.get(name):
                why = NO_CALLER_WHY
            elif kind == "command" and not inside:
                why = OUTSIDE_WHY
            elif not recorded[kind] or (kind == "command" and not n and not recorded["skill"]):
                why = UNRECORDED_WHY
            elif kind == "command" and not any(uses[("skill", s.partition("/")[0])] for s in inside):
                why = IDLE_CALLER_WHY
            else:
                why = None
            return n, why

        out = []

### Call 80

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_surface.py")
    s = p.read_text()
    reps = [
    ('''    for name in ("sdlc.py:mark-spec", "factory.py:write-spec"):
            item = _item(s, "command", name)
            assert (item["state"], item["why"]) == ("unmeasured", sdlc.retro.IDLE_CALLER_WHY), name
    ''', '''    item = _item(s, "command", "sdlc.py:mark-spec")
        assert (item["state"], item["why"]) == ("unmeasured", sdlc.retro.IDLE_CALLER_WHY), item
        # 517: the factory's spec skill, the one caller of `write-spec` that recorded its calls, is
        # retired; the build's supervisor never records them.
        item = _item(s, "command", "factory.py:write-spec")
        assert (item["state"], item["why"]) == ("unmeasured", sdlc.retro.OUTSIDE_WHY), item
    '''),
    ('''    assert folders - set(sdlc.metrics.SKILL_STAGE) - set(runs) == set()
        assert set(sdlc.metrics.SKILL_STAGE) <= folders
    ''', '''    assert folders - set(sdlc.metrics.SKILL_STAGE) - set(runs) == set()
        # A retired skill's name stays, read from past transcripts for good (517 R5).
        assert set(sdlc.metrics.SKILL_STAGE) - folders <= {"sdlc-factory:spec"}
    '''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py tests/test_surface.py -n 1 2>&1 | tail -2
Exit: 0
Output:
    .................                                                        [100%]
    593 passed in 14.69s

### Call 81

Command:
    sed -n 1050,1062p tests/test_board.py; sed -n 1576,1590p tests/test_board.py
Exit: 0
Output:
        assert cards["021-spec-waits"]["next"] == (
            "answer the spec draft's question in the session running /sdlc-factory:spec 021 (rerun "
            "it if that session ended)"
        )

        ("factory building", {"stage": "build", "mode": "factory", "built": [1]},
         "the factory is building it: wait for its decision"),
        # 319: a spec the factory drafts, running and waiting on the person's yes.
        ("spec running",
         {"stage": "plan", "mode": "factory", "progress": {"kind": "spec", "paused": False}},
         "the factory is drafting its spec: wait for it, or /sdlc-factory:spec 016 if its session "
         "ended"),
        ("spec waits",
         {"stage": "plan", "mode": "factory", "progress": {"kind": "spec", "paused": True}},
         "answer the spec draft's question in the session running /sdlc-factory:spec 016 (rerun it "
         "if that session ended)"),
        ("red gate", {"gate": {"current": True, "verdict": "FAIL"}},
         "the gate is red: read build/gate.md, fix it, then sdlc.py gate 016"),
        # 291 R13: a change held until what it waits on lands.
        ("held", {"held": ["288"], "waits_on": ["288"]},

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    reps = [
    ('''        "the factory is drafting its spec: wait for it, or /sdlc-factory:spec 020 if its "
            "session ended"''', '''        "the factory is drafting its spec: wait for it, or /sdlc-factory:build 020 if its "
            "session ended"'''),
    ('''        "answer the spec draft's question in the session running /sdlc-factory:spec 021 (rerun "
            "it if that session ended)"''', '''        "answer the spec draft's question in the session running /sdlc-factory:build 021 (rerun "
            "it if that session ended)"'''),
    ('''     "the factory is drafting its spec: wait for it, or /sdlc-factory:spec 016 if its session "
         "ended"),''', '''     "the factory is drafting its spec: wait for it, or /sdlc-factory:build 016 if its session "
         "ended"),'''),
    ('''     "answer the spec draft's question in the session running /sdlc-factory:spec 016 (rerun it "
         "if that session ended)"),''', '''     "answer the spec draft's question in the session running /sdlc-factory:build 016 (rerun it "
         "if that session ended)"),'''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py -n 1 -k "spec" 2>&1 | tail -4
Exit: 0
Output:
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[spec waits-held]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[spec waits-upgraded]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[spec waits-its stage's step]
    11 failed, 18 passed, 27 skipped in 5.38s

### Call 83

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    s = p.read_text()
    reps = [
    ('''                "answer the spec draft's question in the session running /sdlc-factory:spec "''',
     '''                "answer the spec draft's question in the session running /sdlc-factory:build "'''),
    ('''            f"/sdlc-factory:spec {entry['id']} if its session ended"''',
     '''            f"/sdlc-factory:build {entry['id']} if its session ended"'''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py -n 1 -k "spec" 2>&1 | tail -2
Exit: 0
Output:
    .....ss..ss......ssssssss..ssssssssssssss.s.............                 [100%]
    29 passed, 27 skipped in 3.76s

### Call 84

Command:
    sed -n 318,362p scripts/metrics.py; sed -n 1590,1596p scripts/metrics.py
Exit: 0
Output:
        "ship": "ship",
        "shipped": "ship",
    }
    # Where each gated skill's WAIT falls among its stops: last, after an interview or a draft, or
    # first_approval, for the factory's build, whose yes comes before an unattended run: a revise of
    # the spec draft shown before it is a question, never the gate.
    GATES = {
        "sdlc:intent": "last",
        "sdlc:spec": "last",
        "sdlc:ship": "last",
        "sdlc:close": "last",
        "sdlc-factory:spec": "last",
        "sdlc-factory:build": "first_approval",
        "sdlc-factory:land": "first_approval",
    }

    # Not retro's `rework` (a later change fixing this one): the trial and error inside one change, the
    # happy path it measures against, and spikes, deliberate trial and error reported apart.
    HAPPY_STAGES = ("intent", "design", "build", "test", "ship", "close")
    SPEC_SKILLS = ("sdlc:spec", "sdlc-factory:spec")

### Call 85

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/metrics.py")
    s = p.read_text()
    reps = [
    ('''# The skills that run each stage's step as their own: a `step` under any other skill, or none, is
    # that stage run by hand (`by_hand()`). `/sdlc:drop` runs `close` to record a drop.
    BY_HAND_OPENERS = {''',
    '''# The skills that run each stage's step as their own: a `step` under any other skill, or none, is
    # that stage run by hand (`by_hand()`). `/sdlc:drop` runs `close` to record a drop.
    # `sdlc-factory:spec` here, in `SKILL_STAGE`, `GATES` and `SPEC_SKILLS` is a retired skill (517):
    # its name is read from past transcripts, and kept for good, never a shim to remove.
    BY_HAND_OPENERS = {'''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -n 1 2>&1 | tail -2
Exit: 0
Output:
    ........................................................                 [100%]
    272 passed in 2.70s

### Call 86

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_feature_map.py")
    s = p.read_text()
    reps = [
    ('''    r"prompts/(land-)?verify\\.md",
    )''', '''    r"prompts/(land-)?verify\\.md",
        # 517: the factory's spec skill, retired; its spec-writer agent keeps its name.
        r"sdlc-factory:spec(?![\\w-])",
    )'''),
    ('''        "agents/verifier.md", "prompts/verify.md", "prompts/land-verify.md",
        ]  # fmt: skip''', '''        "agents/verifier.md", "prompts/verify.md", "prompts/land-verify.md",
            "run /sdlc-factory:spec 001",
        ]  # fmt: skip'''),
    ('''        "\\n".join(names) + "\\nsdlc.py checks 001\\nsdlc.py vet --strict\\n", encoding="utf-8"''',
     '''        "\\n".join(names) + "\\nsdlc.py checks 001\\nsdlc.py vet --strict\\nsdlc-factory:spec-writer\\n",
            encoding="utf-8",'''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 338,360p tests/test_feature_map.py; uv run --group dev pytest -q tests/test_feature_map.py -n 0 -k retired_name 2>&1 | grep -E "^E  " | head
Exit: 0
Output:
            "sdlc-factory:verifier", "--task land-verify", "agent 001 --task verify",
            "agents/verifier.md", "prompts/verify.md", "prompts/land-verify.md",
            "run /sdlc-factory:spec 001",
        ]  # fmt: skip
        (tmp_path / "skills" / "x").mkdir(parents=True)
        (tmp_path / "skills" / "x" / "SKILL.md").write_text(
            "\n".join(names) + "\nsdlc.py checks 001\nsdlc.py vet --strict\nsdlc-factory:spec-writer\n",
            encoding="utf-8",
        )
        found = _retired_names(_prose(tmp_path))
        assert sorted({int(f.split(":")[1]) for f in found}) == list(range(1, len(names) + 1)), found
        assert _retired_names(_prose(ROOT)) == []
        reference = _text(ROOT / RENAME_NOTE[0])
        assert any(line.startswith(RENAME_NOTE[1]) for line in reference.splitlines()), (
            "the note the exemption names is gone: drop the exemption"
        )
    E       assert ["docs/FEATUR...y:spec'", ...] == []
    E
    E         Left contains 7 more items, first extra item: "docs/FEATURES.md:112: 'sdlc-factory:spec'"
    E         Use -v to get more diff

### Call 87

Command:
    uv run --group dev pytest -q tests/test_feature_map.py -n 0 -k retired_name -vv 2>&1 | grep -oE "'[^']+:[0-9]+: '\\\\?'?sdlc-factory:spec'?'?" | sort -u; uv run --group dev pytest -q tests/test_feature_map.py -n 0 -k retired_name -vv 2>&1 | grep -E "^E\s+[\"']" | head -12
Exit: 0
Output:
    (Bash completed with no output)

### Call 88

Command:
    uv run --group dev pytest -q tests/test_feature_map.py -n 0 -k retired_name -vv 2>&1 | grep -E "sdlc-factory:spec" | head -12
Exit: 0
Output:
                "run /sdlc-factory:spec 001",
                "\n".join(names) + "\nsdlc.py checks 001\nsdlc.py vet --strict\nsdlc-factory:spec-writer\n",
    E         Left contains 7 more items, first extra item: "docs/FEATURES.md:112: 'sdlc-factory:spec'"
    E         +     "docs/FEATURES.md:112: 'sdlc-factory:spec'",...

### Call 89

Command:
    uv run --group dev python - <<'EOF'
    import re, sys
    sys.path.insert(0, "tests")
    import test_feature_map as t
    for f in t._retired_names(t._prose(t.ROOT)):
        print(f)
    EOF
Exit: 0
Output:
    docs/FEATURES.md:112: 'sdlc-factory:spec'
    docs/PROCESS.md:29: 'sdlc-factory:spec'
    docs/PROCESS.md:31: 'sdlc-factory:spec'
    plugins/factory/README.md:109: 'sdlc-factory:spec'
    plugins/factory/README.md:292: 'sdlc-factory:spec'
    plugins/factory/README.md:326: 'sdlc-factory:spec'
    plugins/factory/agents/spec-writer.md:3: 'sdlc-factory:spec'

### Call 90

Command:
    sed -n 1,6p plugins/factory/agents/spec-writer.md | cut -c1-600; sed -n 80,86p docs/FEATURES.md; sed -n 108,114p docs/FEATURES.md
Exit: 0
Output:
    ---
    name: spec-writer
    description: Drafts a Tier 2 change's spec.md from its intent, inside the repo's invariants, with numbered checkable requirements. Run as its own session by /sdlc-factory:spec or /sdlc-factory:build's supervisor, each of which shows the dra
    model: opus
    tools: Read, Grep, Glob
    ---
    - **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it stops for the person.
    - **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a finding an agent raised (`- FINDING:`). W
    - **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*, *refactor the deploy handling*), kept by `factory.py instruct` in the supervisor ledger, `sdlc-factory-
    - **`orienting`**: the supervisor's own prompt, `plugins/factory/prompts/orienting.md`, which the build and land skills name and no agent is sent: what to read, the order of picks, one change or several, landing now or waiting, and the thre
    - **`amend`**: the second fixed edit of an approved Tier 2 spec, beside moving a requirement to Verification: one numbered requirement added, marked `(added by D<n>)`, by `factory.py amend`, only on the person's blocking answer starting `ad
    - **`command-run`**: the wrapper each factory session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to, since agents hold per command by default: a Bash call, a heredoc or a `<` redirect included, holds an agent's slot of the machi
    - **`command-timeout`**: the `PreToolUse` hook a per-command session is given, which raises a Bash call's own `timeout` by its wait for a slot, changing nothing else and deciding no permission. Specified: `plugins/factory/README.md`. Depend
    - **`/sdlc:update`**: prints the steps that take a newer release in this repo (`sdlc.py update`), and runs its `claude plugin update` commands after its WAIT. Specified: `skills/update/SKILL.md`. Depends on: `/sdlc:setup`, `the update check
    - **`the update check`**: the plugin's one hook, at a session's start: it prints one line when a newer release is out (`sdlc.py update --hook`), else when this repo's setup has something to draft, checks at most once a day, and only advises
    - **`output checks`**: what `sync`, `ship`, `close` and `inbox-commit` refuse before writing, wherever the change or entry was written: an intent without its `origin:`, its `serves:` (with a product doc), a filled Problem, Outcome or a Tier
    - **`/sdlc:dashboard`**: opens the board in a browser. Specified: `skills/dashboard/SKILL.md`. Depends on: `Planned`.
    - **`/sdlc-factory:spec`**: has the factory's spec-writer draft a Tier 2 spec, shown and written after one approval. Specified: `plugins/factory/skills/spec/SKILL.md`. Depends on: `spec.md`, `factory`.
    - **`/sdlc-factory:build`**: adds a change to the supervisor, or, given a seed's register id, drafts its intent (and a Tier 2's spec) privately and opens the change only after the one yes: the builder plans and builds it, reviewers check it
    - **`/sdlc-factory:decide`**: walks the person through a change's open decisions and records their answers. Specified: `plugins/factory/skills/decide/SKILL.md`. Depends on: `decisions.md`.

### Call 91

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, reps):
        p = Path(path); s = p.read_text()
        for old, new in reps:
            assert s.count(old) == 1, (path, old[:70])
            s = s.replace(old, new)
        p.write_text(s)
    edit("plugins/factory/agents/spec-writer.md", [(
    "Run as its own session by /sdlc-factory:spec or /sdlc-factory:build's supervisor, each of which shows the draft to a person before anything is written.",
    "Run as its own session by /sdlc-factory:build's supervisor, on a change or a seed, which shows the draft to a person before anything is written.")])
    edit("docs/FEATURES.md", [
    ("- **`/sdlc-factory:spec`**: has the factory's spec-writer draft a Tier 2 spec, shown and written after one approval. Specified: `plugins/factory/skills/spec/SKILL.md`. Depends on: `spec.md`, `factory`.\n", ""),
    ("Never an agent's or autopilot's. Specified: `plugins/factory/README.md`. Depends on: `factory`, `Tier 2`.\n",
     "Never an agent's or autopilot's. Specified: `plugins/factory/README.md`. Depends on: `factory`, `Tier 2`.\n"
     "- **`rewrite`**: the third fixed edit of an approved Tier 2 spec, beside `amend` and moving a requirement to Verification: one requirement changed to the person's words, marked `(changed by D<n>)`, or struck through, marked `(dropped by D<n>)`, its number kept either way, by `factory.py rewrite`, only on the person's blocking answer starting `change R<n> to:` or `drop R<n>`. Never an agent's or autopilot's. Specified: `plugins/factory/README.md`. Depends on: `factory`, `Tier 2`.\n"),
    ])
    edit("docs/PROCESS.md", [
    ('''  plan -->|Tier 2, factory| fspec["/sdlc-factory:spec<br/>calls: config, start, fresh, agent, write-spec, stage"]
    ''', '''  plan -->|Tier 2, factory| fbuild
    '''),
    ('''  fspec --> wfspec["WAIT: /sdlc-factory:spec"]
    ''', ''),
    ('''  wfspec --> design
    ''', ''),
    ('''decisions, stage, hold, tell, instruct, move, amend<br/>''', '''decisions, stage, hold, tell, instruct, move, amend, rewrite<br/>'''),
    ])
    EOF
    sed -n 24,40p docs/PROCESS.md
Exit: 0
Output:
      seeds["inbox.md: seeds"] --> intent
      intent["/sdlc:intent<br/>calls: config, status, next, lookup, groups, nits, new, sync"]
      intent --> wintent["WAIT: /sdlc:intent"]
      wintent --> plan["stage: plan<br/>writes: intent.md, the branch and its worktree"]
      plan -->|Tier 2| spec["/sdlc:spec<br/>calls: config, mark-spec, vet, lookup, nits, status, sync"]
      plan -->|Tier 2, factory| fbuild
      spec --> wspec["WAIT: /sdlc:spec"]
      wspec --> design["stage: design<br/>writes: spec.md"]
      plan -->|Tier 1| build
      design --> build["stage: build<br/>plan mode writes plan.md, then the code, test first"]
      build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage, hold, tell, instruct, move, amend, rewrite<br/>builder, reviewers, arbiter and approver in ro
      fbuild --> wfbuild["WAIT: /sdlc-factory:build"]
      build -.->|any stage| spike["stage: spike<br/>thrown away; back to the stage it left"]
      build --> test["stage: test<br/>the gate: the host's check; the hand gate: sdlc.py gate"]
      wfbuild --> test
      test -->|factory decisions| decide["/sdlc-factory:decide<br/>calls: config, ask<br/>writes: decisions.md"]
      decide --> wdecide["WAIT: /sdlc-factory:decide"]

### Call 92

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, reps):
        p = Path(path); s = p.read_text()
        for old, new in reps:
            assert s.count(old) == 1, (path, old[:70])
            s = s.replace(old, new)
        p.write_text(s)
    edit("plugins/factory/README.md", [
    ('''- **The approvals.** The supervisor starts nothing before its one WAIT (the spec and the run, or
      `/sdlc-factory:spec`'s for a spec alone), and the run leaves everything uncommitted.''',
    '''- **The approvals.** The supervisor starts nothing before its one WAIT (the spec and the run; a
      spec alone is `/sdlc:spec`'s), and the run leaves everything uncommitted.'''),
    ('''  item, is left for `/sdlc:ship`, which also stays the way to land a change by hand.
    - **`/sdlc-factory:spec NNN`** (Tier 2, `stage: plan`): the `spec-writer` alone, for a spec you
      want approved on its own before building by hand or with the factory. Then `stage: design`.
    ''', '''  item, is left for `/sdlc:ship`, which also stays the way to land a change by hand.
    '''),
    ('''- **Built on current code.** Before its spec-writer or its question, `/sdlc-factory:build NNN`
      (and `/sdlc-factory:spec NNN`, before its spec-writer) runs `factory.py fresh`, which brings the''',
    '''- **Built on current code.** Before its spec-writer or its question, `/sdlc-factory:build NNN`
      runs `factory.py fresh`, which brings the'''),
    ('''never autopilot, whose answer of that kind holds the change. It only adds; changing an approved
    requirement's words stays a blocking decision, then a restart or a new spec by hand.''',
    '''never autopilot, whose answer of that kind holds the change.

    **A direction that contradicts a requirement changes it.** A direction that contradicts a
    numbered requirement is raised the same way, a blocking decision whose first option is `change
    R<n> to: <the requirement, reworded to the direction and checkable>`, or `drop R<n>` when the
    direction removes it, and whose second is `keep R<n>`. When your answer starts `change R<n> to:`
    or `drop R<n>`, `verdicts` names `rewrite` (after a `move` and an `amend`, before an `upgrade`),
    and `factory.py rewrite` makes one fixed edit to `spec.md`: the requirement's lines become one,
    its number and list marker kept, either your words marked `(changed by D<n>)` or its old words
    struck through, `~~…~~`, marked `(dropped by D<n>)`, any `(added by D<m>)` kept before the mark.
    It edits nothing else and commits nothing, and the mark is what a rerun finds, so a rerun edits
    nothing; a later answer on the same requirement wins. A requirement the spec doesn't hold, holds
    twice, or shows moved to Verification before your answer stops the run, for you to edit `spec.md`
    by hand. The builder is then resumed with your answer, and the next review reads the spec as it
    now stands, its struck requirements binding nothing. Only your answer rewrites the spec, and
    autopilot never answers such a line: it holds the change.'''),
    ('''held as `a requirement only the person adds: D<n>`, and a run that names `amend`; and a blocking
    call with no recommendation, or one recommending `upgrade to Tier 2`.''',
    '''held as `a requirement only the person adds: D<n>`, and a run that names `amend`; a blocking line
    recommending `change R<n> to:` or `drop R<n>`, and a run that names `rewrite`, held as `changing or
    dropping a requirement is the person's`; and a blocking call with no recommendation, or one
    recommending `upgrade to Tier 2`.'''),
    ])
    EOF
    sed -n 320,330p plugins/factory/README.md
Exit: 0
Output:
    ## Rounds that converge

    - **Built on current code.** Before its spec-writer or its question, `/sdlc-factory:build NNN`
      runs `factory.py fresh`, which brings the
      change's branch up to the base branch through `sdlc`'s own `base` (and its `resolve` when the base
      changed what the change's uncommitted work changes), and shows how far behind it was, what moved
      and the undo. Only the change's own branch moves; never a stash, a merge of the base or a force. A
      real conflict is aborted and left for you (`/sdlc:ship` resolves it), and a run that stopped part
      way at `stage: build` is held where it was: its rounds were reviewed on that base, and landing
      rebases and gates it again.

### Call 93

Command:
    grep -n "Autopilot\b\|never moves\|moves a requirement\|amend\b" plugins/factory/README.md | grep -in "autopilot" | head; grep -n "never upgrades a change, moves a requirement\|moves a requirement" AGENTS.md plugins/factory/scripts/autopilot.py | head
Exit: 0
Output:
    1:219:  what its output says, then `sdlc.py deployed <NNN>`, then `/sdlc-factory:land` again. Autopilot
    4:893:approved spec. Autopilot holds a change at `direct` for you.
    8:979:`Findings seen:`. Autopilot never answers a finding, and holds a change that carries one.
    9:1057:the same way. Autopilot never runs a session on Fable: `--begin` refuses while `[models]` names
    12:1416:## Autopilot
    14:1609:Autopilot's own code (`autopilot`, its state, its loop, its holds and its budgets) lives in
    15:1721:- **Autopilot's state and run lock in the git common dir** (`AUTOPILOT_STATE`,
    AGENTS.md:393:`opened_by: autopilot` on an intent. It never upgrades a change, moves a requirement, runs cases,

### Call 94

Command:
    sed -n 1416,1440p plugins/factory/README.md | grep -n "upgrade\|move" ; grep -n "moves\? a requirement\|move a requirement\|never moves" plugins/factory/README.md plugins/factory/scripts/autopilot.py | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 95

Command:
    grep -n "Verification" plugins/factory/README.md | head -20; sed -n 1,40p plugins/factory/scripts/autopilot.py | grep -n "upgrade\|move\|amend"
Exit: 0
Output:
    649:  `move R<n> to Verification` and second `keep R<n>`, and writes no `- UNTESTABLE:` line for it.
    650:  If your answer starts `move R<n> to Verification`, `verdicts` names `move`, and `factory.py move`
    651:  makes one fixed edit to `spec.md`: the requirement's text becomes `Moved to Verification by
    652:  D<k>`, its number kept, and its words go to the end of `## Verification` as yours to check. No
    745:| `move` | `build` | `factory.py move`, run on your `move R<n> to Verification` answer | you |
    832:  (`factory.py upgrade`), `move R<n> to Verification` (`factory.py move`, which moves the
    833:  requirement to the spec's Verification as yours to check), and `add a requirement: <words>`
    959:twice, or shows moved to Verification before your answer stops the run, for you to edit `spec.md`

### Call 96

Command:
    sed -n 645,660p plugins/factory/README.md; sed -n 826,840p plugins/factory/README.md
Exit: 0
Output:
      stops nothing.
    - **A step only a person can take waits for the landing.** An upload, a value typed in by hand, an
      approval on a canvas or a paid eval is the builder's `- PERSON: <what, who runs it>` line, not
      `- UNTESTABLE:`, in any round, `none` or `n/a` naming none. One the slow gate (`[commands]
      build`) needs done before it runs, such as an admin-only deploy that makes the tables it reads,
    answered by reason, beside the role and round the ledger line already names. A line with none
    counts as `unknown`, as every line filed before reasons were kept does.

    - **Blocking**: the run pauses, and the session running it, the only one that can talk to you,
      asks you. Your answer is written into the ledger (`- [x] D1 ... → decided: ...`) and the agent is
      resumed with it. Three answers change the change before the agent resumes: `upgrade to Tier 2`
      (`factory.py upgrade`), `move R<n> to Verification` (`factory.py move`, which moves the
      requirement to the spec's Verification as yours to check), and `add a requirement: <words>`
      (`factory.py amend`, below). Approving something kept outside
      the repo (a design, a board, a document), you can give the version you approved, and the line
      records it, `→ decided: approved @ <version>`: one token, the version as your tools name it.
      Every builder prompt of the run names it, the builder's report says which it built from
      (`- VERSION: D<n>: <version>`), and a report naming another, or none, reaches the code reviewer
      as a change to make.
    - **Default**: the run goes on with the agent's stated default, marked as assumed. The approver

### Call 97

Command:
    sed -n 1450,1500p plugins/factory/README.md | grep -n "move\|amend\|upgrade"
Exit: 0
Output:
    49:held as `a requirement only the person adds: D<n>`, and a run that names `amend`; a blocking line

### Call 98

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); s = p.read_text()
    old = '''  resumed with it. Three answers change the change before the agent resumes: `upgrade to Tier 2`
      (`factory.py upgrade`), `move R<n> to Verification` (`factory.py move`, which moves the
      requirement to the spec's Verification as yours to check), and `add a requirement: <words>`
      (`factory.py amend`, below). Approving something kept outside'''
    new = '''  resumed with it. Four answers change the change before the agent resumes: `upgrade to Tier 2`
      (`factory.py upgrade`), `move R<n> to Verification` (`factory.py move`, which moves the
      requirement to the spec's Verification as yours to check), `add a requirement: <words>`
      (`factory.py amend`, below), and `change R<n> to: <words>` or `drop R<n>` (`factory.py
      rewrite`, below). Approving something kept outside'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    grep -rn "Three answers\|three fixed\|two fixed\|its only edits\|only edits" AGENTS.md README.md docs/ plugins/factory/README.md plugins/factory/skills plugins/factory/agents plugins/factory/prompts .sdlc/SDLC.md .sdlc/REVIEW.md | head
Exit: 0
Output:
    AGENTS.md:369:No agent edits an approved spec: `move` and `amend` are its only edits, each a fixed one on the

### Call 99

Command:
    grep -n "factory's \`spec\`\|build and spec skills\|its build and spec\|moves a requirement\|\`move\` and \`amend\`" AGENTS.md; sed -n 366,372p AGENTS.md; sed -n 390,396p AGENTS.md
Exit: 0
Output:
    125:is those two, run through `sdlc.py` by its build and spec skills before the spec-writer drafts, and
    369:No agent edits an approved spec: `move` and `amend` are its only edits, each a fixed one on the
    393:`opened_by: autopilot` on an intent. It never upgrades a change, moves a requirement, runs cases,
    every git call `git_env()`. `landing.py` is the one place it commits, through `sdlc`'s own `ship`
    and `close`, so a host's deploy runs only through close; a batch lands as a train (`train.py`),
    which commits nothing, its `train --run` loop under a run lock that `--cancel` stops between steps.
    No agent edits an approved spec: `move` and `amend` are its only edits, each a fixed one on the
    person's answer; `tell` and `instruct` are the person's writes, each refused in an agent's session.
    A gate, build or accept record is a verdict only while the records ledger vouches for it
    (`vouched()`). The landing's WAIT approves itself only when no change carries a risk signal,
    accident, not a boundary against a same-user process that sets it on purpose. Its calls are always
    its own: `Sdlc-Landed: by=autopilot`, a third value beside `auto` and `person` that no reader folds
    into either, `→ decided by autopilot:` on the ledger (`DECIDED_AUTOPILOT`, never `DECIDED`), and
    `opened_by: autopilot` on an intent. It never upgrades a change, moves a requirement, runs cases,
    reasks an agent, starts a session on Fable, opens or steps a patch round (`NO_PATCH_AUTOPILOT`),
    marks a change urgent or runs a check the read-only list refuses. It holds (`hold_causes()`) what
    touches `[autopilot] guards` (unset, the docs and `[review] irreversible` and `sensitive`) or the

### Call 100

Command:
    grep -n "and the factory's" AGENTS.md; sed -n 123,127p AGENTS.md
Exit: 0
Output:
    241:it and every landing would conflict on it. What ship and the factory's landing file or retire is
    342:a fresh checkout of the base branch inside `preflight` and the factory's `land-check`, the
    408:  `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, and the factory's
    **Writes before a WAIT.** Eight, each a named exception to confirm-before-writing: ship's `base` and
    `resolve`, which move only the change's own branch and print the undo; the factory's `fresh`, which
    is those two, run through `sdlc.py` by its build and spec skills before the spec-writer drafts, and
    leaves the worktree as it found it on a conflict; ship's `findings.md`, which decides nothing; the
    factory's `cases` (and `cases --skip`), which writes the same `Skill evals:` line of it before

### Call 101

Command:
    sed -n 407,410p AGENTS.md
Exit: 0
Output:
      `allowed-tools` are set. Skills that write (`intent`, `spec`, `ship`, `close`, `drop`, `update`,
      `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, and the factory's
      `spec`, `build`, `eval`, `review`, `land` and `decide`) have exactly one heading containing
      `WAIT`, in `SKILL.md`, which asks its literal question in an `AskUserQuestion` dialog (2–4

### Call 102

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); s = p.read_text()
    reps = [
    ("is those two, run through `sdlc.py` by its build and spec skills before the spec-writer drafts, and",
     "is those two, run through `sdlc.py` by its build skill before the spec-writer drafts, and"),
    ('''No agent edits an approved spec: `move` and `amend` are its only edits, each a fixed one on the
    person's answer; `tell` and `instruct` are the person's writes, each refused in an agent's session.''',
    '''No agent edits an approved spec: `move`, `amend` and `rewrite` are its only edits, each a fixed one
    on the person's answer; `tell` and `instruct` are the person's writes, each refused in an agent's
    session.'''),
    ('''`opened_by: autopilot` on an intent. It never upgrades a change, moves a requirement, runs cases,
    reasks an agent, starts a session on Fable,''',
    '''`opened_by: autopilot` on an intent. It never upgrades a change, moves, changes or drops a
    requirement, runs cases, reasks an agent, starts a session on Fable,'''),
    ('''  `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, and the factory's
      `spec`, `build`, `eval`, `review`, `land` and `decide`) have exactly one heading containing''',
    '''  `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, and the factory's
      `build`, `eval`, `review`, `land` and `decide`) have exactly one heading containing'''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    awk 'length > 100 {print FILENAME": "FNR": "length}' AGENTS.md; sed -n 391,397p AGENTS.md
Exit: 0
Output:
    AGENTS.md: 12: 103
    AGENTS.md: 395: 121
    accident, not a boundary against a same-user process that sets it on purpose. Its calls are always
    its own: `Sdlc-Landed: by=autopilot`, a third value beside `auto` and `person` that no reader folds
    into either, `→ decided by autopilot:` on the ledger (`DECIDED_AUTOPILOT`, never `DECIDED`), and
    `opened_by: autopilot` on an intent. It never upgrades a change, moves, changes or drops a
    requirement, runs cases, reasks an agent, starts a session on Fable, opens or steps a patch round (`NO_PATCH_AUTOPILOT`),
    marks a change urgent or runs a check the read-only list refuses. It holds (`hold_causes()`) what
    touches `[autopilot] guards` (unset, the docs and `[review] irreversible` and `sensitive`) or the

### Call 103

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_factory_docs.py tests/test_factory_park.py -n 1 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
    2 failed, 95 passed in 22.30s

### Call 104

Command:
    uv run --group dev pytest -q tests/test_feature_map.py -n 0 -k "agents_md" 2>&1 | grep -E "^E " | head -12
Exit: 0
Output:
    E       assert [396] == []
    E
    E         Left contains one more item: 396
    E         Use -v to get more diff
    E       AssertionError: '**The factory: `plugins/factory/`.** `sdlc-factory`, optiona' runs to 31 lines, past 30: move its detail where its pointer leads
    E       assert 31 <= 30
    E        +  where 31 = len(['**The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README', "and `factory....r `sdlc` runs', "`factory.py`: each reads the other's files with copies of its parsing, pinn

### Call 105

Command:
    sed -n 394,398p AGENTS.md; grep -n "No agent edits an approved spec" -A3 AGENTS.md
Exit: 0
Output:
    `opened_by: autopilot` on an intent. It never upgrades a change, moves, changes or drops a
    requirement, runs cases, reasks an agent, starts a session on Fable, opens or steps a patch
    round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only list refuses. It holds (`hold_causes()`) what
    touches `[autopilot] guards` (unset, the docs and `[review] irreversible` and `sensitive`) or the
    running plugin's own code whatever `guards` says (`own_paths()`), and ends a run whose own code
    369:No agent edits an approved spec: `move`, `amend` and `rewrite` are its only edits, each a fixed one
    370-on the person's answer; `tell` and `instruct` are the person's writes, each refused in an agent's
    371-session.
    372-A gate, build or accept record is a verdict only while the records ledger vouches for it

### Call 106

Command:
    grep -n "^\*\*Autopilot" AGENTS.md; sed -n 396,402p AGENTS.md
Exit: 0
Output:
    383:**Autopilot: `scripts/autopilot.py`.** `/sdlc-factory:autopilot` is the one mode whose single WAIT
    round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only list refuses. It holds (`hold_causes()`) what
    touches `[autopilot] guards` (unset, the docs and `[review] irreversible` and `sensitive`) or the
    running plugin's own code whatever `guards` says (`own_paths()`), and ends a run whose own code
    changes under it (`code_changed()`). Its budgets, its limits and `enabled` are the base branch's
    `[autopilot]`, fixed at `--begin`. Its docstring and the factory README's *Autopilot* say the rest.

    ## Invariants the tests enforce

### Call 107

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); s = p.read_text()
    reps = [
    ('''round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only list refuses. It holds (`hold_causes()`) what
    touches `[autopilot] guards` (unset, the docs and `[review] irreversible` and `sensitive`) or the
    running plugin's own code whatever `guards` says (`own_paths()`), and ends a run whose own code
    changes under it (`code_changed()`). Its budgets, its limits and `enabled` are the base branch's
    `[autopilot]`, fixed at `--begin`. Its docstring and the factory README's *Autopilot* say the rest.''',
    '''round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only list refuses.
    It holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
    irreversible` and `sensitive`) or the running plugin's own code whatever `guards` says
    (`own_paths()`), and ends a run whose own code changes under it (`code_changed()`). Its budgets,
    its limits and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`. Its docstring and
    the factory README's *Autopilot* say the rest.'''),
    ('''No agent edits an approved spec: `move`, `amend` and `rewrite` are its only edits, each a fixed one
    on the person's answer; `tell` and `instruct` are the person's writes, each refused in an agent's
    session.''',
    '''No agent edits an approved spec: `move`, `amend` and `rewrite` are its only edits, each fixed, on
    the person's answer; `tell` and `instruct` are the person's writes, refused in an agent's session.'''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py -n 0 -k "agents_md" 2>&1 | tail -2; python3 -c "
    for i,l in enumerate(open('AGENTS.md',encoding='utf-8'),1):
      if len(l.rstrip('\n'))>100: print(i,len(l))"
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 13 deselected in 0.05s

### Call 108

Command:
    uv run --quiet --script scripts/sdlc.py accept 517
Exit: 0
Output:
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "the docs name the rewrite",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '**A direction that contradicts a requirement changes it.**' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '`factory.py rewrite` makes one fixe
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "aab61523a9867ee139726d9a36cf616879f76683",
      "problems": [],
      "warnings": []
    }

### Call 109

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_feature_map.py"); s = p.read_text()
    old = '''def test_tell_and_amend_are_on_both_maps() -> None:
        """378 R16: the person's write mid-run, `tell`, and the spec's second fixed edit, `amend`,
        each have an entry in the feature map and a place on the process map."""'''
    new = '''def test_tell_and_amend_are_on_both_maps() -> None:
        """378 R16, 517 R18: the person's write mid-run, `tell`, and the spec's fixed edits, `amend`
        and `rewrite`, each have an entry in the feature map and a place on the process map."""'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''    for term in ("tell", "amend"):
            assert term in entries, term'''
    new = '''    for term in ("tell", "amend", "rewrite"):
            assert term in entries, term'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py::test_tell_and_amend_are_on_both_maps -n 0 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.33s

### Call 110

Command:
    uv run --group dev pytest -q "tests/test_factory_loop.py::test_only_the_persons_answer_rewrites_the_spec[autopilot]" "tests/test_autopilot.py::test_autopilot_never_rewrites_a_requirement[drop R3]" tests/test_feature_map.py::test_tell_and_amend_are_on_both_maps -n 0 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: [{'id': 'D1', 'source': 'builder round 1', 'kind': 'change', 'text': "The person's direction contradicts R2. Change it?", ...}]
    E       assert [('D1', 'R2',... wider one.')] == []
    E
    E         Left contains one more item: ('D1', 'R2', 'change', 'The drafts list fits 320 pixels wide, and `test_narrow` fails on a wider one.')
    E         Use -v to get more diff
    E       AssertionError: {'name': '001-keep-drafts', 'seed': '2026-11-21-1', 'worktree': '/private/var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000g...t-of-jafaeldon/pytest-3909/test_autopilot_never_rewrites_0/two/main/.claude/worktrees/001-keep-
    E       assert ('held' == 'held'
    E
    E           held and "changing or dropping a requirement is the person's" in "the loop can't take the step 'rewrite'")
    E        +  where "changing or dropping a requirement is the person's" = factory.AUTOPILOT_REWRITES
    E           AssertionError: rewrite
    E           assert 'rewrite' in ['config', 'start', 'fresh', 'seed', 'open-seed', 'agent', ...]
    FAILED tests/test_factory_loop.py::test_only_the_persons_answer_rewrites_the_spec[autopilot]
    FAILED tests/test_autopilot.py::test_autopilot_never_rewrites_a_requirement[drop R3]
    FAILED tests/test_feature_map.py::test_tell_and_amend_are_on_both_maps - Asse...
    3 failed in 0.97s

### Call 111

Command:
    uv run --group dev pytest -q "tests/test_factory_loop.py::test_only_the_persons_answer_rewrites_the_spec[autopilot]" "tests/test_autopilot.py::test_autopilot_never_rewrites_a_requirement[drop R3]" tests/test_feature_map.py::test_tell_and_amend_are_on_both_maps -n 0
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.86s

### Call 112

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_a_decided_rewrite_names_the_rewrite_step "tests/test_factory_loop.py::test_a_rewrite_the_spec_cannot_place_stops[moved]" tests/test_factory_loop.py::test_an_untestable_line_for_a_dropped_requirement_stops_nothing -n 0 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [], 'decision': None, 'head': 'a1fb8fb', ...}
    E       assert ('review', {'... wider one.'}) == ('rewrite', {... wider one.'})
    E
    E         At index 0 diff: 'review' != 'rewrite'
    E         Use -v to get more diff
    E       KeyError: 'way'
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'PASS', 'chan...SS', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': True, ...}], 'decision': None,
    E       assert (['R2: judged by eye'], True) == ([], False)
    E
    E         At index 0 diff: ['R2: judged by eye'] != []
    E         Use -v to get more diff
    FAILED tests/test_factory_loop.py::test_a_decided_rewrite_names_the_rewrite_step
    FAILED tests/test_factory_loop.py::test_a_rewrite_the_spec_cannot_place_stops[moved]
    FAILED tests/test_factory_loop.py::test_an_untestable_line_for_a_dropped_requirement_stops_nothing
    3 failed in 0.67s

### Call 113

Command:
    uv run --group dev pytest -q "tests/test_factory_loop.py::test_a_rewrite_the_spec_cannot_place_stops[moved]" -n 0 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [], 'decision': None, 'head': '5b7453d', ...}
    E       assert ('review', None) == ('stop', 'rerun')
    E
    E         At index 0 diff: 'review' != 'stop'
    E         Use -v to get more diff
    FAILED tests/test_factory_loop.py::test_a_rewrite_the_spec_cannot_place_stops[moved]

### Call 114

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_a_decided_rewrite_names_the_rewrite_step "tests/test_factory_loop.py::test_a_rewrite_the_spec_cannot_place_stops[moved]" tests/test_factory_loop.py::test_an_untestable_line_for_a_dropped_requirement_stops_nothing -n 0
Exit: 75
Output:
    517-retire-factory-spec: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 115

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_a_decided_rewrite_names_the_rewrite_step "tests/test_factory_loop.py::test_a_rewrite_the_spec_cannot_place_stops[moved]" tests/test_factory_loop.py::test_an_untestable_line_for_a_dropped_requirement_stops_nothing -n 0
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 1.24s

### Call 116

Command:
    uv run --group dev pytest -q "tests/test_factory_loop.py::test_rewrite_changes_one_requirement_and_nothing_else[sub-bullet]" tests/test_factory_loop.py::test_rewrite_drops_one_requirement_and_keeps_its_number tests/test_factory_loop.py::test_rewrite_rerun_writes_nothing tests/test_factory_loop.py::test_rewrite_refuses_and_writes_nothing tests/test_factory_loop.py::test_decided_waits_for_the_rewrite -n 0 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -40
Exit: 0
Output:
    E       AssertionError: assert b'---\nid: 00...ed\n\nNone.\n' == b'---\nid: 00...ed\n\nNone.\n'
    E
    E         At index 259 diff: b' ' != b'-'
    E         Use -v to get more diff
    E       AssertionError: assert b'---\nid: 00...ed\n\nNone.\n' == b'---\nid: 00...ed\n\nNone.\n'
    E
    E         At index 163 diff: b'T' != b'~'
    E         Use -v to get more diff
    E       AssertionError: {'change': '008-reopen-drafts', 'decision': 'D1', 'requirement': 'R2', 'kind': 'change', ...}
    E       assert (0 == 1)
    E           AssertionError: ('autopilot', {'change': '008-reopen-drafts', 'refusals': ["verdicts says 'review', not 'rewrite'"]})
    E           assert (1 == 1 and 'D1' in "verdicts says 'review', not 'rewrite'")
    E       AssertionError: {'change': '008-reopen-drafts', 'task': 'decided', 'role': 'builder', 'model': 'opus', ...}
    E       assert (0 == 1)
    FAILED tests/test_factory_loop.py::test_rewrite_changes_one_requirement_and_nothing_else[sub-bullet]
    FAILED tests/test_factory_loop.py::test_rewrite_drops_one_requirement_and_keeps_its_number
    FAILED tests/test_factory_loop.py::test_rewrite_rerun_writes_nothing - Assert...
    FAILED tests/test_factory_loop.py::test_rewrite_refuses_and_writes_nothing - ...
    FAILED tests/test_factory_loop.py::test_decided_waits_for_the_rewrite - Asser...
    5 failed in 1.81s

### Call 117

Command:
    uv run --group dev pytest -q "tests/test_factory_loop.py::test_rewrite_changes_one_requirement_and_nothing_else[sub-bullet]" tests/test_factory_loop.py::test_rewrite_drops_one_requirement_and_keeps_its_number tests/test_factory_loop.py::test_rewrite_rerun_writes_nothing tests/test_factory_loop.py::test_rewrite_refuses_and_writes_nothing tests/test_factory_loop.py::test_decided_waits_for_the_rewrite -n 0
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 2.20s

### Call 118

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_changing_an_added_requirement_never_adds_it_again tests/test_factory_loop.py::test_move_takes_a_changed_requirements_words tests/test_factory_loop.py::test_amend_after_a_drop_numbers_past_it -n 0 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -24
Exit: 0
Output:
    E
    E         # 008 — keep drafts · spec
    E
    E         ## Requirements
    E
    E         R1. Saving a draft twice keeps one draft, and `test_one_draft` fails on a second.
    E
    E         R2. The drafts list reads well on a phone,
    E           judged by eye at 375 pixels wide.
    E         R3. A draft older than 30 days is gone, and `test_old_drafts` fails if one stays.
    E         ~~R4.~~ The drafts list fits 320 pixels wide, and `test_narrow` fails on a wider one. (added by D1) (changed by D2)
    E
    E         ## Design
    E
    E         A table.
    E
    E         ## Verification
    E
    E         ```bash
    E         ./check.sh

### Call 119

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_changing_an_added_requirement_never_adds_it_again tests/test_factory_loop.py::test_move_takes_a_changed_requirements_words -n 0 2>&1 | grep -E "^E   +(Assert|assert)|FAILED|passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [], 'decision': None, 'head': 'b97c364', ...}
    E       assert ('amend', {'d...ls without.'}) == ('review', None)
    E       AssertionError: assert 'stop' == 'review'
    FAILED tests/test_factory_loop.py::test_changing_an_added_requirement_never_adds_it_again
    FAILED tests/test_factory_loop.py::test_move_takes_a_changed_requirements_words
    2 failed in 0.97s

### Call 120

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_amend_after_a_drop_numbers_past_it -n 0 2>&1 | grep -E "^E   +(Assert|assert)|FAILED|passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: ---
    E       assert ('---\nid: 008\nkind: spec\n---\n\n# 008 — keep drafts · spec\n\n## Requirements\n\nR1. Saving a draft twice keeps one ... by D1)\n\n## Design\n\nA table.\n\n## Verification\n\n```bash\n./check.sh\n```\n\n## Alternatives reje
    FAILED tests/test_factory_loop.py::test_amend_after_a_drop_numbers_past_it - ...
    1 failed in 0.24s

### Call 121

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_amend_after_a_drop_numbers_past_it -n 0 2>&1 | grep -E "^E   +(Assert|assert)|FAILED|passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: ---
    E       assert 'R3' == 'R4'
    FAILED tests/test_factory_loop.py::test_amend_after_a_drop_numbers_past_it - ...
    1 failed in 0.73s

### Call 122

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -n 1 -k "rewrite or rewrites or dropped_requirement or after_a_drop or added_requirement or changed_requirements or amend or move or start" 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    73 passed in 19.88s

### Call 123

Command:
    ! git diff -U0 | grep -nE "^\+.*(and False|False and|^\+\s+False$)"
Exit: 0
Output:
    (Bash completed with no output)

### Call 124

Command:
    git grep -nE "(six|seven|eight|five) skills|move\`, \`amend\`|\`move\` and \`amend\`|move, amend|amend\` and|and \`amend\`" -- README.md docs plugins/factory/README.md plugins/factory/scripts/*.py plugins/factory/skills plugins/factory/agents plugins/factory/prompts AGENTS.md scripts/*.py | head -20
Exit: 0
Output:
    AGENTS.md:369:No agent edits an approved spec: `move`, `amend` and `rewrite` are its only edits, each fixed, on
    docs/FEATURES.md:85:- **`rewrite`**: the third fixed edit of an approved Tier 2 spec, beside `amend` and moving a requirement to Verification: one requirement changed to the person's words, marked `(changed by D<n>)`, or struck through, mar
    docs/PROCESS.md:34:  build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage, hold, tell, instruct, move, amend, rewrite<br/>builder, reviewers, arbiter
    docs/REFERENCE.md:1022:each `agent`, `gate`, `check`, `precheck`, `tell`, `move`, `amend`, `upgrade`, `restart`, `park`
    plugins/factory/README.md:1220:                                agent, gate, check, precheck, tell, move, amend, upgrade,
    plugins/factory/scripts/autopilot.py:721:    finished at `stage: test` (or held, R19), and `stop`, `upgrade`, `spec`, `move`, `amend` or
    plugins/factory/scripts/factory.py:3311:    words. Only the person's add a requirement; `amend` and autopilot's holds ask for
    plugins/factory/skills/build/SKILL.md:300:already written by `upgrade`; `spec.md`, edited by `move`, `amend` or `rewrite` on your answer,
    plugins/factory/skills/build/SKILL.md:555:     `move`, `amend`, `rewrite`, `upgrade` or `spec`,** read `answers.md`: it says how each is
    plugins/factory/skills/build/answers.md:5:they answer once the reading holds a `decision`; or when `verdicts` names `move`, `amend`,

### Call 125

Command:
    sed -n 1018,1026p docs/REFERENCE.md; sed -n 1214,1226p plugins/factory/README.md
Exit: 0
Output:
    <step> for 25 minutes: /sdlc-factory:build NNN`, how long it has sat (in hours past the hour,
    days past the day) and the command that reads the run again and takes
    the step. A change is stalled when the last factory command to end on it (`runs/owed.md`, which
    each `agent`, `gate`, `check`, `precheck`, `tell`, `move`, `amend`, `upgrade`, `restart`, `park`
    and `verdicts --record` writes as it ends) named a step that is the supervisor's (never a decision,
    a written spec awaiting its yes, a park, or a stop already recorded for the person), no `agent`,
    `gate`, `check` or `precheck` holds its busy lock in the git common dir, and more than ten minutes
    have passed since that record. A READY decision never handed back is stalled at `handback`. A live
                                    track, the depth it reviews at (DEPTH: full or light), and
                                    - STUCK: and - UNTESTABLE: lines when the run stopped early;
                                    STEP: mend and its ROLE: while agent --task mend runs
      runs/owed.md                  what the supervisor owes the change at stage: build: NEXT: the
                                    step, ROUND:, OWED: supervisor, person or wait, BY: the command
                                    that wrote it and AT: when, from a fresh reading written by each
                                    agent, gate, check, precheck, tell, move, amend, upgrade,
                                    restart, park and verdicts --record as it ends; advisory, never
                                    vouched and never read by the loop, only by sweep, /sdlc:status
                                    and the board, which call the change Stalled past ten minutes
                                    idle at a supervisor's step with nothing running on it
    ```

### Call 126

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, reps):
        p = Path(path); s = p.read_text()
        for old, new in reps:
            assert s.count(old) == 1, (path, old[:70])
            s = s.replace(old, new)
        p.write_text(s)
    edit("docs/REFERENCE.md", [(
    """each `agent`, `gate`, `check`, `precheck`, `tell`, `move`, `amend`, `upgrade`, `restart`, `park`
    and `verdicts --record` writes as it ends)""",
    """each `agent`, `gate`, `check`, `precheck`, `tell`, `move`, `amend`, `rewrite`, `upgrade`,
    `restart`, `park` and `verdicts --record` writes as it ends)""")])
    edit("plugins/factory/README.md", [(
    """                                agent, gate, check, precheck, tell, move, amend, upgrade,
                                    restart, park and verdicts --record as it ends; advisory, never""",
    """                                agent, gate, check, precheck, tell, move, amend, rewrite,
                                    upgrade, restart, park and verdicts --record as it ends;
                                    advisory, never""")])
    EOF
    sed -n 1220,1226p plugins/factory/README.md
Exit: 0
Output:
                                    agent, gate, check, precheck, tell, move, amend, rewrite,
                                    upgrade, restart, park and verdicts --record as it ends;
                                    advisory, never
                                    vouched and never read by the loop, only by sweep, /sdlc:status
                                    and the board, which call the change Stalled past ten minutes
                                    idle at a supervisor's step with nothing running on it
    ```

### Call 127

Command:
    git grep -nE "PAUSES|\(\`decide\`, \`move\`|decide, move|\`spec\`, \`build\`, \`eval\`|skills/spec\b|factory's spec skill|factory's \`spec\`|spec skill" -- README.md docs plugins/factory/README.md plugins/factory/skills plugins/factory/agents plugins/factory/prompts AGENTS.md CHANGELOG.md .sdlc/SDLC.md .sdlc/REVIEW.md plugins/factory/scripts/factory.py scripts/*.py | grep -v "^scripts/run_records.py:262" | head -20
Exit: 0
Output:
    docs/REFERENCE.md:668:their skill (`new` outside `/sdlc:intent`, `mark-spec` outside a spec skill, `ship` and `close`
    plugins/factory/scripts/factory.py:394:# What each step may start from: a build alone, since the factory's spec skill was retired (517).
    plugins/factory/scripts/factory.py:4635:    limit and expected reviewers, since when, on a pause (`PAUSES`) the step it paused at, the
    plugins/factory/scripts/factory.py:4656:    round hold, and on a pause (`PAUSES`) the step it paused at."""
    plugins/factory/scripts/factory.py:4665:    if out["next"] in run_records.PAUSES and old:
    plugins/factory/scripts/factory.py:4666:        after = old["after"] if old["step"] in run_records.PAUSES else old["step"]
    scripts/board.py:94:# A pause (`run_records.PAUSES`, `factory.py`'s) keeps the position it paused at; `done`, and
    scripts/board.py:919:    paused = step in sdlc.run_records.PAUSES

### Call 128

Command:
    ! git grep -nE "\-\-for spec|for spec\|build|--for \{build,spec\}|purpose.*spec" -- README.md docs plugins AGENTS.md scripts tests ':!plugins/factory/scripts/factory.py'
Exit: 1
Output:
    docs/REFERENCE.md:2125:`purpose`: `spec`, `build`, `rework` (a round after the run's first), `gate-fix`, `mend`,
    plugins/factory/README.md:1175:                                round, land), and its purpose: spec, build, rework, gate-fix,
    tests/test_factory_seed.py:451:    assert (row["role"], row["purpose"], row["cost_usd"]) == ("spec-writer", "spec", 0.5)

### Call 129

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
        --> tests/test_factory_loop.py:2698:101
         |
    2698 | # ---------------------------------------------------------------- a requirement changed or dropped (517)
         |                                                                                                     ^^^^^
    2699 |
    2700 | REWRITE_Q = "The person's direction contradicts R2. Change it?"
         |

    E501 Line too long (118 > 100)
       --> tests/test_factory_sweep.py:218:101
        |
    216 |     "arbitrate": "supervisor", "rework": "supervisor", "approve": "supervisor",
    217 |     "direct": "supervisor", "move": "supervisor", "amend": "supervisor", "rewrite": "supervisor",
    218 |     "upgrade": "supervisor", "precheck": "supervisor", "handback": "supervisor", "decide": "person", "parked": "wait",
        |                                                                                                     ^^^^^^^^^^^^^^^^^^
    219 |     "done": "wait",
    220 | }  # fmt: skip
        |

    Found 3 errors.

### Call 130

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, reps):
        p = Path(path); s = p.read_text()
        for old, new in reps:
            assert s.count(old) == 1, (path, old[:70])
            s = s.replace(old, new)
        p.write_text(s)
    edit("plugins/factory/scripts/factory.py", [(
    """    change. Refused, writing nothing, with no `entry.md` or no draft, a tier that isn't 1 or 2, no slug, a
        Tier 2 with no spec draft,""",
    """    change. Refused, writing nothing, with no `entry.md` or no draft, a tier that isn't 1 or 2, no
        slug, a Tier 2 with no spec draft,""")])
    edit("tests/test_factory_loop.py", [(
    "# ---------------------------------------------------------------- a requirement changed or dropped (517)",
    "# ------------------------------------------------------- a requirement changed or dropped (517)")])
    edit("tests/test_factory_sweep.py", [(
    """    "upgrade": "supervisor", "precheck": "supervisor", "handback": "supervisor", "decide": "person", "parked": "wait",
        "done": "wait",""",
    """    "upgrade": "supervisor", "precheck": "supervisor", "handback": "supervisor",
        "decide": "person", "parked": "wait", "done": "wait",""")])
    EOF
    sed -n 12533,12545p plugins/factory/scripts/factory.py
Exit: 0
Output:
        preview the script words (`seed_question()`, `seed_preview()`), for the group `entry.md` holds
        (`ids`) and the base branch's `commands.worktree_setup`. Its one write is `shown`, in the seed
        folder: the hashes of the draft intent and a Tier 2's spec draft, the ids and the setup
        command, and the design notes' hash or null, which `open-seed` checks before it makes the
        change. Refused, writing nothing, with no `entry.md` or no draft, a tier that isn't 1 or 2, no
        slug, a Tier 2 with no spec draft, a nit of the group missing from the drafts' `Nits taken in:` line
        (`missing_nits()`), a `depends_on:` that leaves out a change the group's `After:` seeds wait
        on (`missing_waits()`), or no base. A Tier 2 with no spec draft, no nit in the group and a
        `depends_on:` wait is asked the hold alone (`hold_only`, 294 R9): it opens with no spec,
        held at `stage: plan`, and its spec is drafted when the hold is released. `model` `fable`
        shows the run with its builder on Fable, as `start` does for a change (454 R8), refused under
        autopilot. It always gives `notes`, the seed's design notes (`SEED_NOTES`), relative to the
        main checkout, whether they exist and their lines; with them, the preview names them in one

### Call 131

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (105 > 100)
         --> plugins/factory/scripts/factory.py:12540:101
          |
    12538 |     slug, a Tier 2 with no spec draft, a nit of the group missing from the drafts' `Nits taken
    12539 |     in:` line (`missing_nits()`), a `depends_on:` that leaves out a change the group's `After:`
    12540 |     seeds wait on (`missing_waits()`), or no base. A Tier 2 with no spec draft, no nit in the group and a
          |                                                                                                     ^^^^^
    12541 |     `depends_on:` wait is asked the hold alone (`hold_only`, 294 R9): it opens with no spec,
    12542 |     held at `stage: plan`, and its spec is drafted when the hold is released. `model` `fable`
          |

    Found 1 error.

### Call 132

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    442 files already formatted

### Call 133

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 517
Exit: 1
Output:
        @pytest.mark.parametrize("test_file", TESTS, ids=lambda p: p.name)
        def test_every_portable_test_s_helpers_name_their_encoding(test_file: Path) -> None:
            """315: a helper a portable test calls runs on Windows too, so `_unencoded()`'s check, a
            text-mode subprocess's `encoding=` and a write's `newline=` hold in its body as well: an
            unencoded `_git()` is how a portable test's `—` came back from git as cp1252."""
            bad = _helper_findings(
                test_file.read_text(encoding="utf-8"), CONFTEST.read_text(encoding="utf-8")
            )
    >       assert bad == [], f"{test_file.name}: a portable test's helper names no encoding at {bad}"
    E       AssertionError: test_factory_loop.py: a portable test's helper names no encoding at ['_tier1:2727']
    E       assert ['_tier1:2727'] == []
    E
    E         Left contains one more item: '_tier1:2727'
    E         Use -v to get more diff

    tests/test_windows.py:477: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[run_state]
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_factory_loop.py]
    2 failed, 7610 passed, 69 skipped in 437.89s (0:07:17)

### Call 134

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, reps):
        p = Path(path); s = p.read_text()
        for old, new in reps:
            assert s.count(old) == 1, (path, old[:70])
            s = s.replace(old, new)
        p.write_text(s)
    fn = '''def moved_text(text: str, requirement: str) -> tuple[str, str] | None:
        """The decision that moved `requirement` to Verification and the words `move_spec()` took
        there with it, its marks included, from its line in `## Verification`; None with no such
        line (517 R12, R13)."""
        pattern = re.compile(rf"^- {requirement} \\(moved by (D\\d+)\\), the person's to check: (.*?)\\s*$")
        for line in text.splitlines():
            if m := pattern.match(line):
                return m.group(1), m.group(2)
        return None


    '''
    edit("plugins/factory/scripts/factory.py", [(fn, "")])
    edit("plugins/factory/scripts/run_state.py", [
    ('''def _rewrites(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:''',
     fn.replace("def moved_text(", "def _moved_text(") + '''def _rewrites(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:'''),
    ('''            moved = factory.moved_text(text, req)''', '''            moved = _moved_text(text, req)'''),
    ])
    edit("tests/test_factory_loop.py", [(
    '''def _tier1(root: Path) -> None:
        intent = root / ".sdlc" / "work" / NAME / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace("tier: 2", "tier: 1"), "utf-8")''',
    '''def _tier1(root: Path) -> None:
        intent = root / ".sdlc" / "work" / NAME / "intent.md"
        text = intent.read_text(encoding="utf-8").replace("tier: 2", "tier: 1")
        intent.write_text(text, encoding="utf-8", newline="\\n")''')])
    EOF
    head -40 plugins/factory/scripts/run_state.py | grep -n "^import\|^from"
Exit: 75
Output:
    517-retire-factory-spec: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 135

Command:
    git diff --stat plugins/factory/scripts/run_state.py tests/test_factory_loop.py | tail -1; grep -c "def _moved_text\|def moved_text" plugins/factory/scripts/run_state.py plugins/factory/scripts/factory.py
Exit: 0
Output:
     2 files changed, 353 insertions(+), 15 deletions(-)
    plugins/factory/scripts/run_state.py:0
    plugins/factory/scripts/factory.py:1

### Call 136

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, reps):
        p = Path(path); s = p.read_text()
        for old, new in reps:
            assert s.count(old) == 1, (path, old[:70])
            s = s.replace(old, new)
        p.write_text(s)
    fn = '''def moved_text(text: str, requirement: str) -> tuple[str, str] | None:
        """The decision that moved `requirement` to Verification and the words `move_spec()` took
        there with it, its marks included, from its line in `## Verification`; None with no such
        line (517 R12, R13)."""
        pattern = re.compile(rf"^- {requirement} \\(moved by (D\\d+)\\), the person's to check: (.*?)\\s*$")
        for line in text.splitlines():
            if m := pattern.match(line):
                return m.group(1), m.group(2)
        return None


    '''
    edit("plugins/factory/scripts/factory.py", [(fn, "")])
    edit("plugins/factory/scripts/run_state.py", [
    ('''def _rewrites(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:''',
     fn.replace("def moved_text(", "def _moved_text(") + '''def _rewrites(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:'''),
    ('''            moved = factory.moved_text(text, req)''', '''            moved = _moved_text(text, req)'''),
    ])
    edit("tests/test_factory_loop.py", [(
    '''def _tier1(root: Path) -> None:
        intent = root / ".sdlc" / "work" / NAME / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace("tier: 2", "tier: 1"), "utf-8")''',
    '''def _tier1(root: Path) -> None:
        intent = root / ".sdlc" / "work" / NAME / "intent.md"
        text = intent.read_text(encoding="utf-8").replace("tier: 2", "tier: 1")
        intent.write_text(text, encoding="utf-8", newline="\\n")''')])
    EOF
    grep -n "^import\|^from" plugins/factory/scripts/run_state.py
Exit: 0
Output:
    43:from __future__ import annotations
    45:from datetime import datetime
    46:from pathlib import Path

### Call 137

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q tests/test_modules.py tests/test_windows.py -n 1 2>&1 | tail -2
Exit: 0
Output:
    All checks passed!
    443 files already formatted
    ......................................................                   [100%]
    486 passed in 69.09s (0:01:09)

### Call 138

Command:
    git status --short | grep -v "^ M"
Exit: 0
Output:
     D plugins/factory/skills/spec/SKILL.md
    ?? .sdlc/work/517-retire-factory-spec/

### Call 139

Command:
    git status --short --ignored | grep -E "\.py$" | grep -v "__pycache__\|\.venv" | head
Exit: 0
Output:
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M scripts/board.py
     M scripts/metrics.py
     M scripts/run_records.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py

### Call 140

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/517-retire-factory-spec/plan.md"); s = p.read_text()
    reps = [
    ('''- `plugins/factory/scripts/run_state.py`: `_rewrites()` beside `_moves()`/`_amends()`, read in
      `loop_state()`'s Tier 2 block; `rewriting` in the output; `next` = `rewrite` after `amend`;
      `_amends()` finds `(added by D<n>)` anywhere in an item; `early_stop()` skips dropped ids.''',
    '''- `plugins/factory/scripts/run_state.py`: `_rewrites()` beside `_moves()`/`_amends()`, read in
      `loop_state()`'s Tier 2 block; `rewriting` in the output; `next` = `rewrite` after `amend`;
      `_amends()` finds `(added by D<n>)` anywhere in an item; `early_stop()` skips dropped ids.
      `_moved_text()` (built: here, not in `factory.py`, since only `_rewrites()` calls it, as
      `tests/test_modules.py` holds) reads a moved requirement's Verification line, so an answer made
      before a later move counts as made instead of stopping the run (R12 with R13).'''),
    ('''- `tests/test_factory_depth.py`, `tests/test_factory_seed.py`, `tests/test_factory_agent.py`: the
      `--for spec` cases (R2).''',
    '''- `tests/test_factory_depth.py`, `tests/test_factory_seed.py`, `tests/test_factory_agent.py`: the
      `--for spec` cases (R2). Built: `tests/test_factory_loop.py`'s start table, its behind-the-base
      test and its Tier 1 spec refusal, and `tests/test_factory_decisions.py`'s "a spec never
      restarts" line, also started `--for spec`, and went the same way.
    - `tests/test_surface.py`: built: `test_every_skill_says_where_it_runs` lets `SKILL_STAGE` keep
      the retired name (R5), and `write-spec`'s why is now `runs outside a change's sessions`, its only
      caller the supervised build.
    - `docs/REFERENCE.md` and the factory README's `runs/owed.md` row: built: `rewrite` joins the
      writers of the owed record; the README's "Three answers change the change" is four.'''),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 141

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 517
Exit: 75
Output:
    517-retire-factory-spec: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 142

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 517
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (6)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/517-retire-factory-spec/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 143

Command:
    uv run --quiet --script scripts/sdlc.py accept 517
Exit: 0
Output:
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "the docs name the rewrite",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '**A direction that contradicts a requirement changes it.**' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '`factory.py rewrite` makes one fixe
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "aab61523a9867ee139726d9a36cf616879f76683",
      "problems": [],
      "warnings": []
    }

### Call 144

Command:
    ! git grep -nE "sdlc-factory:spec([^-]|$)" -- docs README.md AGENTS.md plugins/factory/README.md plugins/factory/skills plugins/factory/agents plugins/factory/prompts .claude-plugin plugins/factory/.claude-plugin
Exit: 0
Output:
    (Bash completed with no output)

### Call 145

Command:
    ! git grep -n -- "--for spec" -- plugins docs README.md AGENTS.md tests
Exit: 0
Output:
    (Bash completed with no output)

### Call 146

Command:
    ! git grep -n "follow R<k> over R<n>" -- plugins docs README.md AGENTS.md tests/prompts
Exit: 0
Output:
    (Bash completed with no output)

### Call 147

Command:
    ! git grep -nE "Three answers change the change|move\`, \`amend\`, \`upgrade\`, \`restart\`|move, amend, upgrade," -- docs plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

## Run 2

Session: c5ccda79-240e-4de5-a1c0-eaa575472cac
Task: mend
Replaced: 19095de79373afda

### Call 1

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q tests/test_modules.py tests/test_windows.py -n 1
Exit: 0
Output:
    All checks passed!
    448 files already formatted
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 14%]
    ........................................................................ [ 29%]
    ........................................................................ [ 44%]
    ........................................................................ [ 59%]
    ........................................................................ [ 74%]
    ........................................................................ [ 88%]
    ......................................................                   [100%]
    486 passed in 39.70s

### Call 2

Command:
    git status --short | grep -v "^ M"
Exit: 0
Output:
     D plugins/factory/skills/spec/SKILL.md
    ?? .sdlc/work/517-retire-factory-spec/

