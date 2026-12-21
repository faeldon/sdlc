# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f6bfd8e7-f1c2-47b4-b721-4d6e7750efdc
Task: build

### Call 1

Command:
    ls .sdlc/work/514-tests-502-left && cat .sdlc/work/514-tests-502-left/*.md && git log --oneline -3 && git status --short
Exit: 75
Output:
    514-tests-502-left: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/514-tests-502-left
Exit: 0
Output:
    intent.md
    plan.md
    runs
    spec.md

### Call 3

Command:
    cat .sdlc/work/514-tests-502-left/intent.md .sdlc/work/514-tests-502-left/spec.md .sdlc/work/514-tests-502-left/plan.md; ls .sdlc/work/514-tests-502-left/runs; git log --oneline -3; git status --short
Exit: 0
Output:
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    aab61523 Close 512-product-doc-horizon
    86dd32d8 A Horizon section in the product doc for long-term ideas
    eef812fe Close 511-checks-know-their-base
    ?? .sdlc/work/514-tests-502-left/

### Call 4

Command:
    grep -n "def seed_preview\|def build_preview\|def cmd_seed_start\|seed_preview(\|def _sensitive\|def _docs_round_can\|docs_prompt\|def seed_question\|DOCS_ROUND_CLAUSE" plugins/factory/scripts/factory.py | head -50; wc -l tests/test_board.py tests/test_factory_seed.py tests/test_factory_docs.py; echo $SDLC_CPUS
Exit: 0
Output:
    1585:def docs_prompt(root: Path, base: str) -> str:
    1592:def _sensitive(root: Path, base: str) -> list[str]:
    2085:DOCS_ROUND_CLAUSE = ", plus one docs-only round"
    2088:def _docs_round_can(start: dict) -> bool:
    2211:            DOCS_ROUND_CLAUSE + " when the last keeps only doc changes,"
    2239:def build_preview(
    2259:        f"{DOCS_ROUND_CLAUSE if sensitive and _docs_round_can(start) else ''}; at most "
    10133:        prompt += docs_prompt(root, base)
    12187:def seed_question(
    12261:def seed_preview(
    12383:def cmd_seed_start(root: Path, seed: str, purpose: str, model: str | None = None) -> int:
    12386:    preview the script words (`seed_question()`, `seed_preview()`), for the group `entry.md` holds
    12497:    out["preview"] = seed_preview(
        7087 tests/test_board.py
        2316 tests/test_factory_seed.py
         487 tests/test_factory_docs.py
        9890 total
    1

### Call 5

Command:
    sed -n 1570,1610p plugins/factory/scripts/factory.py; sed -n 2080,2100p plugins/factory/scripts/factory.py; sed -n 2235,2275p plugins/factory/scripts/factory.py; sed -n 12255,12300p plugins/factory/scripts/factory.py; sed -n 12383,12520p plugins/factory/scripts/factory.py
Exit: 0
Output:
        )
        if out["fable"]:
            out["fable"]["preview"] = out["preview"]
        shown = {"intent": _sha(folder / "intent.md"), "spec": _sha(spec_draft) if spec else None,
                 "ids": ids, "setup": setup, "hold_only": hold_only,
                 "notes": _sha(notes) if notes.is_file() else None}  # fmt: skip
        (folder / SEED_SHOWN).write_text(json.dumps(shown) + "\n", encoding="utf-8", newline="\n")
        return emit(out)


    def _split_frontmatter(text: str) -> tuple[list[str], str] | None:
        """`text`'s frontmatter block, its `---` lines included, each with its line ending, and the
        rest, byte for byte; None when it opens with no closed block."""
        lines = text.splitlines(keepends=True)
        if not lines or lines[0].strip() != "---":
            return None
        end = next((i for i, ln in enumerate(lines) if i and ln.strip() == "---"), None)
        if end is None:
            return None
        return lines[: end + 1], "".join(lines[end + 1 :])

### Call 6

Command:
    grep -n "def _seeded\|def _seed_host\|needs_uv\|cmd_seed_start(" tests/test_factory_seed.py | head -30
Exit: 0
Output:
    507:@needs_uv
    625:@needs_uv
    644:@needs_uv
    659:@needs_uv
    710:@needs_uv
    830:@needs_uv
    857:@needs_uv
    876:@needs_uv
    896:@needs_uv
    918:@needs_uv
    944:@needs_uv
    972:@needs_uv
    1035:@needs_uv
    1062:@needs_uv
    1086:@needs_uv
    1106:@needs_uv
    1156:@needs_uv
    1195:@needs_uv
    1214:@needs_uv
    1291:@needs_uv

### Call 7

Command:
    sed -n 1,140p tests/test_factory_seed.py; sed -n 390,520p tests/test_factory_seed.py
Exit: 0
Output:
        draft = (folder / "runs" / "spec-draft.md").read_text(encoding="utf-8")
        if redact:
            assert not re.search(HOST_PATTERN, draft), draft
            assert "One table, as <redacted> keeps it." in draft
        else:
            assert "One table, as Widget-42 keeps it." in draft


    @needs_uv
    def test_seed_spec_scaffold_matches_render_template(tmp_path, capsys, monkeypatch) -> None:
        """R3: the scaffold the spec-writer fills is the spec template as `sdlc.py`'s
        `render_template()` renders it, `NNN` kept, with the draft's slug and title and today."""
        root, folder = _seeded(tmp_path, capsys)
        monkeypatch.setattr(factory, "_claude", Session())
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
        assert code == 0, out
        stamp = date.today().isoformat()
        want, _ = sdlc.render_template(root, "spec.md", "NNN", "keep-drafts", stamp,
                                       "Keep reopened drafts")  # fmt: skip
        assert (folder / "spec.md").read_text(encoding="utf-8") == want

### Call 8

Command:
    grep -n "Rounds:\|cmd_seed_start, root\|docs-only\|_draft(\b\|def _draft" tests/test_factory_seed.py | head -30; grep -rn "docs-only round\|DOCS_ROUND_CLAUSE" tests/*.py | head
Exit: 0
Output:
    932:    _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    1011:    draft = _draft(1).replace("Keep them.", f"Keep them.\n\nNits taken in: {nits or 'none'}.")
    1013:    code, out = _run(capsys, factory.cmd_seed_start, root, ids[0], "build")
    1235:    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    1278:    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    1303:    (folder / "intent.md").write_text(_draft(2), encoding="utf-8", newline="\n")
    1307:    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    1584:    draft = _draft(1).replace("depends_on:\n", "depends_on: [009]\n")
    1586:    code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
    1610:    draft = _draft(tier, "sync-drafts")
    1621:    code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
    tests/test_factory_depth.py:426:        "to 2 rounds, plus one docs-only round when the last keeps only doc changes, when the "
    tests/test_factory_depth.py:484:        "to 2 rounds, plus one docs-only round when the last keeps only doc changes, when the "
    tests/test_factory_depth.py:539:        "(code and behaviour), plus one docs-only round; at most 29 agent runs"
    tests/test_factory_depth.py:911:    """271 R9: the docs round's rework says it is the docs-only round, names the kept changes'
    tests/test_factory_depth.py:923:    assert "docs-only round" in prompt and "edit README.md alone" in prompt, prompt
    tests/test_factory_depth.py:950:    assert "one docs-only round" in bullet and "the docs reviewer alone" in bullet
    tests/test_prompts.py:693:    "This is the docs-only round",
    tests/test_short_questions.py:238:    for term in ("./check.sh", factory.DOCS_ROUND_CLAUSE.strip(", "), "npm run dev",
    tests/test_skills.py:1766:        "<light rounds>, plus one docs-only round when the last keeps only doc changes, when the "

### Call 9

Command:
    sed -n 640,680p tests/test_factory_seed.py; sed -n 400,560p tests/test_factory_depth.py
Exit: 0
Output:
        for at, level in ((2, "full"), (3, "light")):
            assert lines[at] == _models_line(level, out)
        assert set(out["models_at"]["full"]) == set(factory.ROLES)
        assert len(lines) == 4


    def test_start_previews_no_gate(tmp_path, capsys) -> None:
        out = _preview(_change(tmp_path, 1, "plan"), capsys)
        assert out["preview"].splitlines()[0] == "Gate: no gate configured"


    def _models_line(level: str, out: dict) -> str:
        models, efforts = out["models_at"][level], out["efforts_at"][level]
        return f"Models, {level}: " + ", ".join(f"{r} {m} {efforts[r]}" for r, m in models.items())


    def test_the_build_preview_names_each_roles_model_and_effort(tmp_path, capsys) -> None:
        """454 R9: each `Models, <level>:` line names every role's model and effort; the builder on
        Fable, by `--model fable` or by the base branch's `[models]`, adds a `Fable:` line naming it
        and what Fable spends; with no role on Fable there is none."""

### Call 10

Command:
    grep -n "\[light\]" tests/test_factory_depth.py | head -5; grep -n "rounds = \|\"rounds\"" tests/test_factory_depth.py | head -10
Exit: 0
Output:
    182:    """R4, R5: a host's own `[light] reviewers` is used as set, and the Tier 2 default adds
    184:    root = _light_round(tmp_path / "set", 2, '[light]\nreviewers = ["code"]\n')
    194:    """136 R1: unset, `[light]` runs `behaviour` beside `code` at either tier, as the landing's
    255:    """136 R9: a host that set `rounds`, `[light]` and `[models]` gets what it set from `start`:
    259:        '[light]\nreviewers = ["code"]\nrounds = 1\n'
    258:        'reviewers = ["code", "security", "test", "behaviour"]\nrounds = 4\n'
    259:        '[light]\nreviewers = ["code"]\nrounds = 1\n'
    266:        assert (out["reviewers"], out["rounds"]) == (FULL, 4), tier
    267:        assert out["light"] == {"reviewers": ["code"], "rounds": 1, "chosen": True}, tier
    828:    _on_base(root, "rounds = 2\n")
    902:    assert cfg["light"]["rounds"] < cfg["rounds"]
    906:    taken = 2 + cfg["light"]["rounds"] * (light + per_round) + docs_round
    916:    assert factory.run_state.cheap_nits(_verdicts(root, capsys)["rounds"][-1]), "a cheap nit"
    934:    _on_base(root, "rounds = 2\n")

### Call 11

Command:
    sed -n 10090,10180p plugins/factory/scripts/factory.py
Exit: 0
Output:
        meta = run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
        # The round the session works on, none at the landing or in a patch round.
        if task in LAND_TASKS or task in PATCH_TASKS:
            rnd = None
        elif task in ("mend", REASK):
            rnd = mend_round(state, role)
        elif task in ("decided", "direct"):
            rnd = state["round"] or state["built"]
        else:
            rnd = state["round"]
        # Its model and effort, kept from its start by a resume (454 R5); never Fable under autopilot
        # (R13), and never a row added to a record the script didn't write.
        model, effort, model_from = started_as(
            root, folder, session, resumed, role, cfg, tier, state["depth"], rnd
        )
        if is_fable(model) and autopilot_running(root):
            why = f"autopilot never runs a session on Fable: the {role} would run on {model}"
            return emit({"change": folder.name, "task": task, "role": role, "problem": why}, 1)
        if not resumed and (

### Call 12

Command:
    sed -n 1,80p tests/test_factory_docs.py; grep -n "def test_the_prompt_names_the_docs_and_their_stale_lines" -A40 tests/test_factory_docs.py; grep -n "def _agent_task" -B3 -A30 tests/test_machine.py
Exit: 0
Output:
    639-        _round(root, 1)
    640-        (folder / "reviews" / "round-1" / "code.md").write_text(DISAGREEING, encoding="utf-8")
    641-        (folder / "runs" / "reviewer-code.sessions").write_text("s-code\n", encoding="utf-8")
    642-        return task, "code"
    643-    return task, None
    644-
    645-
    646-def _spy(records: list, name: str, real):
    647-    """`real`, noting `name` in `records` at each call."""
    648-
    649-    def spy(*a):
    650-        records.append(name)
    651-        return real(*a)
    652-
    653-    return spy
    654-
    655-
    656-@pytest.mark.parametrize("task", ["build", "land-review", "mend"])
    657-def test_an_agent_past_the_wait_leaves_the_folder_as_it_was(tmp_path, capsys, monkeypatch, task):
    658-    """R4, R8: with the pool full, no session starts; past the wait the agent reports a problem

### Call 13

Command:
    grep -n "def cmd_agent" -A12 plugins/factory/scripts/factory.py | head -30; grep -n "cmd_agent, root" tests/test_factory_agent.py | head -5; grep -n "cmd_agent" tests/test_machine.py | head -5
Exit: 0
Output:
    10014-    task: str,
    10015-    role: str | None,
    10016-    decided: str | None,
    10017-    revise: str | None = None,
    10018-    recheck: bool = False,
    10019-) -> int:
    10020-    """Run one agent for one step of the change's loop, as a session of its own in the change's
    10021-    worktree, and file its reply: the builder resumed with its context for a rework, an answer or
    10022-    a mend, the spec-writer for a revision or a recheck of its draft, every other agent a fresh
    10023-    session, a reask (264) a fresh one never recorded as the role's, so its next step resumes the
    281:    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    288:        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
    291:    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "test", None)
    307:    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    317:    code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
    675:        code, out = _run(capsys, factory.cmd_agent, root, "008", task, role, None)
    680:    _run(capsys, factory.cmd_agent, root, "008", task, role, None)
    698:    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    792:        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)
    795:    _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)

### Call 14

Command:
    sed -n 255,300p tests/test_factory_agent.py; grep -n "^def \|^class " tests/test_factory_agent.py | head -30
Exit: 0
Output:
    221:def _auth_change(tmp_path: Path, tier: int, config: str | None = SENSITIVE) -> Path:
    246:def test_the_builder_of_a_sensitive_tier_two_gets_its_case_effort(
    268:def _flag(argv: list[str], name: str) -> str | None:
    273:def test_every_session_the_factory_starts_gets_its_effort(
    295:def _start_rows(folder: Path) -> list[dict]:
    300:def test_a_resumed_session_keeps_its_model_and_effort(tmp_path, capsys, claude) -> None:
    341:def test_each_cost_row_names_its_effort_and_whose_model(
    365:def _staged(root: Path, stage: str) -> None:
    371:def test_start_with_model_fable_names_it_and_refuses_a_resumed_builder(
    408:def test_fable_is_recorded_only_by_the_person_and_reaches_only_its_runs_new_builder(
    459:def test_a_restart_on_fable_records_the_new_runs_first_round(
    475:def test_fable_records_the_round_start_reads(tmp_path, capsys, as_the_person) -> None:
    494:def _figures(cost: float | None, tokens_in: int = 10, tokens_out: int = 5) -> str:
    503:def test_each_agent_run_records_its_figures_and_a_resume_is_not_counted_twice(
    539:def test_a_run_reporting_no_cost_or_failing_still_counts(tmp_path, capsys, claude, monkeypatch):
    562:class _Done:
    569:def _stream(monkeypatch, stdout: str, returncode: int = 0) -> None:
    573:def _event(kind: str, text: str | None = None, **fields) -> str:
    581:def test_claude_returns_every_reply_in_order(tmp_path, monkeypatch) -> None:
    603:def test_a_recorded_stream_with_two_replies_reads_both(tmp_path, monkeypatch) -> None:

### Call 15

Command:
    sed -n 656,700p tests/test_machine.py; grep -n "setattr(factory, \"_claude\"" tests/*.py | head
Exit: 0
Output:
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        monkeypatch.setattr(factory.machine_pool, "_short_of_memory", lambda: True)
        ran = []
        monkeypatch.setattr(
            factory, "_claude", lambda argv, cwd: ran.append(argv) or (0, [BUILT], None, None)
        )
        before = _files(folder)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 1 and "memory" in out["problem"], out
        assert "slots" not in out["problem"] and not ran
    tests/factory_helpers.py:482:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_autopilot.py:1914:    monkeypatch.setattr(factory, "_claude", claude)
    tests/test_autopilot.py:2044:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: started.append(argv))
    tests/test_autopilot.py:2122:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Done.\n"], None, None))
    tests/test_autopilot.py:3430:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [reply], None, None))
    tests/test_evidence_record.py:218:    monkeypatch.setattr(factory, "_claude", run)
    tests/test_factory_agent.py:1121:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_agent.py:1149:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    tests/test_factory_agent.py:1662:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered it."], None, None))
    tests/test_factory_agent.py:1911:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))

### Call 16

Command:
    grep -n "def _agent_change" -A15 tests/test_machine.py; grep -n "^REASK\|^LAND_TASKS\|def mend_round\|def mend_problems\|def replaced_digest\|def mend_causes" plugins/factory/scripts/factory.py
Exit: 0
Output:
    617-    host whose base branch sets `[machine] slots`."""
    618-    root = _change(tmp_path)
    619-    _on_main(root, f"[machine]\nslots = {slots}\n")
    620-    (root / ".sdlc" / "work" / NAME / "runs").mkdir()
    621-    monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
    622-    return root
    623-
    624-
    625-DISAGREEING = "Both kept changes are in the code.\n\nVERDICT: CHANGES\n\nVERDICT: PASS\n"
    626-
    627-
    628-def _agent_task(root: Path, monkeypatch, task: str) -> tuple[str, str | None]:
    629-    """Ready the change for `task`'s session: a build; a landing's review, its prompt a stand-in;
    630-    or the mend of a code review whose verdicts disagree. Its task and role."""
    7978:LAND_TASKS = (
    7990:REASK = "reask"
    8236:def mend_round(state: dict, role: str) -> int:
    9695:def replaced_digest(target: Path, root: Path | None = None) -> str | None:
    9711:def mend_causes(role: str, problems: list[str]) -> list[str]:
    9747:def mend_problems(

### Call 17

Command:
    cat > /tmp/b514_list.py <<'EOF'
    import ast, sys
    src = open(sys.argv[1]).read()
    tree = ast.parse(src)
    lines = src.splitlines()
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_"):
            body = "\n".join(lines[node.lineno-1:node.end_lineno])
            if "board.html" in body or "_page_parts(" in body:
                decos = [ast.unparse(d) for d in node.decorator_list]
                print(node.lineno, node.end_lineno - node.lineno + 1, node.name, decos)
    EOF
    python3 /tmp/b514_list.py tests/test_board.py; python3 /tmp/b514_list.py tests/test_board.py | wc -l
Exit: 0
Output:
    5133 28 test_the_state_lists_ranked_instructions_first []
    5163 34 test_the_state_and_page_carry_each_open_deploy []
    5425 20 test_a_board_that_wont_reload_says_so_on_the_page ['needs_node']
    5503 33 test_the_strip_says_its_reading_age_and_stale_past_the_bound ['needs_node']
    5539 39 test_the_strip_reads_cpu_and_memory_alike ['needs_node']
    5613 28 test_one_bar_fills_to_what_binds ['needs_node']
    5651 29 test_the_bar_and_the_meter_end_together ['needs_node', "pytest.mark.parametrize(('slots', 'cap'), [(10, 298), (18, 538)])"]
    5759 13 test_the_bands_keep_their_place ['pytest.mark.portable']
    6014 6 test_the_subtitle_names_no_base_branch ['pytest.mark.portable']
    6023 7 test_a_strip_row_never_breaks_a_word ['pytest.mark.portable']
    6079 9 test_a_cards_state_is_its_stripe_alone ['pytest.mark.portable']
    6139 18 test_a_running_deploy_card_is_in_landing ['needs_node', "pytest.mark.parametrize(('kind', 'column', 'words'), [('running', 'landing', 'deploy · deploying'), ('crashed', 'needs-you', 'deploy · close stopped'), ('stopped', 'needs-you'
    6164 34 test_a_stopped_deploy_drawer_shows_its_lines_and_the_way_on ['needs_node']
    6201 19 test_the_deploy_drawer_is_built_by_h ['pytest.mark.portable']
    6223 30 test_icons_are_built_never_parsed ['pytest.mark.portable']
    6486 14 test_no_card_shows_the_decision_pill ['needs_node']
    6583 17 test_the_new_colours_meet_contrast ['pytest.mark.portable']
    6913 26 test_a_card_draws_its_action_row ['needs_node']
    7036 33 test_machine_line_names_the_culprit ['needs_node']
          58

### Call 18

Command:
    grep -n "^def _\|^PAGE\|^needs_node\|^[A-Z_]* = " tests/test_board.py | head -80
Exit: 0
Output:
    3215:def _drawer(files: dict[str, str], steps: list[tuple[str, str]]) -> dict:
    3268:GATE_WHY = "- ESCALATED: gate: tests/test_nothing_local.py fails on the behaviour record\n"
    3269:LOOK_WHY = "- ESCALATED: look: the drafts page reads oddly at phone width\n"
    3369:def _factory_at_state(root: Path, state: str, name: str | None = None) -> str:
    3384:def _hand_at_state(root: Path, state: str, name: str | None = None) -> str:
    3615:LABEL = {"planned": "Planned", "designing": "Designing", "building": "Building", "ready": "Ready",
    3617:STATES = ["Planned", "Designing", "Building", "Ready", "Landing"]
    3620:def _sections(out: str) -> dict[str, list[str]]:
    3633:def _placed(out: str) -> dict[str, str]:
    3664:def _land_steps_written(path: Path) -> set[str]:
    3999:PARK_SINCE = "2998-12-31T23:30:00Z"
    4002:def _parked_at(root: Path, deadline: str, since: str = PARK_SINCE) -> Path:
    4013:PARK_LINE = (
    4072:def _mending_run(root: Path, way: str, ago: int) -> Path:
    4154:def _stamp(seconds_ago: float = 0) -> str:
    4158:def _ship_marker(root: Path, name: str, step: str, ago: float = 60, change: str | None = None):
    4167:STALE_MARKERS = {
    4262:RUN_ID = "20261204T010000Z"
    4265:def _common(root: Path) -> Path:
    4269:def _autopilot_state(root: Path, **over) -> dict:

### Call 19

Command:
    sed -n 1353,1410p tests/test_board.py; sed -n 2415,2495p tests/test_board.py; grep -n "def _run_cards\|def _card_texts\|def _run_\|_DRAWER_RUN\|def _strip\b" tests/test_board.py | head
Exit: 0
Output:
            return tree
        if isinstance(tree, list):
            return "".join(_text(n) for n in tree)
        return _text(tree["kids"])


    needs_node = pytest.mark.skipif(
        not shutil.which("node"), reason="needs node to run the page's script"
    )

    MARKDOWN = """\
    ---
    id: 005
    stage: build
    ---
    812:def _run_at(
    2851:def _run_lock_path(root: Path) -> Path:
    3190:_DRAWER_RUN = r"""
    3224:        + [_DRAWER_RUN]
    5373:def _run_cards(call: str, given: object) -> object:

### Call 20

Command:
    sed -n 3186,3268p tests/test_board.py; sed -n 5360,5445p tests/test_board.py
Exit: 0
Output:
    def test_a_board_that_wont_reload_says_so_on_the_page() -> None:
        """502 R5: the status line, built by `statusLine()` and run under node, says `stale` and the
        error while `board.py` won't reload, whatever needs the person; else `live`, with how many
        changes need them. The poll shows what it builds."""
        need = [{"column": "needs-you"}, {"column": "needs-you"}, {"column": "building"}]
        states = [
            {"reload_error": "SyntaxError: board.py line 3", "changes": need},
            {"reload_error": None, "changes": need},
            {"reload_error": None, "changes": need[1:]},
            {"changes": need[2:]},
        ]
        assert _run_cards("input.map(statusLine)", states) == [
            {"text": "stale · SyntaxError: board.py line 3", "stale": True},
            {"text": "live · 2 need you", "stale": False},
            {"text": "live · 1 needs you", "stale": False},
            {"text": "live", "stale": False},
        ]
        _, script = _page_parts()
        poll = re.search(r"^async function poll\(\) \{(.*?)^\}$", script, re.S | re.M).group(1)
        assert "const line = statusLine(st);" in poll and "say(line.text, line.stale);" in poll

### Call 21

Command:
    wc -l scripts/board.html; grep -n "^// ----\|^function \|^async function \|^const [A-Z_]* = \|^let " scripts/board.html
Exit: 0
Output:
    1698:function paintTheme() {
    1706:// ---- end collapse and theme
    1710:function say(text, down) {
    1716:async function poll() {
    1731:let open = null;
    1733:let doc = null;
    1735:let raw = false;
    1738:let asking = 0;
    1740:function paint() {
    1752:async function show(change, path) {
    1777:function fileGroups(files) {
    1800:function fileList(c) {
    1824:function openDrawer(name, at) {
    1849:function openSeeds() {
    1866:function paintSeeds() {
    1872:function openDeploy(name) {
    1885:function paintDeploy() {
    1894:function closeDrawer() {
    1982:const FOCUSABLE = 'a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])';
    1983:function trapTab(e) {

### Call 22

Command:
    sed -n 300,312p tests/test_board.py; sed -n 455,470p tests/test_board.py; sed -n 770,808p tests/test_board.py; sed -n 870,906p tests/test_board.py
Exit: 0
Output:
        assert card["progress"]["steps"][-1]["label"] == "approve"
        out = {"next": "approve", "round": 2, "limit": 3, "reviewers": FULL, "stuck": [stuck],
               "untestable": [line]}  # fmt: skip
        _write(folder / factory.run_records.STEP, factory.step_text(out, "2026-11-17T10:00:00Z"))
        card = _cards(repo)["016-draft-tags"]
        progress = card["progress"]
        assert progress["early"] == {"stuck": [stuck], "untestable": [line]}
        assert _states(card) == TRACKS["approve"] and progress["step"] == "approve"
        assert progress["steps"][-1]["label"] == "approve (stuck, untestable)"
        out["untestable"] = []
        _write(folder / factory.run_records.STEP, factory.step_text(out, "2026-11-17T10:00:00Z"))
        assert _cards(repo)["016-draft-tags"]["progress"]["steps"][-1]["label"] == "approve (stuck)"
        assert card["column"] == "building" and card["needs"] == [], "the approver is still to decide"
        script = _page_parts()[1]
        row = re.search(r"function progressNotes\(p\) \{(.*?)\n\}", script, re.S).group(1)
        # 283: the approver, not the person, weighs an early stop: a neutral state line, never red.
        assert re.search(r"earlyReasons\(p\).*\"state\".*stopped early", row, re.S), row
        reasons = re.search(r"function earlyReasons\(p\) \{(.*?)\n\}", script, re.S).group(1)
        assert "early.stuck" in reasons and "early.untestable" in reasons, reasons
        assert '"flag"' not in row, "283: no early-stop line is a red flag"

### Call 23

Command:
    sed -n 738,1125p scripts/board.html
Exit: 0
Output:
        actionRow(c),
        sizeLine(c),
        h("div", { class: "card-line", hidden: true }, pill, footEnd(c)),
        body);
      // A run's stopped-early reasons fold under the card (283); its problems are the drawer's (457).
      const folds = [
        reasons.length > 1 ? fold(`${c.change} early`, `${plural(reasons.length, "reason")} it stopped early`, reasons) : null,
      ].filter(Boolean);
      // The chevron sits beside the card's button, never in it: a button holds no other (450 R8).
      const chevron = h("button", { class: "chev", type: "button", "data-toggle": c.change,
        "aria-expanded": "true", "aria-label": `Details of ${c.change}` }, "▾");
      return h("div", { class: "card-wrap", "data-wrap": c.change }, button, chevron, folds);
    }

    // A seed being drafted by `/sdlc-factory:build <register id>` (287), before any change exists:
    // a card of its own in Designing, saying where its draft is. It opens nothing: its folder is
    // private, and `/file` serves only an open change's.
    const SEED_STATE = {
      intent: "drafting its intent",
      specifying: "the spec-writer is running",

### Call 24

Command:
    sed -n 1125,1330p scripts/board.html
Exit: 0
Output:
        h("a", { href: "/autopilot?file=escalations", target: "_blank", rel: "noopener" },
          `${a.calls} call${a.calls === 1 ? "" : "s"} to review`));
    }

    // Why a step waits for the machine (359), in the words `status` says (`sdlc.py`'s `CAUSE_WORDS`).
    const CAUSE_WORDS = { slots: "slots full", memory: "memory pressure", cpu: "cores busy", unknown: "cause unknown" };

    // A card's wait for the machine (359 R8, 455 R21), from `c.machine_wait` alone, on one line: an
    // hourglass, its place in the gate queue and the slots it waits to take, why, by its icon, and
    // how long; the whole wait in words, as `status` says it, its title. Built by h().
    function machineWait(w) {
      if (!w) return null;
      const cause = w.cause in CAUSE_WORDS ? w.cause : "unknown";
      const said = `waiting for the machine: place ${w.place} · ${w.kind} · ${dur(w.waited)} · ${CAUSE_WORDS[cause]}`;
      return h("div", { class: "machine-wait", title: said },
        icon("hourglass", "waiting for the machine"), `#${w.place} · ${plural(w.weight, "slot")} ·`,
        icon(`cause-${cause}`, CAUSE_WORDS[cause]), dur(w.waited));
    }

    // How old the Machine strip's reading may be before its words read `stale` (459): a step takes a

### Call 25

Command:
    sed -n 1318,1352p tests/test_board.py; sed -n 1782,1790p tests/test_board.py; sed -n 2295,2412p tests/test_board.py
Exit: 0
Output:
        assert re.search(r"display:\s*grid", head) and "flex" not in head, head
        assert re.search(r"grid-template-columns:\s*1fr auto", head), head
        who = rule(".col-head .who").group(1)
        assert re.search(r"grid-column:\s*1 / -1", who) and re.search(r"grid-row:\s*2", who), who
        count = rule(".col-head .count").group(1)
        assert re.search(r"grid-row:\s*1", count) and "margin-left" not in count, count
        assert 'h("h2", {}, col.label), h("span", { class: "who" }, col.who)' in script, "DOM order"


    @pytest.mark.portable
    def test_an_empty_column_says_so() -> None:
        """2026-11-17-56, 455 R13: an empty column shows its dashed-card icon, labelled `empty` for
        assistive tech, never a sentence or a bare dash."""
        _, script = _page_parts()
        assert 'h("div", { class: "empty" }, icon("empty", "empty"))' in script
        assert "nothing waiting here" not in script and 'class: "empty" }, "—"' not in script
        assert re.search(r'^  empty: \[\["rect", \{[^\n]*"stroke-dasharray"', script, re.M), "dashed"


    # ---------------------------------------------------------------- the drawer's markdown (124)

### Call 26

Command:
    sed -n 2583,2662p tests/test_board.py; sed -n 2810,2848p tests/test_board.py
Exit: 0
Output:
        progress = card["progress"]
        assert progress["stopped"] is True and progress["after"] == "gate"
        assert [s["state"] for s in progress["steps"]] == LANDS["eject"]
        assert progress["problems"] == [why] and progress["train"] == "2 of 3"
        assert "the landing stopped at gate" in card["next"], card["next"]
        # `status` reads the eject as the board does, so the two never disagree on it.
        stop = sdlc.run_records.read_land_stop(folder)
        assert stop == card["land_stop"] == {"after": "gate", "problems": [why]}, "as status reads it"
        assert (
            "landing stopped at gate"
            in sdlc.needs_of({"stage": "test", "decision": None, "land_stop": stop})
            and card["column"] == "needs-you"
        ), card
        html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        assert "in a train" in html and "p.train" in html, "the page shows the place"
        _landing_at(repo, "gate", name="031-draft-plain")
        assert _cards(repo)["031-draft-plain"]["progress"]["train"] is None


    # ---------------------------------------------------------------- the train's run lock (167)

### Call 27

Command:
    sed -n 3019,3138p tests/test_board.py; sed -n 3442,3454p tests/test_board.py
Exit: 0
Output:
        assert (card["column"], card["needs"], card["land_stop"]) == ("landing", [], None)
        assert running, "a landing under way keeps its column"
        css, script = _page_parts()
        assert "landing-stopped" not in css and "landing-stopped" not in script
        assert re.search(
            r'key: "landing", label: "Landing", who: "being shipped, or committed"', script
        )



    @pytest.mark.portable
    def test_the_columns_name_the_state_of_the_work() -> None:
        """145 R17: the page's columns, keyed as `column()` returns them; 435 R11 adds Stalled."""
        html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        found = re.findall(r'\{ key: "([a-z-]+)", label: "([^"]+)"', html)
        assert found == [
            ("planned", "Planned"), ("designing", "Designing"), ("building", "Building"),
            ("ready", "Ready"), ("landing", "Landing"), ("stalled", "Stalled"),
            ("needs-you", "Needs you"),
        ]  # fmt: skip

### Call 28

Command:
    sed -n 3541,3582p tests/test_board.py; sed -n 3925,3985p tests/test_board.py; sed -n 4017,4040p tests/test_board.py
Exit: 0
Output:
        by whom, and until when; past its deadline with no stop recorded, Needs you."""
        later = "2999-01-01T00:00:00Z"
        _parked_at(repo, later)
        card = _cards(repo)["016-draft-tags"]
        assert card["column"] == "building", card
        gate = card["progress"]["steps"][board.TRACK.index("gate")]
        assert gate == {"name": "gate", "state": "parked", "label": PARK_LINE.format(deadline=later)}
        assert card["parked"]["holder"] == "219-other"
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        words = re.search(r"const STEP_WORDS = \{(.*?)\};", page).group(1)
        assert re.search(r'\bparked: "[^"]+"', words), words
        past = "2020-01-01T01:00:00Z"
        _write(repo / ".sdlc" / "work" / "016-draft-tags" / factory.run_records.PARKED,
               factory.parking.park_text({**card["parked"], "deadline": past}, []))  # fmt: skip
        card = _cards(repo)["016-draft-tags"]
        assert card["column"] == "needs-you"
        assert "parked past its deadline: free staging db" in card["needs"], card["needs"]


    @pytest.mark.portable

### Call 29

Command:
    sed -n 4085,4114p tests/test_board.py; sed -n 4243,4260p tests/test_board.py; sed -n 4493,4532p tests/test_board.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_card_autopilot_opened_carries_its_mark(repo) -> None:
        """245 R18: a card carries `opened_by` from its intent; the page marks it only when it is
        autopilot's, as text."""
        folder = _worktree(repo, "044-ap-opened", 1, "build")
        intent = folder / "intent.md"
        intent.write_text(
            intent.read_text(encoding="utf-8").replace("idea:\n", "idea:\nopened_by: autopilot\n"),
            encoding="utf-8", newline="\n",
        )  # fmt: skip
        cards = _cards(repo)
        assert cards["044-ap-opened"]["opened_by"] == "autopilot"
        assert cards["001-reopen-drafts"]["opened_by"] is None
        html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        lines = [line for line in html.splitlines() if "opened_by" in line]
        assert len(lines) == 1, lines
        assert re.search(
            r'c\.opened_by === "autopilot" \? h\("span", \{ class: "badge autopilot" \}, "autopilot"\)',
            lines[0],
        ), lines[0]

### Call 30

Command:
    sed -n 4745,4778p tests/test_board.py; sed -n 4829,4888p tests/test_board.py; sed -n 5001,5020p tests/test_board.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_the_machine_lines_are_built_as_text() -> None:
        """359 R8, 455 R21: the card's line and the band's are built by `h()`, in the words the spec
        names: the card's whole wait in its title, as `status` says it."""
        _, script = _page_parts()
        assert re.search(r"function machineWait\(w\) \{", script)
        assert re.search(r"function machineLine\(m, now\) \{", script)
        assert "waiting for the machine: place " in script
        for words in ("slots full", "memory pressure", "cause unknown", "`mem ${", "slots used"):
            assert words in script, words
        assert "slots in use" not in script, "the pool sentence is gone"
        body = re.search(r"function machineWait\(w\) \{(.*?)\n\}", script, re.S).group(1)
        assert "h(" in body and "innerHTML" not in body and 'icon("hourglass"' in body
        card = re.search(r"function card\(c\) \{(.*?)\n\}", script, re.S).group(1)
        assert "machineWait(c.machine_wait)" in card, "the card draws its wait"
        render = re.search(r"function render\(st\) \{(.*?)\n\}", script, re.S).group(1)
        assert "gateQueue(st.gate_queue, st.machine, st.at)" in render, "the strip is given the pool"

### Call 31

Command:
    sed -n 5098,5200p tests/test_board.py
Exit: 0
Output:
        )  # fmt: skip
        assert o["said"] == sdlc.deploy_line("291-open-old", old) and "steps" not in o
        assert (d["change"], d["state"], d["command"]) == ("290-open-two", "stopped", "make deploy 290")
        assert "sdlc.py deployed 290" in d["said"]
        # 488 R7: the fields the drawer reads.
        assert (d["exit"], d["line"], d["tail"], d["running"], d["train"]) == (
            77, "x", entry["tail"], False, False
        )  # fmt: skip
        assert "steps" not in d and "deploy_command" not in d
        assert record.read_bytes() == before
        assert all(c["change"] != "290-open-two" for c in st["changes"])
        _, script = _page_parts()
        card = re.search(r"function deployCard\(d\) \{(.*?)\n\}", script, re.S)
        assert card, "the deploy card's builder"
        assert "h(" in card.group(1) and "innerHTML" not in card.group(1)
        # 455 R10: first in the attention band's one gallery.
        assert "st.deploys" in script and "[...yourDeploys.map(deployCard)," in script


    # ---------------------------------------------------------------- 450: the redesign's fields

### Call 32

Command:
    sed -n 5500,5682p tests/test_board.py
Exit: 0
Output:
        assert kids == ["m-headline", "meter", "machine-bar"], kids
        [odd_gauge] = [n for n in _nodes(odd, "div") if n["attrs"].get("class") == "m-gauge"]
        assert odd_gauge["attrs"]["style"] == "--slots: 0", "only a whole number styles the gauge"
        css = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        gauge_css = _rule(css, ".m-gauge")
        size = re.search(r"max-width: calc\(var\(--slots\) \* (\d+)px - (\d+)px\)", gauge_css)
        assert size and "min-width: max-content" in gauge_css, gauge_css
        width = slots * int(size.group(1)) - int(size.group(2))
        assert width == cap, width
        gap = int(re.search(r"gap: (\d+)px", _rule(css, ".meter")).group(1))
        assert (width - (slots - 1) * gap) / slots == 28, "each cell is 28px at the cap"
        for selector in (".meter", ".machine-bar"):
            body = _rule(css, selector)
            assert "width: 100%" in body and "max-width" not in body, (selector, body)
        cell = _rule(css, ".meter .cell")
        assert "flex: 1 1 0" in cell and "max-width" not in cell, cell
        assert "max-width: 286px" not in css


    @needs_node

### Call 33

Command:
    grep -n "A test that can fail" -A25 docs/CONTRIBUTING.md | head -50; ls .sdlc/work/ | head; git log --oneline --all | grep -i "502" | head
Exit: 0
Output:
    198-4. **It reads source text where the claim is behaviour.** It greps a function's source and calls
    199-   that proof of what the function, and everything it calls, does.
    200-5. **Its fake's output is exactly what it asserts**, with no real logic between the two.
    201-6. **Its name claims X, but nothing in it would notice X breaking.**
    202-
    203-The check, for any test: name the line of real code it protects, imagine that line deleted or
    204-inverted, and ask whether the test would still pass. If it would, the test is tautological: rewrite
    205-it to fail there, or delete it, naming the test that already fails when that rule breaks.
    206-
    207-To look across many tests, run the cheap syntactic flags first, then read only the hits: an
    208-assert whose two sides call the same function, an assert reachable only under a branch, a source
    209-or file read (`inspect.getsource`, a `.py`, `board.html` or `SKILL.md` read) in a test whose name
    210-claims behaviour, a monkeypatched name that reappears in an assert. For a source-text test, follow
    211-the callees: a rule is often broken one call below the function the test greps, as release's
    514-tests-502-left
    inbox.md
    9248798b8 Close 505-tests-nits-from-502
    5e2da02f3 The [tests] nits 502 left: tests that can fail, and the driver's untested branch
    cf9f1d05b Close 502-tests-that-can-fail
    dec95022e Close 400-landing-keeps-fix-and-retries-refusal

### Call 34

Command:
    git show cf9f1d05b^2:.sdlc/work/502-tests-that-can-fail/notes.md 2>/dev/null | head -60 || git show cf9f1d05b --stat | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 35

Command:
    git show --stat cf9f1d05b | head -20; git show cf9f1d05b^1 --stat | head -5
Exit: 0
Output:
        Its artifacts are in ff71d0eb, and archived to https://github.com/faeldon/sdlc/issues/502.
        Closes #502

        Sdlc-Mode: factory
        Sdlc-Coverage: transcripts=1496 stages=ship
        Sdlc-Totals: elapsed=16 agent=222 response=5 away=0 blocked=0 stops=5 required=3 target=4 allowance=1 prompts=0 prompt_modes=- harness=0 command=0 ship_runs=0 auto=0 reenter=0 words=2 tools=461 in=740 cache_create=1132605 cache_read=564
        Sdlc-Stage: intent segments=0 elapsed=0 agent=0 response=4 response_median=1 away=0 blocked=0 gate=0 question=4 extra=0 prompts=0 reply=- checks=0 checks_failed=0 edits=artifact:1,code:40,doc:2,notes:4,plan:4,test:46 words=0 in=8 cache_
        Sdlc-Stage: ship segments=1 elapsed=16 agent=0 response=1 response_median=1 away=0 blocked=0 gate=1 question=0 extra=0 prompts=0 reply=approve checks=0 checks_failed=0 edits=- words=2 in=2 cache_create=1037 cache_read=350201 out=3872
        Sdlc-Role: Explore runs=3 agent=103 in=270 cache_create=491313 cache_read=12575007 out=78824 edits=0 shell_edits=0 bg=0 tool_errors=5 test_runs=3 broke=0
        Sdlc-Role: approver runs=1 agent=0 in=6 cache_create=36430 cache_read=69545 out=3731 model=sonnet edits=0 shell_edits=0 bg=0 tool_errors=0 test_runs=0 broke=0
        Sdlc-Role: builder runs=1 agent=116 in=392 cache_create=338447 cache_read=41286618 out=127613 model=opus edits=97 shell_edits=12 bg=1 tool_errors=15 test_runs=53 broke=1
        Sdlc-Role: reviewer-behaviour runs=2 agent=2 in=24 cache_create=78306 cache_read=402580 out=4580 model=sonnet edits=0 shell_edits=0 bg=0 tool_errors=0 test_runs=2 broke=0
        Sdlc-Role: reviewer-code runs=1 agent=0 in=10 cache_create=52467 cache_read=170534 out=2036 model=sonnet edits=0 shell_edits=0 bg=0 tool_errors=0 test_runs=0 broke=0
        Sdlc-Role: reviewer-docs runs=1 agent=0 in=8 cache_create=27971 cache_read=94534 out=1001 model=sonnet edits=0 shell_edits=0 bg=0 tool_errors=0 test_runs=0 broke=0
    commit ff71d0eb91bd4e4d5672b6f85e4b1fd0a6340ba8
    Author: James Faeldon <111378+altcoder@users.noreply.github.com>
    Date:   Sun Dec 20 23:42:15 2026 +0800

        Every test in the suite can fail: the tautological and drifted tests looked at again

### Call 36

Command:
    sed -n 5757,5773p tests/test_board.py; sed -n 6012,6031p tests/test_board.py; sed -n 6077,6090p tests/test_board.py; sed -n 6137,6255p tests/test_board.py
Exit: 0
Output:
                                    re.S | re.M).group(0)), "icon() draws through it"  # fmt: skip
        calls = [m.start() for m in re.finditer(r"(?<![\w.])icon\(", script)]
        assert len(calls) > 5, calls
        for at in calls:
            if script[at - 9 : at] == "function ":
                continue
            depth, i, comma = 0, at + len("icon("), False
            while depth >= 0:
                ch = script[i]
                depth += ch in "([{"
                depth -= ch in ")]}"
                comma = comma or (ch == "," and depth == 0)
                i += 1
            assert comma, f"an icon with no label: {script[at:i]}"
        for sink in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(",
                     "DOMParser", "createContextualFragment"):  # fmt: skip
            assert sink not in page, sink


    @needs_node

### Call 37

Command:
    sed -n 6484,6500p tests/test_board.py; sed -n 6581,6600p tests/test_board.py; sed -n 6911,6940p tests/test_board.py; sed -n 7034,7070p tests/test_board.py
Exit: 0
Output:
        for tree in (fresh, stale):
            [span] = _culprits(tree)
            assert _text(span) == said, _text(span)
            assert said not in _headline(tree), "the culprit is out of the nowrap headline"
            part = [n for n in tree["kids"] if isinstance(n, dict)]
            gauge = next(i for i, n in enumerate(part) if n["attrs"].get("class") == "m-gauge")
            assert part[gauge + 1] is span, "its own line, right under the gauge"
        assert [_culprits(t)[0]["attrs"]["class"] for t in (fresh, stale)] == [
            "m-culprit",
            "m-culprit stale",
        ]
        assert _headline(fresh).endswith("mem 1.1×"), _headline(fresh)
        none = _strips([{**culprit, "pressure": False}, {**_mem(1.1), "pressure": True}])
        assert not any(_culprits(t) for t in none), "a span with no pressure or no culprit"
        body = re.search(r"function machineLine\(m, now\) \{(.*?)\n\}", _page_parts()[1], re.S)
        assert '"m-culprit' in body.group(1) and "innerHTML" not in body.group(1)
        css = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        rule = re.search(r"^\.m-culprit \{([^}]*)\}", css, re.M)
        assert rule and "white-space: normal" in rule.group(1), "the culprit line wraps"
        assert re.search(r"\.m-culprit\.stale \{[^}]*var\(--muted\)[^}]*italic", css)

### Call 38

Command:
    grep -n "_run_cards(" tests/test_board.py | grep -o '_run_cards(.\{0,60\}' | sort | uniq -c | sort -rn | head -40; grep -n "^def _strips\|^def _headline\|^def _figs\|^def _bars\|^def _badge\|^def _labels\|^def _waiting_cards\|^DEPLOYS\|^MACHINE =\|^READ_AT\|^def _culprits\|^ROW_ICON_WORDS\|^PATH_WORDS\|^def _cpu\|^def _mem" tests/test_board.py
Exit: 0
Output:
       1 _run_cards("[machineWait(input[0]), machineWait(input[1])]", [
       1 _run_cards("[instructionsBand(input), instructionsBand([])]", lines)
       1 _run_cards("[gateQueue(input.q, input.m, input.now), gateQueue([], inpu
       1 _run_cards("[...input.map((r) => seedRow(r, null))]", [*SEED_ROWS, WAIT
       1 _run_cards('icon("copy", "copy")', None)
    5447:MACHINE = {"slots": 10, "used": 8, "by_kind": {"gate": 7, "agent": 1},
    5453:READ_AT = datetime(2026, 12, 18, 10, tzinfo=UTC).timestamp()
    5463:def _mem(ratio: float, **more: object) -> dict:
    5468:def _cpu(ratio: float) -> dict:
    5472:def _strips(readings: list[dict | None], now: float = READ_AT + 180) -> list:
    5480:def _figs(tree, cls: str = "") -> list[dict]:
    5487:def _headline(tree) -> str:
    5492:def _bars(tree) -> list[dict]:
    6092:DEPLOYS = {
    6124:def _badge(tree) -> str:
    6266:def _labels(tree) -> list[str]:
    6902:ROW_ICON_WORDS = {"stop": "landing stopped", "flag": "escalated", "wrench": "answers not built",
    6904:PATH_WORDS = {"straight": "happy path", "detour": "detour"}
    6907:def _waiting_cards() -> list[dict]:
    7030:def _culprits(tree) -> list[dict]:

### Call 39

Command:
    for p in 'progressNotes(input\[0\])' 'roundRows(input\[0\])' 'machineWait(input\[0\])' 'instructionsBand(input)' 'gateQueue(input.q' 'seedsView(input), (seedFilter' '_run_cards("seedsView(input)"' 'seedRow(r, null)' 'roundsTable(input' ; do n=$(grep -n "$p" tests/test_board.py | head -1 | cut -d: -f1); start=$(awk -v n=$n 'NR<=n && /^def test_/ {s=NR} END{print s}' tests/test_board.py); echo "== $p -> line $start"; sed -n "${start}p" tests/test_board.py; done
Exit: 0
Output:
    == progressNotes(input\[0\]) -> line 6342
    def test_a_timed_step_says_its_typical_time_and_its_basis() -> None:
    == roundRows(input\[0\]) -> line 6382
    def test_a_cards_rounds_are_one_block_of_rows() -> None:
    == machineWait(input\[0\]) -> line 6468
    def test_a_machine_wait_is_one_line() -> None:
    == instructionsBand(input) -> line 5731
    def test_the_focus_panel_shows_a_row_a_line() -> None:
    == gateQueue(input.q -> line 5683
    def test_the_strip_draws_its_meter_legend_and_queue() -> None:
    == seedsView(input), (seedFilter -> line 6559
    def test_a_theme_heading_counts_what_the_filter_shows() -> None:
    == _run_cards("seedsView(input)" -> line 6538
    def test_every_ready_row_has_one_copy_button() -> None:
    == seedRow(r, null) -> line 6521
    def test_a_seed_row_leads_with_its_kind() -> None:
    == roundsTable(input -> line 6446
    def test_the_drawer_shows_a_rounds_table() -> None:

### Call 40

Command:
    sed -n 6330,6470p tests/test_board.py
Exit: 0
Output:
            "built": False,
            "gate": "FAIL",
            "verified": None,
            "reviews": {"code": {"verdict": "CHANGES", "changes": 1}},
        }
        got = _run_cards("[roundsTable(input[0]), roundsTable(input[1])]", [
            {**CARD, "rounds": [ROUND_ONE], "land_rounds": [land]},
            {**CARD, "rounds": [], "land_rounds": []},
        ])  # fmt: skip
        assert got[1] is None
        rows = [[_text(c) for c in r["kids"]] for r in _nodes(got[0], "tr")]
        assert rows == [["round", "gate", "code", "test", "arbiter"],
                        ["B1", "PASS", "CHANGES 2", "PASS", "kept 1 · dropped 1"],
                        ["L1", "FAIL", "CHANGES 1", "–", "–"]], rows  # fmt: skip


    @needs_node
    def test_a_machine_wait_is_one_line() -> None:
        """455 R21: a card's machine wait is one line, no box: an hourglass, `#<place> · <weight>
        slots ·`, the cause's icon and the wait, the whole wait in words its title."""

### Call 41

Command:
    sed -n 5683,5757p tests/test_board.py; sed -n 6466,6484p tests/test_board.py
Exit: 0
Output:
        assert body == "land 008 alone first", body



    @needs_node
    def test_a_machine_wait_is_one_line() -> None:
        """455 R21: a card's machine wait is one line, no box: an hourglass, `#<place> · <weight>
        slots ·`, the cause's icon and the wait, the whole wait in words its title."""
        got = _run_cards("[machineWait(input[0]), machineWait(input[1])]", [
            {"place": 1, "kind": "gate", "weight": 3, "waited": 125, "cause": "memory"},
            {"place": 2, "kind": "agent", "weight": 1, "waited": 30, "cause": "odd"},
        ])  # fmt: skip
        assert got[0]["attrs"] == {
            "class": "machine-wait",
            "title": "waiting for the machine: place 1 · gate · 2m · memory pressure",
        }
        assert _text(got[0]) == "#1 · 3 slots ·2m"
        assert _labels(got[0]) == ["waiting for the machine", "memory pressure"]
        assert _labels(got[1]) == ["waiting for the machine", "cause unknown"]
        assert _text(got[1]) == "#2 · 1 slot ·30s"

### Call 42

Command:
    sed -n 6500,6582p tests/test_board.py; grep -n "seedCard\|autopilotBand\|shownAs\|stepCell\|STEP_WORDS" tests/test_board.py | head -20
Exit: 0
Output:
    def _luminance(colour: str) -> float:
        channels = [int(colour[i : i + 2], 16) / 255 for i in (1, 3, 5)]
        lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


    def _contrast(a: str, b: str) -> float:
        hi, lo = sorted((_luminance(a), _luminance(b)), reverse=True)
        return (hi + 0.05) / (lo + 0.05)


    @pytest.mark.portable
    1345:    words = re.search(r"const STEP_WORDS = \{(.*?)\};", script, re.S)
    2329:    assert keys == ["[st.changes, drafts, reg, deploys], shownAs"], keys
    2330:    shown = re.search(r"function shownAs\(k, v\) \{(.*?)\n\}", script, re.S)
    4030:    words = re.search(r"const STEP_WORDS = \{(.*?)\};", page).group(1)
    4501:    fn = html[html.index("function autopilotBand") :]
    4768:    cardfn = re.search(r"function seedCard\(d\) \{(.*?)\n\}", script, re.S)
    6156:    assert "[...seeds.map(seedCard), ...going.map(deployCard), ...cards.map(card)]" in render

### Call 43

Command:
    git grep -n "Needs you" -- docs README.md plugins/factory/README.md | head -8; git grep -n "being shipped, or committed\|Planned.*Designing" -- docs README.md skills | head
Exit: 0
Output:
    docs/FEATURES.md:58:- **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main checkout after the push and before the cleanup, never retried, and nothing read
    docs/FEATURES.md:172:- **`Needs you`**: a change waiting on the person, each card saying for what. Specified: `scripts/board.html`. Depends on: `WAIT`.
    docs/FEATURES.md:173:- **`attention band`**: Needs you and Stalled, one section headed with both counts, leading the page at every width above the five columns of the flow, one quiet line while both are empty. Specified: `scripts/board.html
    docs/REFERENCE.md:193:every other entry under Needs you, a stopped one followed by its kept lines, stdout's then
    docs/REFERENCE.md:914:never under *Needs you* (`plugins/factory/README.md`, *Your instructions about the queue*).
    docs/REFERENCE.md:999:wait for it`, and stays off Needs you until the agent replies or runs past its 3-hour timeout. A
    docs/REFERENCE.md:1017:`■ Stalled`, just above Needs you and printed only when it holds a change, lists each factory
    docs/REFERENCE.md:1033:`status` ends with `■ Needs you`, which on the board leads the attention band at the top of the
    docs/FEATURES.md:170:- **`Landing`**: being shipped, or committed and on its way to the base branch. Specified: `scripts/board.html`. Depends on: `stage: shipped`.
    docs/REFERENCE.md:1009:(`column()` in `sdlc.py`, which the board calls): `■ Planned`, `■ Designing`, `■ Building`, `■
    docs/REFERENCE.md:1254:(its `runs/held.md`, at `plan` or `design`) stays in Planned or Designing, never Needs you. Its
    skills/status/SKILL.md:53:**The open changes come under the board's states**, in its order: `■ Planned`, `■ Designing`,

### Call 44

Command:
    git log --diff-filter=A --name-only --format= -- '.sdlc/work/*/checks.md' | head -5; f=$(git log --diff-filter=A --name-only --format='%H' -- '.sdlc/work/*/checks.md' | head -1); git log --all --format=%H -n 300 -- '.sdlc/work/*/checks.md' | head -3; grep -n "read-only\|READ_ONLY_CHECK\|def read_only" plugins/factory/scripts/factory.py | head -10
Exit: 0
Output:
    .sdlc/work/512-product-doc-horizon/checks.md
    .sdlc/work/511-checks-know-their-base/checks.md
    .sdlc/work/508-supervisor-reads-less/checks.md
    .sdlc/work/507-docs-point-at-the-code/checks.md
    .sdlc/work/503-remove-older-deploy-shim/checks.md
    e31cff2cbf7f4c6d47879610c3742db49f527375
    c58b6c55666484026359bbb345e75715b58030c7
    aab61523a9867ee139726d9a36cf616879f76683
    101:the approver mends once (`run_state.uncarried()`). `ask`, read-only, lists what is
    2233:        "checks run before stage: test when every command is on the read-only list, "
    4404:    "what the person has to decide on a change, read-only",
    6197:    process can take, is a gate gone. Opened read-only, never created."""
    9852:        # since the yes, every changed command on the read-only list, and no current judgement.
    10543:    read-only, never created or removed (`_ticket_alive()`); None outside git, where none can be
    11001:    changed ones both the read-only list and the approver cleared; and autopilot before its
    11137:    "run a change's read-only acceptance checks before stage test, or hold them; at stage build",
    12877:        # A git repo a server built in its copy holds read-only objects Windows won't remove.
    13516:    # Git's read-only answers are kept for the whole command (385 R1), emptied at every write,

### Call 45

Command:
    for c in 508-supervisor-reads-less 507-docs-point-at-the-code; do h=$(git log --format=%H -n1 --diff-filter=D -- .sdlc/work/$c/checks.md); git show $h^:.sdlc/work/$c/checks.md | grep -n "python\|uv run" | head -5; done
Exit: 0
Output:
    16:uv run --quiet --group dev python - <<'EOF'
    67:uv run --quiet --group dev python - <<'EOF'
    121:uv run --quiet --group dev python - <<'EOF'
    152:uv run --quiet --group dev python - <<'EOF'
    177:uv run --quiet --group dev python - <<'EOF'
    17:python3 - "$(git merge-base HEAD main)" <<'PY'
    93:python3 - "$(git merge-base HEAD main)" <<'PY'

### Call 46

Command:
    sed -n 376,396p tests/test_factory_seed.py; sed -n 600,640p tests/test_factory_seed.py
Exit: 0
Output:
        "## Requirements\n\nR1. A reopened draft survives.\n\n## Design\n\nOne table.\n"
    )


    @needs_uv
    def test_seed_start_takes_model_fable_as_start_does(tmp_path, capsys, monkeypatch) -> None:
        """454 R8, R9: the seed form's `--model fable` shows the builder on Fable at its effort, in
        its question and preview, writing only `shown`; refused under autopilot."""
        root, folder = _seeded(tmp_path, capsys, tier=1)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build", "fable")
        assert code == 0, out
        assert (out["fable"]["chosen"], out["fable"]["round"]) == (True, 1)
        assert out["models_at"]["full"]["builder"] == "fable"
        assert out["efforts_at"]["light"]["builder"] == "high"
        assert f"the builder on Fable ({factory.FABLE_SPEND})" in out["question"]
        assert f"Fable: builder; {factory.FABLE_SPEND}" in out["preview"].splitlines()
        assert out["fable"]["preview"] == out["preview"]
        assert not (folder / factory.FABLE_RECORD).exists()
        monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build", "fable")

### Call 47

Command:
    grep -n "def ask_fields" -A25 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    2384-    details, _, answers = long.rpartition(" (")
    2385-    shown = answers.removesuffix(")").split(" / ")
    2386-    held = (hold or {}).get("typed") or []
    2387-    own = [t for t in held if t in ((hold or {}).get("answer"), (hold or {}).get("plain"))]
    2388-    pool = [*shown, *(t for t in held if t not in own)]
    2389-    dialog, typed = dialog_answers(pool, own)
    2390-    return {"details": details, "question": short_question(opening, eye, dialog, typed),
    2391-            "typed": typed}  # fmt: skip
    2392-
    2393-
    2394-NO_GATE_EYE = "No gate configured: nothing checks a build before its reviewers read it."
    2395-
    2396-
    2397-def run_eye(start: dict, check: str | None) -> list[str]:
    2398-    """The `⚠ ` lines a build's or a seed's run gives (499 R4): no gate configured, then each
    2399-    role on Fable with what Fable spends."""
    2400-    eye = [] if check else [NO_GATE_EYE]
    2401-    if on := on_fable(start):
    2402-        eye.append(f"{_listed([role_name(r) for r in on])} on Fable ({FABLE_SPEND}).")
    2403-    return eye

### Call 48

Command:
    grep -n "^def test_seed_start_takes_model_fable_as_start_does" tests/test_factory_seed.py
Exit: 0
Output:
    626:def test_seed_start_takes_model_fable_as_start_does(tmp_path, capsys, monkeypatch) -> None:

### Call 49

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k docs_round 2>&1 | tail -15
Exit: 0
Output:
            [line] = [x for x in out["preview"].splitlines() if x.startswith("Rounds: ")]
            assert re.fullmatch(
                r"Rounds: full, up to \d \(.+\); light, up to \d \(.+\)"
                r"(, plus one docs-only round)?; at most \d+ agent runs",
                line,
            ), line
            in_question = "plus one docs-only round" in out["details"]
    >       assert ("plus one docs-only round" in line) is in_question is named, (line, out["details"])
    E       AssertionError: ('Rounds: full, up to 3 (code, security, test and behaviour); light, up to 2 (code and behaviour); at most 29 agent ru...n every command is on the read-only list, at most 29 agent runs, agents in auto, all left uncom
    E       assert ('plus one docs-only round' in 'Rounds: full, up to 3 (code, security, test and behaviour); light, up to 2 (code and behaviour); at most 29 agent runs') is True

    tests/test_factory_seed.py:656: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_a_seeds_preview_names_the_docs_round_its_question_names[sensitive]
    1 failed, 2 passed, 91 deselected in 4.93s

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old1 = '''    waits: list[dict] | None = None, notes: dict | None = None,
    ) -> str:  # fmt: skip
        """The seed gate's dialog preview: with a hold, a `Waits on:` line for each of `waits`; the'''
    assert s.count(old1) == 1
    print("ok")
    EOF
Exit: 0
Output:
    ok

### Call 51

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k docs_round 2>&1 | tail -3
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 91 deselected in 3.78s

### Call 52

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k docs_round 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: ('Rounds: full, up to 3 (code, security, test and behaviour); light, up to 2 (code and behaviour); at most 29 agent ru...n every command is on the read-only list, at most 29 agent runs, agents in auto, all left uncom
    E       assert ('plus one docs-only round' in 'Rounds: full, up to 3 (code, security, test and behaviour); light, up to 2 (code and behaviour); at most 29 agent runs') is True
    1 failed, 2 passed, 91 deselected in 3.87s

### Call 53

Command:
    grep -n "^from factory_helpers import" -A16 tests/test_factory_docs.py | head -18; grep -n "^def _run\b\|^def _run(" tests/factory_helpers.py
Exit: 0
Output:
    14:from factory_helpers import (
    15-    LISTED,
    16-    NAME,
    17-    ROOT,
    18-    _build_report,
    19-    _change,
    20-    _git,
    21-    _review,
    22-    _touch,
    23-    _verdicts,
    24-    _verified,
    25-    factory,
    26-    sdlc,
    27-)
    28-
    29-
    30-def _docs_on_main(root: Path, docs: str, *files: tuple[str, str]) -> None:
    132:def _run(capsys, fn, *args) -> tuple[int, dict]:

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_docs.py")
    s = p.read_text()
    s = s.replace("    _git,\n    _review,\n", "    _git,\n    _review,\n    _run,\n", 1)
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_factory_docs.py -k session_prompt 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 5, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'
    E       NameError: name '_run' is not defined
    tests/test_factory_docs.py:310: NameError
    E       NameError: name '_run' is not defined
    tests/test_factory_docs.py:310: NameError
    E       NameError: name '_run' is not defined
    tests/test_factory_docs.py:310: NameError
    E       NameError: name '_run' is not defined
    tests/test_factory_docs.py:310: NameError
    E       NameError: name '_run' is not defined
    tests/test_factory_docs.py:310: NameError
    5 failed, 37 deselected in 0.87s

### Call 55

Command:
    uv run --group dev pytest -q tests/test_factory_docs.py -k session_prompt 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Output:
    5 passed, 37 deselected in 1.34s

### Call 56

Command:
    uv run --group dev pytest -q tests/test_factory_docs.py -k session_prompt 2>&1 | grep -E "^E   *AssertionError|passed|failed|^FAILED" | head -12
Exit: 0
Output:
    E           AssertionError: Change folder: .sdlc/work/008-reopen-drafts. Worktree: <tmp>/pytest-of-<user>/pytest-3753/test_the_docs_reviewers_sessio0/repo. Review round 1.
    E           AssertionError: Review it.
    E           AssertionError: Review it.
    E           AssertionError: Review it.
    FAILED tests/test_factory_docs.py::test_the_docs_reviewers_session_prompt_names_its_docs[review]
    FAILED tests/test_factory_docs.py::test_the_docs_reviewers_session_prompt_names_its_docs[land-review]
    FAILED tests/test_factory_docs.py::test_the_docs_reviewers_session_prompt_names_its_docs[reask]
    FAILED tests/test_factory_docs.py::test_the_docs_reviewers_session_prompt_names_its_docs[land-reask]
    4 failed, 1 passed, 37 deselected in 2.49s

### Call 57

Command:
    uv run --group dev pytest -q tests/test_factory_docs.py -k session_prompt 2>&1 | grep -E "passed|failed|^FAILED" | head -12
Exit: 0
Output:
    FAILED tests/test_factory_docs.py::test_the_docs_reviewers_session_prompt_names_its_docs[land-review]
    FAILED tests/test_factory_docs.py::test_the_docs_reviewers_session_prompt_names_its_docs[reask]
    FAILED tests/test_factory_docs.py::test_the_docs_reviewers_session_prompt_names_its_docs[land-reask]
    3 failed, 2 passed, 37 deselected in 1.44s

### Call 58

Command:
    git diff --stat && uv run --group dev pytest -q tests/test_factory_docs.py tests/test_factory_seed.py -k "session_prompt or docs_round" 2>&1 | tail -2
Exit: 0
Output:
     plugins/factory/scripts/factory.py | 21 +++++++++--------
     tests/test_factory_docs.py         | 46 ++++++++++++++++++++++++++++++++++++++
     tests/test_factory_seed.py         | 34 ++++++++++++++++++++++++++++
     3 files changed, 92 insertions(+), 9 deletions(-)
    ........                                                                 [100%]
    8 passed, 128 deselected in 5.56s

### Call 59

Command:
    sed -n 1,42p tests/test_board.py; sed -n 2484,2490p tests/test_board.py
Exit: 0
Output:
    ROOT = Path(__file__).resolve().parent.parent


    def _load(name: str, path: Path):
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    sdlc = _load("sdlc_board_under_test", ROOT / "scripts" / "sdlc.py")
    factory = _load("factory_board_pins", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    board = sdlc._load_board()

        return _text(tree["kids"])


    needs_node = pytest.mark.skipif(
        not shutil.which("node"), reason="needs node to run the page's script"
    )

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text(encoding="utf-8")
    block = '''needs_node = pytest.mark.skipif(
        not shutil.which("node"), reason="needs node to run the page's script"
    )
    '''
    assert s.count(block) == 1
    s = s.replace(block + "\n", "", 1) if (block + "\n") in s else s.replace(block, "", 1)
    anchor = 'board = sdlc._load_board()\n'
    assert s.count(anchor) == 1
    s = s.replace(anchor, anchor + "# A test that runs the page's script under node (`_run_cards()`) is marked so.\n" + block, 1)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)
    EOF
    sed -n 38,48p tests/test_board.py; grep -n "^needs_node" tests/test_board.py
Exit: 75
Output:
    514-tests-502-left: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text(encoding="utf-8")
    block = '''needs_node = pytest.mark.skipif(
        not shutil.which("node"), reason="needs node to run the page's script"
    )
    '''
    assert s.count(block) == 1
    s = s.replace(block + "\n", "", 1)
    anchor = 'board = sdlc._load_board()\n'
    assert s.count(anchor) == 1
    s = s.replace(anchor, anchor + "# A test that runs the page's script under node (`_run_cards()`) is marked so.\n" + block, 1)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)
    EOF
    sed -n 38,48p tests/test_board.py; grep -n "^needs_node" tests/test_board.py
Exit: 0
Output:
    sdlc = _load("sdlc_board_under_test", ROOT / "scripts" / "sdlc.py")
    factory = _load("factory_board_pins", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    board = sdlc._load_board()
    # A test that runs the page's script under node (`_run_cards()`) is marked so.
    needs_node = pytest.mark.skipif(
        not shutil.which("node"), reason="needs node to run the page's script"
    )

    INTENT = """\
    ---
    43:needs_node = pytest.mark.skipif(

### Call 62

Command:
    uv run --group dev pytest -q tests/test_board.py -k "gate_badge_is_built or rebasing_badge or early_stop or bar_fills_to_the_steps or step_s_state or capped_fraction" 2>&1 | grep -E "^E  |passed|failed|^FAILED|Error" | head -20
Exit: 0
Output:
    7 passed, 624 deselected in 1.42s

### Call 63

Command:
    grep -n "^def _waiting_cards" -A30 tests/test_board.py
Exit: 0
Output:
    6965-    cards = _waiting_cards()
    6966-    got = _run_cards("input.map(card)", [*cards, CARD])
    6967-    for card, tree in zip(cards, got, strict=False):
    6968-        row = card["yours"]
    6969-        button = tree["kids"][0]
    6970-        kids = [k["attrs"].get("class") for k in button["kids"]]
    6971-        assert kids[:4] == ["card-top", "title", f"yours {card['column']}", "size"], kids
    6972-        drawn = button["kids"][2]
    6973-        assert drawn["tag"] == "div" and drawn["attrs"]["title"] == row["why"], drawn["attrs"]
    6974-        assert drawn["attrs"]["data-yours"] == card["change"]
    6975-        assert _text(drawn) == row["words"], (_text(drawn), row["words"])
    6976-        want = [ROW_ICON_WORDS[row["icon"]]] if row["icon"] else []
    6977-        want += [PATH_WORDS[row["path"]]] if row["path"] else []
    6978-        assert _labels(drawn) == want, (row["state"], _labels(drawn))
    6979-        words = [k for k in drawn["kids"] if k["attrs"].get("class") == "yours-words"]
    6980-        assert len(words) == 1 and _text(words[0]) == row["words"]
    6981-    assert not [n for n in _nodes(got[-1]) if "data-yours" in n["attrs"]], "no row, none drawn"
    6982-    _, script = _page_parts()
    6983-    for name in ("flag", "flag-check", "wrench", "stop", "check", "arrow-straight",
    6984-                 "arrow-detour", "github"):  # fmt: skip

### Call 64

Command:
    uv run --group dev pytest -q tests/test_board.py -k "says_what_it_needs" 2>&1 | grep -E "^E  |passed|failed|^FAILED|Error" | head -20
Exit: 0
Output:
    2 passed, 630 deselected in 0.77s

### Call 65

Command:
    uv run --group dev pytest -q tests/test_board.py -k "render_key or shown_as_holds" 2>&1 | grep -E "^E  |passed|failed|^FAILED|Error" | head -20
Exit: 0
Output:
    2 passed, 631 deselected in 0.78s

### Call 66

Command:
    grep -n "    html = (ROOT / \"scripts\" / \"board.html\").read_text(encoding=\"utf-8\")\n    assert \"in a train\"" tests/test_board.py; grep -n 'assert "in a train" in html' -B2 -A3 tests/test_board.py
Exit: 75
Output:
    514-tests-502-left: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 67

Command:
    grep -n 'assert "in a train" in html' -B2 -A3 tests/test_board.py
Exit: 0
Output:
    2907-    ), card
    2908-    html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    2909:    assert "in a train" in html and "p.train" in html, "the page shows the place"
    2910-    _landing_at(repo, "gate", name="031-draft-plain")
    2911-    assert _cards(repo)["031-draft-plain"]["progress"]["train"] is None
    2912-

### Call 68

Command:
    grep -n 'assert "p.wait" in html and "running" in html' -B3 -A1 tests/test_board.py
Exit: 0
Output:
    3663-        "waiting to stack on 030: wait for it, or /sdlc-factory:land 031 if its session ended"
    3664-    )
    3665-    html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    3666:    assert "p.wait" in html and "running" in html
    3667-

### Call 69

Command:
    uv run --group dev pytest -q tests/test_board.py -k "landings_notes or unattended_only or stopped_landing or arbitrate or lines_come_from or labels_a_landing or train_of_three or parked_card or being_mended or autopilot_opened or counts_acceptance or names_its_command" 2>&1 | grep -E "^E  |passed|failed|^FAILED|Error" | head -30
Exit: 0
Output:
    24 passed, 612 deselected in 9.28s

### Call 70

Command:
    grep -n "autopilotBand(" scripts/board.html; grep -n "def _autopilot_state" -A30 tests/test_board.py | head -40
Exit: 0
Output:
    4400-    for name, mine in changes.items():
    4401-        mine.update(name=name, worktree=str(tree / name), seed="2026-12-01-1", tier=1)
    4402-    state = {
    4403-        "id": RUN_ID, "started": _stamp(2 * 3600), "bounds": {"usd": 50.0, "hours": 6.0,
    4404-        "seeds": [], "themes": [], "level": 2},
    4405-        "config": {"debt": 40, "risk": 30, "parallel": 3,
    4406-                   "debt_weights": factory.autopilot.DEBT_WEIGHTS,
    4407-                   "risk_weights": {**factory.autopilot.RISK_WEIGHTS,
    4408-                                    **factory.autopilot.RISK_FACTORS}},
    4409-        "waves": [["2026-12-01-1"], ["2026-12-01-2"]], "plans": [], "seeds": {},
    4410-        "changes": changes,
    4411-        "calls": [{"kind": "default", "change": "041-ap-ready", "id": "D1"},
    4412-                  {"kind": "look", "change": "041-ap-ready", "id": "D2"},
    4413-                  {"kind": "intent", "change": "043-ap-building", "id": None}],
    4414-    }  # fmt: skip
    4415-    state.update(over)
    4416-    _write(_common(root) / factory.run_records.AUTOPILOT_STATE, json.dumps(state))
    4417-    return state
    4418-
    4419-

### Call 71

Command:
    grep -n "\"hours\":\|\"usd\":\|\"debt\":\|\"risk\":\|\"counts\":\|\"calls\":\|\"wave\":\|\"summary\":\|\"interrupted\":\|\"ended\":" scripts/board.py | head -20
Exit: 0
Output:
    366:        return {"running": False, "ended": {"at": end["at"], "reason": end.get("reason")},
    367:                "summary": summary.as_posix()}  # fmt: skip
    368:    return {"running": False, "interrupted": True}
    383:    usd = sum((records.cost(f) or {"usd": 0.0})["usd"] for f in folders if f.is_dir())
    388:        "hours": {"used": round(used, 2), "limit": limit,
    390:        "usd": {"spent": round(usd, 4), "limit": bounds.get("usd")},
    391:        "debt": {"spent": debt["spent"], "limit": debt["limit"]},
    392:        "risk": {"spent": risk["spent"], "limit": risk["limit"]},
    393:        "wave": len(state["waves"]),
    394:        "counts": {
    401:        "calls": len(state["calls"]),

### Call 72

Command:
    uv run --group dev pytest -q tests/test_board.py -k "shipping_only or autopilot_band or band_shows_only" 2>&1 | grep -E "^E  |passed|failed|^FAILED|Error" | head -30
Exit: 75
Output:
    514-tests-502-left: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 73

Command:
    uv run --group dev pytest -q tests/test_board.py -k "shipping_only or autopilot_band or band_shows_only" 2>&1 | grep -E "^E  |passed|failed|^FAILED|Error" | head -30
Exit: 0
Output:
    E       AssertionError: [['shipping: preflight', 'shipping: preflight'], []]
    E       assert [['shipping: ...eflight'], []] == [['shipping: preflight'], []]
    E
    E         At index 0 diff: ['shipping: preflight', 'shipping: preflight'] != ['shipping: preflight']
    E         Use -v to get more diff
    tests/test_board.py:4376: AssertionError
    E       AssertionError: assert False
    E        +  where False = <built-in method startswith of str object at 0x10cbeb0f0>('autopilot running unattendedrun 20261204T010000Z2.0h used, 4.0h left')
    E        +    where <built-in method startswith of str object at 0x10cbeb0f0> = 'autopilot running unattendedrun 20261204T010000Z2h used, 4h left$1.50 of $50review debt 3 of 40change risk 0 of 30wave 2opened 4 · built 2 · landed 1 · parked
    tests/test_board.py:4646: AssertionError
    FAILED tests/test_board.py::test_the_page_says_shipping_only_from_the_marker
    FAILED tests/test_board.py::test_the_autopilot_band_is_built_from_its_state
    2 failed, 1 passed, 634 deselected in 0.97s

### Call 74

Command:
    uv run --group dev pytest -q tests/test_board.py -k "shipping_only or autopilot_band or band_shows_only" 2>&1 | grep -E "^E  |passed|failed|^FAILED|Error" | head -30
Exit: 0
Output:
    3 passed, 634 deselected in 0.63s

### Call 75

Command:
    sed -n 1436,1519p scripts/board.html
Exit: 0
Output:
        ...lines.map((i) => h("details", { class: "instruction" },
          h("summary", {}, i.id, i.rank ? h("strong", {}, ` #${i.rank}`) : null, " ", i.name || i.words),
          h("div", { class: "instruction-body" },
            h("div", { class: "instruction-words" }, i.words),
            i.names.length ? h("div", {}, `names ${i.names.join(", ")}`) : null,
            i.until ? h("div", {}, `until ${i.until}`) : null,
            (i.points || []).map((p) => h("div", {}, `→ ${p}`)),
            i.stale ? h("div", {}, "stale: its change is gone") : null,
            i.check ? h("div", { class: "instruction-words" }, `how to check: ${i.check}`) : null))));
    }

    // The status line's words from a served state (502 R5), and whether they say the board is stale:
    // `board.py` changed under the server and wouldn't load (`st.reload_error`), so what shows is the
    // code it had; else `live`, with how many changes need the person.
    function statusLine(st) {
      if (st.reload_error) return { text: `stale · ${st.reload_error}`, stale: true };
      const need = st.changes.filter((c) => c.column === "needs-you").length;
      return { text: need ? `live · ${need} need${need === 1 ? "s" : ""} you` : "live", stale: false };
    }
    // ---- end cards

### Call 76

Command:
    grep -n '    assert ".card.seed" in css' -A3 tests/test_board.py
Exit: 0
Output:
    4899:    assert ".card.seed" in css
    4900-
    4901-
    4902-# ---------------------------------------------------------------- 291 R13: a held card

### Call 77

Command:
    uv run --group dev pytest -q tests/test_board.py -k "seeds_view" 2>&1 | grep -E "^E  |passed|failed|^FAILED|Error" | head -30
Exit: 0
Output:
    2 passed, 636 deselected in 0.68s

### Call 78

Command:
    grep -n "def test_the_machine_lines_are_built_as_text" -A16 tests/test_board.py; grep -n "def test_the_board_shows_the_gate_queue\|def test_the_board_strip_names_each_kind" -A4 tests/test_board.py
Exit: 0
Output:
    5165-        assert words in script, words
    5166-    assert "slots in use" not in script, "the pool sentence is gone"
    5167-    body = re.search(r"function machineWait\(w\) \{(.*?)\n\}", script, re.S).group(1)
    5168-    assert "h(" in body and "innerHTML" not in body and 'icon("hourglass"' in body
    5169-    card = re.search(r"function card\(c\) \{(.*?)\n\}", script, re.S).group(1)
    5170-    assert "machineWait(c.machine_wait)" in card, "the card draws its wait"
    5171-    render = re.search(r"function render\(st\) \{(.*?)\n\}", script, re.S).group(1)
    5172-    assert "gateQueue(st.gate_queue, st.machine, st.at)" in render, "the strip is given the pool"
    5173-
    4992:def test_the_board_shows_the_gate_queue(repo) -> None:
    4993-    """309 R16: `/state.json`'s `gate_queue` is the queue `status` lists, in order, `[]` for
    4994-    none; the board makes and removes no ticket, a dead one included, and the page draws it with
    4995-    `h()`, which sets `textContent`."""
    4996-    assert board.state(repo)["gate_queue"] == []
    --
    5024:def test_the_board_strip_names_each_kind(repo) -> None:
    5025-    """355 R15: `/state.json`'s `gate_queue` carries each waiting step's `kind` and `weight`, and
    5026-    the page's `gateQueue()` draws both, with `h()`."""
    5027-    common = _common(repo)
    5028-    tickets = [factory.machine_pool._take_ticket(common, "001-reopen-drafts", "normal", 0,

### Call 79

Command:
    python3 - <<'EOF'
    p = "tests/test_board.py"
    s = open(p, encoding="utf-8").read()
    reps = [
    ('''    none; the board makes and removes no ticket, a dead one included, and the page draws it with
        `h()`, which sets `textContent`."""''',
    '''    none; the board makes and removes no ticket, a dead one included. The page's `gateQueue()`
        draws it, run under node in `test_the_strip_draws_its_meter_legend_and_queue`."""'''),
    ('''    """355 R15: `/state.json`'s `gate_queue` carries each waiting step's `kind` and `weight`, and
        the page's `gateQueue()` draws both, with `h()`."""''',
    '''    """355 R15: `/state.json`'s `gate_queue` carries each waiting step's `kind` and `weight`; the
        page's `gateQueue()` draws both, run under node in
        `test_the_strip_draws_its_meter_legend_and_queue`."""'''),
    ('''    """359 R8, 455 R21: the card's line and the band's are built by `h()`, in the words the spec
        names: the card's whole wait in its title, as `status` says it."""
        _, script = _page_parts()
        assert re.search(r"function machineWait\\(w\\) \\{", script)
        assert re.search(r"function machineLine\\(m, now\\) \\{", script)
        assert "waiting for the machine: place " in script
        for words in ("slots full", "memory pressure", "cause unknown", "`mem ${", "slots used"):
            assert words in script, words
        assert "slots in use" not in script, "the pool sentence is gone"
        body = re.search(r"function machineWait\\(w\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert "h(" in body and "innerHTML" not in body and 'icon("hourglass"' in body
        card = re.search(r"function card\\(c\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert "machineWait(c.machine_wait)" in card, "the card draws its wait"
        render''',
    '''    """359 R8, 455 R21: `render()` gives the strip the pool. The card's line and the band's are
        run under node: the card drawing its wait in `test_a_cards_lines_come_from_its_own_fields`,
        the wait's words in `test_a_machine_wait_is_one_line`, the band's in
        `test_the_strip_draws_its_meter_legend_and_queue`."""
        _, script = _page_parts()
        render'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:60]
        s = s.replace(a, b, 1)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    grep -n "def test_the_machine_lines_are_built_as_text" -A9 tests/test_board.py
Exit: 0
Output:
    5158:def test_the_machine_lines_are_built_as_text() -> None:
    5159-    """359 R8, 455 R21: `render()` gives the strip the pool. The card's line and the band's are
    5160-    run under node: the card drawing its wait in `test_a_cards_lines_come_from_its_own_fields`,
    5161-    the wait's words in `test_a_machine_wait_is_one_line`, the band's in
    5162-    `test_the_strip_draws_its_meter_legend_and_queue`."""
    5163-    _, script = _page_parts()
    5164-    render = re.search(r"function render\(st\) \{(.*?)\n\}", script, re.S).group(1)
    5165-    assert "gateQueue(st.gate_queue, st.machine, st.at)" in render, "the strip is given the pool"
    5166-
    5167-

### Call 80

Command:
    python3 - <<'EOF'
    p = "tests/test_board.py"
    s = open(p, encoding="utf-8").read()
    reps = [
    ('''    assert not (repo / ".git" / "sdlc-factory-supervisor.lock").exists()
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        band = page.split("function instructionsBand", 1)[1].split("\\n}\\n", 1)[0]
        assert "h(" in band and "innerHTML" not in band
        ledger.unlink()''',
    '''    assert not (repo / ".git" / "sdlc-factory-supervisor.lock").exists()
        ledger.unlink()'''),
    ('''    does, and leaves out one the person closed and one its change's landing closed; the page
        builds the band with `h()`, and the ledger is never written."""''',
    '''    does, and leaves out one the person closed and one its change's landing closed, and the
        ledger is never written. The page's band is run under node in
        `test_the_focus_panel_shows_a_row_a_line`."""'''),
    ('''    assert ledger.read_bytes() == before
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        band = page.split("function instructionsBand", 1)[1].split("\\n}\\n", 1)[0]
        assert "h(" in band and "innerHTML" not in band
        assert "i.rank" in band and "i.check" in band and "i.names.length" in band, band
        assert ".instruction-words" in page and "white-space: pre-line" in page''',
    '''    assert ledger.read_bytes() == before
        # The band's rank, check and names are run under node in
        # `test_the_focus_panel_shows_a_row_a_line`; the words keep their line breaks by CSS alone.
        css, _ = _page_parts()
        assert re.search(r"\\.instruction-words \\{[^}]*white-space: pre-line", css)'''),
    ('''    shows a ranked line's rank and leaves out each part a line lacks, every node by `h()`."""''',
    '''    shows a ranked line's rank and leaves out each part a line lacks."""'''),
    ('''    assert all(c["change"] != "290-open-two" for c in st["changes"])
        _, script = _page_parts()
        card = re.search(r"function deployCard\\(d\\) \\{(.*?)\\n\\}", script, re.S)
        assert card, "the deploy card's builder"
        assert "h(" in card.group(1) and "innerHTML" not in card.group(1)
        # 455 R10: first in the attention band's one gallery.
        assert "st.deploys" in script and "[...yourDeploys.map(deployCard)," in script''',
    '''    assert all(c["change"] != "290-open-two" for c in st["changes"])'''),
    ('''    it; the page builds a card for each under Needs you with `h()`, apart from the change cards,
        so no deploy enters `column()` or `needs_of()`."""''',
    '''    it, apart from the change cards, so no deploy enters `column()` or `needs_of()`. The page's
        card for each is run under node in `test_a_running_deploy_card_is_in_landing`."""'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:70]
        s = s.replace(a, b, 1)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    grep -n "instruction-words" scripts/board.html | head -3
Exit: 0
Output:
    175:.instruction-words { white-space: pre-line; color: var(--ink); }
    1503:        h("div", { class: "instruction-words" }, i.words),
    1508:        i.check ? h("div", { class: "instruction-words" }, `how to check: ${i.check}`) : null))));

### Call 81

Command:
    grep -n "def test_the_state_and_page_carry_each_open_deploy" -A4 tests/test_board.py; uv run --group dev pytest -q tests/test_board.py -k "gate_queue or strip_names_each_kind or machine_lines or open_instructions or ranked_instructions or open_deploy or meter_legend or focus_panel" 2>&1 | grep -E "^E  |passed|failed|^FAILED|Error" | head -20
Exit: 0
Output:
    5307:def test_the_state_and_page_carry_each_open_deploy(repo: Path) -> None:
    5308-    """448 R11: `state()`'s `deploys` is `status`'s, read from the deploy record without writing
    5309-    it, apart from the change cards, so no deploy enters `column()` or `needs_of()`. The page's
    5310-    card for each is run under node in `test_a_running_deploy_card_is_in_landing`."""
    5311-    assert board.state(repo)["deploys"] == []
    8 passed, 630 deselected in 2.97s

### Call 82

Command:
    sed -n 1330,1436p scripts/board.html
Exit: 0
Output:
        : mem !== null && (cpu === null || mem >= cpu) ? "mem" : "cpu";
      const high = binds === "mem" ? mem : cpu;
      const slots = Number.isInteger(m.slots) && m.slots >= 0 ? m.slots : 0;
      return h("div", { class: "m-part" },
        h("div", { class: "m-gauge", style: `--slots: ${slots}` },
          h("div", { class: "m-headline" }, h("h2", { class: "m-head" }, "Machine"),
            h("span", { class: "m-figs" }, cpuSpan, cpuSpan ? " · " : null, memSpan)),
          h("div", { class: "meter", role: "img", "aria-label": `${m.used} of ${m.slots} slots used`,
            title: by ? `slots by measured fit ${by.fit}, by fixed weight ${by.weight}` : null }, cells),
          binds ? h("div", { class: "machine-bar", "aria-hidden": "true",
            title: `${binds === "mem" ? "memory" : "cpu"} binds at ${ratio(high)}: ${MACHINE_BAR_SAYS}` },
            h("div", { class: `fill ${binds}`, style: `width: ${Math.round(Math.min(high, 1) * 100)}%` })) : null),
        culpritSpan,
        kinds.length ? h("ul", { class: "legend", "aria-label": "slots by kind" },
          kinds.map(([k, n]) => h("li", { class: `k-${k}` }, `${k} ${n}`))) : null);
    }

    // A change's number from its folder name (455 R6): its leading digits, for display alone, never
    // to match a change by.
    function changeNumber(name) {

### Call 83

Command:
    python3 - <<'EOF'
    p = "tests/test_board.py"
    s = open(p, encoding="utf-8").read()
    reps = [
    # 43
    ('''    style, with no ratio and no bar, their hovers kept."""
        _, script = _page_parts()
        bound = re.search(r"^const MACHINE_STALE_SECONDS = (\\d+);", script, re.M)
        assert bound, "a named staleness bound"
        bound = int(bound.group(1))
        loaded = {**MACHINE, "reading": {**MACHINE["reading"], "load": 11.66, "cores": 10,
                                         "pressure": True, **MEM}}  # fmt: skip
        got = _run_cards(
            "input.ages.map(a => machineLine(input.m, input.at + a))",
            {"m": loaded, "at": READ_AT, "ages": [bound, bound + 1, 7200]},
        )''',
    '''    style, with no ratio and no bar, their hovers kept."""
        loaded = {**MACHINE, "reading": {**MACHINE["reading"], "load": 11.66, "cores": 10,
                                         "pressure": True, **MEM}}  # fmt: skip
        bound, got = _run_cards(
            "[MACHINE_STALE_SECONDS, [MACHINE_STALE_SECONDS, MACHINE_STALE_SECONDS + 1, 7200]"
            ".map((a) => machineLine(input.m, input.at + a))]",
            {"m": loaded, "at": READ_AT},
        )
        assert isinstance(bound, int) and bound > 0, "a named staleness bound"'''),
    # 44
    ('''    ], classes
        _, script = _page_parts()
        assert "mem ok" not in script and '"pressure" : "ok"' not in script
        css = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        assert re.search(r"\\.m-mem\\.critical \\{[^}]*var\\(--stop\\)", css)''',
    '''    ], classes
        css = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        assert re.search(r"\\.m-mem\\.critical \\{[^}]*var\\(--stop\\)", css)'''),
    # 52
    ('''            for word in ("Your steps", "Fix the deploy", "by hand"):
                    assert word not in text, (word, d["change"])
        css, script = _page_parts()
        for gone in ("OWED_HINT", "DEPLOY_WORDS", "owed-hint", "deploy-steps"):
            assert gone not in script and gone not in css, gone''',
    '''            for word in ("Your steps", "Fix the deploy", "by hand"):
                    assert word not in text, (word, d["change"])'''),
    # 55
    ('''    assert all("READY" not in _text(t) and "ESCALATE" not in _text(t) for t in got)
        _, script = _page_parts()
        assert "decisionWord" not in script''',
    '''    assert all("READY" not in _text(t) and "ESCALATE" not in _text(t) for t in got)'''),
    # 57
    ('''    cards = _waiting_cards()
        got = _run_cards("input.map(card)", [*cards, CARD])
        for card, tree in zip(cards, got, strict=False):''',
    '''    cards = _waiting_cards()
        names = ["flag", "flag-check", "wrench", "stop", "check", "arrow-straight", "arrow-detour",
                 "github"]  # fmt: skip
        got, shapes = _run_cards(
            "[input.cards.map(card), input.names.map((n) => (ICONS[n] || []).length)]",
            {"cards": [*cards, CARD], "names": names},
        )
        for card, tree in zip(cards, got, strict=False):'''),
    ('''    assert not [n for n in _nodes(got[-1]) if "data-yours" in n["attrs"]], "no row, none drawn"
        _, script = _page_parts()
        for name in ("flag", "flag-check", "wrench", "stop", "check", "arrow-straight",
                     "arrow-detour", "github"):  # fmt: skip
            assert re.search(rf'^  "?{re.escape(name)}"?: \\[\\[', script, re.M), name''',
    '''    assert not [n for n in _nodes(got[-1]) if "data-yours" in n["attrs"]], "no row, none drawn"
        assert all(shapes), dict(zip(names, shapes, strict=True))'''),
    # 58
    ('''    assert not any(_culprits(t) for t in none), "a span with no pressure or no culprit"
        body = re.search(r"function machineLine\\(m, now\\) \\{(.*?)\\n\\}", _page_parts()[1], re.S)
        assert '"m-culprit' in body.group(1) and "innerHTML" not in body.group(1)
        css''',
    '''    assert not any(_culprits(t) for t in none), "a span with no pressure or no culprit"
        css'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:80]
        s = s.replace(a, b, 1)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    grep -n "def test_a_card_draws_its_action_row" -B1 -A6 tests/test_board.py; grep -n "def test_no_card_shows_the_decision_pill" -A4 tests/test_board.py
Exit: 0
Output:
    7041-@needs_node
    7042:def test_a_card_draws_its_action_row() -> None:
    7043-    """457 R8: `card()` draws `c.yours` as one row right under the title, outside the body a
    7044-    collapsed card hides: the state's icon, labelled, one words span, the path badge labelled
    7045-    `happy path` or `detour`; its class the card's column, its title the hover, `data-yours` the
    7046-    change; a card with no row draws none."""
    7047-    cards = _waiting_cards()
    7048-    names = ["flag", "flag-check", "wrench", "stop", "check", "arrow-straight", "arrow-detour",
    6617:def test_no_card_shows_the_decision_pill() -> None:
    6618-    """455 R22, 457 R9, R13: a READY or ESCALATE card at `test` shows no decision badge, and
    6619-    neither does the drawer's head: `decisionWord()` is gone from the page."""
    6620-    cards = [
    6621-        {**CARD, "stage": "test", "column": "ready", "decision": "READY"},

### Call 84

Command:
    sed -n 6616,6632p tests/test_board.py
Exit: 0
Output:
    @needs_node
    def test_no_card_shows_the_decision_pill() -> None:
        """455 R22, 457 R9, R13: a READY or ESCALATE card at `test` shows no decision badge, and
        neither does the drawer's head: `decisionWord()` is gone from the page."""
        cards = [
            {**CARD, "stage": "test", "column": "ready", "decision": "READY"},
            {**CARD, "stage": "test", "column": "needs-you", "decision": "ESCALATE"},
        ]
        got = _run_cards("input.map(card)", cards)
        badges = [_text(n) for t in got for n in _nodes(t, "span")
                  if n["attrs"].get("class", "").startswith("badge")]  # fmt: skip
        assert badges == ["factory", "factory"], badges
        assert all("READY" not in _text(t) and "ESCALATE" not in _text(t) for t in got)


    SEED_ROWS = [
        {"id": "2026-11-02-1", "kind": "bug", "severity": "high", "title": "Drafts lose their title",

### Call 85

Command:
    uv run --group dev pytest -q tests/test_board.py -k "reading_age or cpu_and_memory or stopped_deploy_drawer or decision_pill or draws_its_action_row or names_the_culprit" 2>&1 | grep -E "^E  |passed|failed|^FAILED|Error" | head -20
Exit: 0
Output:
    6 passed, 632 deselected in 1.59s

### Call 86

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py 2>&1 | tail -3; uv run --group dev ruff check tests/test_board.py tests/test_factory_seed.py tests/test_factory_docs.py plugins/factory/scripts/factory.py; uv run --group dev ruff format --check tests/test_board.py tests/test_factory_seed.py tests/test_factory_docs.py plugins/factory/scripts/factory.py
Exit: 1
Output:
    308 |     monkeypatch.setattr(
    309 |         factory, "_claude", lambda argv, cwd: calls.append(argv) or (0, ["VERDICT: PASS"], None, None)
        |                                                                                                     ^^
    310 |     )
    311 |     _run(capsys, factory.cmd_agent, root, "008", task, role, None)
        |

    Found 3 errors.
    unformatted: File would be reformatted
       --> tests/test_factory_docs.py:309:17
        |
    308 |     monkeypatch.setattr(
        -         factory, "_claude", lambda argv, cwd: calls.append(argv) or (0, ["VERDICT: PASS"], None, None)
    309 +         factory,
    310 +         "_claude",
    311 +         lambda argv, cwd: calls.append(argv) or (0, ["VERDICT: PASS"], None, None),
    312 |     )
        |

    1 file would be reformatted, 3 files already formatted

### Call 87

Command:
    python3 - <<'EOF'
    p = "tests/test_board.py"
    s = open(p, encoding="utf-8").read()
    a = '''               "risk": {"spent": 0, "limit": 30}, "wave": 2,
                   "counts": {"opened": 4, "built": 2, "landed": 1, "parked": 1}, "calls": 3}  # fmt: skip
        states = [None, running,
                  {"running": False, "ended": {"at": "t", "reason": "budget spent"},
                   "summary": ".sdlc/reports/autopilot/summary.md"},
                  {"running": False, "interrupted": True}, {"problem": "its state won't read"}]  # fmt: skip'''
    b = '''               "risk": {"spent": 0, "limit": 30}, "wave": 2, "calls": 3,
                   "counts": {"opened": 4, "built": 2, "landed": 1, "parked": 1}}  # fmt: skip
        states = [None, running,
                  {"running": False, "ended": {"at": "t", "reason": "budget spent"},
                   "summary": ".sdlc/reports/autopilot/summary.md"},
                  {"running": False, "interrupted": True},
                  {"problem": "its state won't read"}]  # fmt: skip'''
    assert s.count(a) == 1
    s = s.replace(a, b, 1)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    p = "tests/test_factory_docs.py"
    s = open(p, encoding="utf-8").read()
    a = '''    calls = []
        monkeypatch.setattr(
            factory, "_claude", lambda argv, cwd: calls.append(argv) or (0, ["VERDICT: PASS"], None, None)
        )'''
    b = '''    calls = []
        reply = (0, ["VERDICT: PASS"], None, None)
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: calls.append(argv) or reply)'''
    assert s.count(a) == 1
    s = s.replace(a, b, 1)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    uv run --group dev ruff check tests/test_board.py tests/test_factory_seed.py tests/test_factory_docs.py plugins/factory/scripts/factory.py && uv run --group dev ruff format --check tests/test_board.py tests/test_factory_seed.py tests/test_factory_docs.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    All checks passed!
    4 files already formatted
    [This command modified 2 files you've previously read: tests/test_board.py, tests/test_factory_docs.py. Call Read before editing.]

### Call 88

Command:
    sed -n '/\[tool.pytest/,/^\[/p' pyproject.toml | head -20
Exit: 0
Output:
    [tool.pytest.ini_options]
    testpaths = ["tests"]
    # The Windows CI job runs only these: a test that must pass there too is marked, so the job's
    # reach is written down rather than implied.
    markers = [
      "portable: must pass on Windows too; the Windows CI job runs only these",
      "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed",
      "real_memory: reads this machine's memory, which every other test stands in for (conftest.py)",
      "real_cpu: reads this machine's CPU, which every other test turns off (conftest.py)",
      "real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",
    ]

### Call 89

Command:
    python3 /tmp/b514_mutate.py
Exit: 1
Output:
         > assert summaries == ["S1 #1 Build the newer milestones", "S2 land 008 alone first"], summaries
    RED  test_the_state_and_page_carry_each_open_deploy | test_a_running_deploy_card_is_in_landing | deployCard: ``card deploy ${d.running ? "landing" : "needs-you"}`` → `"card deploy needs-you"`
         > assert got["attrs"]["class"] == f"card deploy {column}", got["attrs"]
    RED  test_the_strip_says_its_reading_age_and_stale_past_the_bound | test_the_strip_says_its_reading_age_and_stale_past_the_bound | machineLine: `const stale = age > MACHINE_STALE_SECONDS;` → `const stale = age >= MACHINE_STALE_SECONDS;`
         > assert [_headline(t) for t in got] == [
    RED  test_the_strip_reads_cpu_and_memory_alike | test_the_strip_reads_cpu_and_memory_alike | machineLine: `: r && r.mem_critical === true ? "m-mem critical"` deleted
         > assert classes == [
    RED  test_a_stopped_deploy_drawer_shows_its_lines_and_the_way_on | test_a_stopped_deploy_drawer_shows_its_lines_and_the_way_on | deployView: `if (d.train) out.push(copyable("/sdlc-factory:land"));` deleted
         > assert _copies(trained) == ["sdlc.py deployed 291", "/sdlc-factory:land"]
    RED  test_no_card_shows_the_decision_pill | test_no_card_shows_the_decision_pill | card: `h("span", { class: `badge ${c.mode}` }, factory ? "factory" : "by hand"),` → `h("span", { class: `badge ${c.mode}` }, c.decision || (factory ? "factor
         > assert badges == ["factory", "factory"], badges
    RED  test_a_card_draws_its_action_row | test_a_card_draws_its_action_row | ICONS: the `  wrench: [["path", { d: "M10.5 1.5a3.5 …` line deleted
         > assert all(shapes), dict(zip(names, shapes, strict=True))
    RED  test_machine_line_names_the_culprit | test_machine_line_names_the_culprit | machineLine: `{ class: stale ? "m-culprit stale" : "m-culprit" }` → `{ class: "m-culprit" }`
         > assert [_culprits(t)[0]["attrs"]["class"] for t in (fresh, stale)] == [
    RED  test_rounds_are_labelled_b_and_landings_l | test_a_cards_rounds_are_one_block_of_rows | roundRows: `pastRow(r, `B${r.round}`` → `pastRow(r, `R${r.round}``
         > assert rows[0] == [
    RED  test_rounds_are_labelled_b_and_landings_l | test_the_drawer_shows_a_rounds_table | roundsTable: `map((r) => [`B${r.round}`, r])` → `map((r) => [`R${r.round}`, r])`
         > assert rows == [["round", "gate", "code", "test", "arbiter"],
    34 of 35 red on their assertion; page unchanged

### Call 90

Command:
    uv run --group dev ruff check tests/test_board.py && uv run --group dev ruff format --check tests/test_board.py && python3 /tmp/b514_mutate.py 2>&1 | grep -E "^MISS|machine_lines|red on" 
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    RED  test_the_machine_lines_are_built_as_text | test_a_cards_lines_come_from_its_own_fields | card: `machineWait(c.machine_wait),` deleted
    35 of 35 red on their assertion; page unchanged
    [This command modified 1 file you've previously read: scripts/board.html. Call Read before editing.]

### Call 91

Command:
    ls templates/ | head -30; cat templates/notes.md 2>/dev/null | head -20
Exit: 0
Output:
    changelog.md
    checks.md
    direction.md
    findings.md
    inbox.md
    intent.md
    issue.md
    notes.md
    plan.md
    retro.md
    spec.md
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 92

Command:
    uv run --quiet --script scripts/sdlc.py accept 514 2>&1 | tail -30
Exit: 0
Output:
          "passed": false,
          "seconds": 0.2,
          "left": [],
          "output": "test_the_strip_reads_cpu_and_memory_alike: test_the_strip_reads_cpu_and_memory_alike runs neither harness"
        },
        {
          "name": "The board's page is unchanged",
          "command": "git diff --quiet \"$SDLC_BASE\" -- scripts/board.html",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": false,
      "base": "aab61523a9867ee139726d9a36cf616879f76683",
      "problems": [],
      "warnings": []
    }

### Call 93

Command:
    python3 - <<'EOF'
    p = ".sdlc/work/514-tests-502-left/checks.md"
    s = open(p, encoding="utf-8").read()
    reps = [
    ('''def tests(src):
        lines, out = src.splitlines(), {}
        for n in ast.parse(src).body:
            if isinstance(n, ast.FunctionDef) and n.name.startswith("test_"):
                body = "\\n".join(lines[n.lineno - 1 : n.end_lineno])
                out[n.name] = (body, [ast.unparse(d) for d in n.decorator_list])
        return out
    ''',
    '''def tests(src, helpers=False):
        lines, out = src.splitlines(), {}
        for n in ast.parse(src).body:
            if isinstance(n, ast.FunctionDef) and n.name.startswith("test_") != helpers:
                body = "\\n".join(lines[n.lineno - 1 : n.end_lineno])
                out[n.name] = (body, [ast.unparse(d) for d in n.decorator_list])
        return out
    '''),
    ('''new = tests(Path("tests/test_board.py").read_text(encoding="utf-8"))
    ''',
    '''src = Path("tests/test_board.py").read_text(encoding="utf-8")
    new = tests(src)
    # The harness, and the file's helpers that call it (`_strips()` runs `_run_cards()`).
    HARNESS = ["_run_cards(", "_render_markdown("]
    HARNESS += [f"{k}(" for k, (b, _) in tests(src, helpers=True).items()
                if k not in ("_run_cards", "_render_markdown") and any(h in b for h in HARNESS)]
    '''),
    ('''            if "_run_cards(" not in rbody and "_render_markdown(" not in rbody:''',
    '''            if not any(h in rbody for h in HARNESS):'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:50]
        s = s.replace(a, b, 1)
    s = s.replace('''A `rewritten` row needs a `mutation:` holding `→`, and the test that runs
    it (its `in:`, or itself) must call `_run_cards(` or `_render_markdown(` and be marked
    `needs_node`.''', '''A `rewritten` row needs a `mutation:` holding `→`, and the test that runs
    it (its `in:`, or itself) must call `_run_cards(` or `_render_markdown(`, or a helper of the
    file's that calls one, and be marked `needs_node`.''')
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 514 2>&1 | grep -E '"(exit|passed|output)"'
Exit: 0
Output:
          "exit": 0,
          "passed": true,
          "output": "58 rows, every one decided"
          "exit": 0,
          "passed": true,
          "output": ""
      "passed": true,

### Call 94

Command:
    uv run --quiet --script scripts/sdlc.py accept 514 2>&1 | grep -E '"(output)"'
Exit: 0
Output:
          "output": "test_the_subtitle_names_no_base_branch: verdict 'kept'"
          "output": ""

### Call 95

Command:
    uv run --quiet --script scripts/sdlc.py accept 514 2>&1 | grep -E '"(output)"'
Exit: 0
Output:
          "output": "test_the_subtitle_names_no_base_branch: no longer portable, and not node only"
          "output": ""

### Call 96

Command:
    git grep -n "test_rounds_are_labelled_b_and_landings_l\|seed_preview" -- . ':!tests/test_factory_seed.py' ':!plugins/factory/scripts/factory.py' ':!.sdlc/work/514-tests-502-left'; echo "---"; git grep -n "needs_node" -- docs README.md plugins/factory/README.md AGENTS.md | head
Exit: 0
Output:
    .sdlc/work/inbox.md:44:Left undone by 502-tests-that-can-fail, carried forward when it landed: `seed_preview()` calls `build_preview(start, check)` without `sensitive`, so a seed's preview never names the docs-only round its question names
    tests/test_factory_depth.py:595:    shown = factory.seed_preview("---\nid: NNN\n---\n\n## Problem\n\nx\n", None, seed, None)
    tests/test_holding.py:432:    seed = factory.seed_preview(draft, None, _seed_start(1), None, waits=WAITS)
    tests/test_holding.py:1022:    preview = factory.seed_preview(draft, None, _seed_start(1), None, waits=[wait])
    ---

### Call 97

Command:
    git grep -n "entries.md" -- docs/REFERENCE.md | head -8; git grep -n "idea:.*retire\|retires.*idea:" -- docs/REFERENCE.md | head -5
Exit: 0
Output:
    docs/REFERENCE.md:657:- **`close`**, the same at ship's bar, and each entry the change's `entries.md` holds, only before
    docs/REFERENCE.md:799:<reason>` line) is held in the change's own `.sdlc/work/NNN-slug/entries.md`, committed with it, and
    docs/REFERENCE.md:808:uncommitted edits, and `/sdlc:drop` while `entries.md` holds an entry, which a drop would never
    docs/REFERENCE.md:840:`entries.md`), which its change retires at ship. An entry an open change builds or fixes (its
    docs/REFERENCE.md:920:register and every change's `entries.md`, and every commit that ever held either, so an id is never
    docs/REFERENCE.md:1060:<path>[, <path>…]: <title>`, which the landing holds in the change's `entries.md` for close to
    docs/REFERENCE.md:2586:  its yes holds it in the change's `entries.md`, once for the change and its `D<n>`, a bug with
    docs/REFERENCE.md:841:`idea:` or `fixes:` line) is never retired this way.

### Call 98

Command:
    sed -n 795,812p docs/REFERENCE.md; sed -n 836,845p docs/REFERENCE.md
Exit: 0
Output:
    session has written in the main checkout and not yet committed never lands in a `Close` commit: it
    stays uncommitted, close's edits beside it, for that session's `inbox-commit` (or, where close's
    edits can't be made beside it, left as it was, which close's report says under `register_left`).
    Close checks the file before it merges, and refuses one it can't read or a held id the register
    holds with other text; a rerun files nothing twice. `ship` refuses while the register has
    uncommitted edits, and `/sdlc:drop` while `entries.md` holds an entry, which a drop would never
    file. Every entry there is a seed, and its tag is its kind: `[idea]`, `[bug]` or `[nit]` (the
    process doc's "Seeds, and the changes they become" says what each is, and the change types they grow
    into). Any other tag reads as an idea, and `[seed]`, what ideas were tagged before they had their
    own, does so for good. It was `.sdlc/work/ideas.md` before 1.2.0; since 1.4.0 that file, and a host
    names into the main checkout's register, which must be clean and on the base branch, so it never
    waits on the change's branch, and the worktree gets it when it next comes up to date. `/sdlc:idea`
    also retires a nit, as `duplicate`, `stale` or `wontfix`, written as a `Reason <id>:` line, but
    never one an open change takes in (by id on its `Nits taken in:` line, or on a `Retire` line of its
    `entries.md`), which its change retires at ship. An entry an open change builds or fixes (its
    `idea:` or `fixes:` line) is never retired this way.
    `sdlc.py bugs` lists them (`--touching <path>…` to narrow), and `--introduced <path>…` names the
    closed change that last touched each path, a candidate for `Introduced by:` and never written
    without a person's word. `vet` reports a bug with no id, a severity outside the words, or an
    `Introduced by:` that names no change, and `status` prints a `■ Bugs` line. A change that fixes one

### Call 99

Command:
    uv run --group dev ruff check tests/test_board.py tests/test_factory_seed.py tests/test_factory_docs.py plugins/factory/scripts/factory.py && uv run --group dev ruff format --check tests/test_board.py tests/test_factory_seed.py tests/test_factory_docs.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    All checks passed!
    4 files already formatted

### Call 100

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py tests/test_factory_seed.py tests/test_factory_docs.py tests/test_factory_depth.py tests/test_holding.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  7%]
    ......sss.........ss..................................s.sssssssss..s.... [ 15%]
    ...................s......................................ss.........ss. [ 23%]
    ....s.........ss..............ss......sssssssss..s................sssss. [ 30%]
    ss..s......sss..s.....sss..s....sss..s...sss..s..sss..s..ss..s..s....... [ 38%]
    ........................................................................ [ 46%]
    ........................................................................ [ 53%]
    ........................................................................ [ 61%]
    ........................................................................ [ 69%]
    ........................................................................ [ 76%]
    ........................................................................ [ 84%]
    ........................................................................ [ 92%]
    ........................................................................ [ 99%]
    ...                                                                      [100%]
    871 passed, 68 skipped in 341.77s (0:05:41)

### Call 101

Command:
    python3 /tmp/b514_mutate.py
Exit: 0
Output:
         > assert summaries == ["S1 #1 Build the newer milestones", "S2 land 008 alone first"], summaries
    RED  test_the_state_and_page_carry_each_open_deploy | test_a_running_deploy_card_is_in_landing | deployCard: ``card deploy ${d.running ? "landing" : "needs-you"}`` → `"card deploy needs-you"`
         > assert got["attrs"]["class"] == f"card deploy {column}", got["attrs"]
    RED  test_the_strip_says_its_reading_age_and_stale_past_the_bound | test_the_strip_says_its_reading_age_and_stale_past_the_bound | machineLine: `const stale = age > MACHINE_STALE_SECONDS;` → `const stale = age >= MACHINE_STALE_SECONDS;`
         > assert [_headline(t) for t in got] == [
    RED  test_the_strip_reads_cpu_and_memory_alike | test_the_strip_reads_cpu_and_memory_alike | machineLine: `: r && r.mem_critical === true ? "m-mem critical"` deleted
         > assert classes == [
    RED  test_a_stopped_deploy_drawer_shows_its_lines_and_the_way_on | test_a_stopped_deploy_drawer_shows_its_lines_and_the_way_on | deployView: `if (d.train) out.push(copyable("/sdlc-factory:land"));` deleted
         > assert _copies(trained) == ["sdlc.py deployed 291", "/sdlc-factory:land"]
    RED  test_no_card_shows_the_decision_pill | test_no_card_shows_the_decision_pill | card: `h("span", { class: `badge ${c.mode}` }, factory ? "factory" : "by hand"),` → `h("span", { class: `badge ${c.mode}` }, c.decision || (factory ? "factor
         > assert badges == ["factory", "factory"], badges
    RED  test_a_card_draws_its_action_row | test_a_card_draws_its_action_row | ICONS: the `  wrench: [["path", { d: "M10.5 1.5a3.5 …` line deleted
         > assert all(shapes), dict(zip(names, shapes, strict=True))
    RED  test_machine_line_names_the_culprit | test_machine_line_names_the_culprit | machineLine: `{ class: stale ? "m-culprit stale" : "m-culprit" }` → `{ class: "m-culprit" }`
         > assert [_culprits(t)[0]["attrs"]["class"] for t in (fresh, stale)] == [
    RED  test_rounds_are_labelled_b_and_landings_l | test_a_cards_rounds_are_one_block_of_rows | roundRows: `pastRow(r, `B${r.round}`` → `pastRow(r, `R${r.round}``
         > assert rows[0] == [
    RED  test_rounds_are_labelled_b_and_landings_l | test_the_drawer_shows_a_rounds_table | roundsTable: `map((r) => [`B${r.round}`, r])` → `map((r) => [`R${r.round}`, r])`
         > assert rows == [["round", "gate", "code", "test", "arbiter"],
    35 of 35 red on their assertion; page unchanged

### Call 102

Command:
    uv run --quiet --script scripts/sdlc.py accept 514
Exit: 0
Output:
          "passed": true,
          "seconds": 0.2,
          "left": [],
          "output": "58 rows, every one decided"
        },
        {
          "name": "The board's page is unchanged",
          "command": "git diff --quiet \"$SDLC_BASE\" -- scripts/board.html",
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

### Call 103

Command:
    git status --short && git diff --stat && git diff --quiet HEAD -- scripts/board.html && echo "board.html unchanged"
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M tests/test_board.py
     M tests/test_factory_docs.py
     M tests/test_factory_seed.py
    ?? .sdlc/work/514-tests-502-left/
     plugins/factory/scripts/factory.py |  21 +-
     tests/test_board.py                | 578 +++++++++++++++++++++++--------------
     tests/test_factory_docs.py         |  45 +++
     tests/test_factory_seed.py         |  34 +++
     4 files changed, 447 insertions(+), 231 deletions(-)
    board.html unchanged

