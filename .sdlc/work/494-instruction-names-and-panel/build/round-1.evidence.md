# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1f54a627-6637-4dc1-93ce-8577b2b8a778
Task: build

### Call 1

Command:
    ls .sdlc/work/494-instruction-names-and-panel && cat .sdlc/work/494-instruction-names-and-panel/*.md && git log --oneline -3 && git status --short
Exit: 0
Output:
    ## Approach

    Add an `INSTRUCTION_NAME_FILE` (`.sdlc/reports/instruction-name.md`) beside the check file.
    `cmd_instruct()` and `cmd_instruct_set()` read it as they read the check, store it as `name` on the
    row, and remove the file once read. `instruction_state()` folds a `set` row's `name` like its
    `check`. Move core's pinned copies in `scripts/factory_records.py` in the same edit, so the pin
    test passes, then give `sdlc.py`'s `instructions()` the `name` field.

    On the board, replace the instructions' part of `instructionsBand()` with a panel element of its
    own, in a colour set apart from the queue strip and using the page's existing colour variables. Each
    line is a `details` row whose summary is id, rank and name (or words), and whose body holds the
    words, names and check. Lead `status`'s text lines with the name.

    Rename **Focus** to **Focus priorities** in `orienting.md`, examples included, and add the name to
    the build skill's *Words about the queue* steps. Then update the factory README and REFERENCE
    wherever they describe `instruct`'s files or the board's instructions.
    6a4a0745 File 2026-12-20-33
    3fed7f5f Close 492-builder-proves-tests-and-docs
    e23afb0a The builder proves each new requirement's test can fail, and checks the lists its docs restate, before it hands back
    ?? .sdlc/work/494-instruction-names-and-panel/

### Call 2

Command:
    ls .sdlc/work/494-instruction-names-and-panel/runs; grep -n "INSTRUCTION_\|def cmd_instruct\|def read_instructions\|def instruction_state\|SUPERVISOR_LEDGER" plugins/factory/scripts/factory.py | head -60
Exit: 75
Output:
    494-instruction-names-and-panel: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 3

Command:
    grep -n "instruction\|INSTRUCTION" scripts/factory_records.py scripts/sdlc.py tests/test_modules.py | head -80
Exit: 75
Output:
    494-instruction-names-and-panel: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 4

Command:
    grep -n "INSTRUCTION_\|def cmd_instruct\|def read_instructions\|def instruction_state\|SUPERVISOR_LEDGER" plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    8981:        return [], [f"couldn't read {SUPERVISOR_LEDGER}: {e}"]
    8991:    return lines, [f"{SUPERVISOR_LEDGER}: {p}" for p in problems]
    9019:            path = where / SUPERVISOR_LEDGER
    9047:            if isinstance(row, dict) and (m := INSTRUCTION_ID_RE.match(str(row.get("id")))):
    9063:    if INSTRUCTION_RANK_RE.match(rank):
    9090:def cmd_instruct(root: Path, names: str | None, rank: str | None) -> int:
    9091:    """Write the person's words from `INSTRUCTION_FILE`, in the main checkout, as a `line` row of
    9095:    `INSTRUCTION_CHECK_FILE` when it holds any, stored as given and never read for what they name
    9102:    shown = INSTRUCTION_FILE.as_posix()
    9103:    words, why = _instruction_text(root, INSTRUCTION_FILE)
    9115:    check, why = _instruction_text(root, INSTRUCTION_CHECK_FILE)
    9124:    _remove_read(root, INSTRUCTION_FILE, INSTRUCTION_CHECK_FILE)
    9130:def cmd_instruct_set(root: Path, ident: str, rank: str | None) -> int:
    9132:    <n>` or `--rank none`, the how-to-check words from `INSTRUCTION_CHECK_FILE`, or both, then
    9141:    check, why = _instruction_text(root, INSTRUCTION_CHECK_FILE)
    9146:        why = f"nothing to set: give --rank, or write {INSTRUCTION_CHECK_FILE.as_posix()}"
    9162:        _remove_read(root, INSTRUCTION_CHECK_FILE)
    9167:def cmd_instruct_hook(root: Path) -> int:
    9194:def cmd_instruct_close(root: Path, ident: str) -> int:
    9217:def cmd_instruct_list(root: Path) -> int:

### Call 5

Command:
    grep -n "instruction\|INSTRUCTION" scripts/factory_records.py tests/test_modules.py scripts/sdlc.py scripts/board.py | head -80
Exit: 0
Output:
    scripts/sdlc.py:4458:    """The person's open instructions about the factory's queue (434 R8), as `status` and the
    scripts/sdlc.py:4473:    rows, problems = factory_records.read_instructions(text)
    scripts/sdlc.py:4478:        for s in factory_records.instruction_state(rows, closed, open_names)
    scripts/sdlc.py:4484:def instruction_line(line: dict) -> str:
    scripts/sdlc.py:4485:    """One open instruction as `status` prints it (485 R10): its id, `#<rank>` when ranked and
    scripts/sdlc.py:14157:    # The person's open instructions about the queue (434 R8): standing notes the supervisor
    scripts/sdlc.py:14159:    if a.get("instructions") or a.get("instruction_problems"):
    scripts/sdlc.py:14160:        print(f"\n■ Your instructions: {len(a.get('instructions') or [])}")
    scripts/sdlc.py:14161:        for line in a.get("instructions") or []:
    scripts/sdlc.py:14162:            print(instruction_line(line))
    scripts/sdlc.py:14163:        for p in a.get("instruction_problems") or []:
    scripts/sdlc.py:14267:        help="Next up's ranked items, each seed's standing and the open instructions as JSON",
    scripts/sdlc.py:14286:        # And the person's open instructions about the queue (434 R8).
    scripts/sdlc.py:14288:        lines, _ = instructions(home, cfg["git"]["base"], alive)
    scripts/sdlc.py:14293:                          "outcomes": outcomes, "instructions": lines,
    scripts/sdlc.py:14424:    a["instructions"], a["instruction_problems"] = instructions(home, a["trunk"], alive)
    scripts/board.py:42:file `/file` serves. `instructions` is the person's open instructions about the queue, as `status`
    scripts/board.py:43:lists them (`sdlc.instructions()`, 434), ranked first, each with its `rank` and `check` (485):
    scripts/board.py:182:        # The person's open instructions about the queue (434 R9), as `status` reads them.
    scripts/board.py:183:        "instructions": sdlc.instructions(home, trunk, _open_names(changes))[0],

### Call 6

Command:
    sed -n 425,530p scripts/factory_records.py && sed -n 4450,4500p scripts/sdlc.py && sed -n 1810,1900p tests/test_modules.py
Exit: 0
Output:
    @pytest.mark.portable
    @pytest.mark.parametrize("text", INSTRUCTION_TEXTS)
    def test_the_instruction_readers_are_the_factorys(text) -> None:
        """434 R13: the module's reading of the supervisor ledger, and each line's state from the
        closed and open changes, are `factory.py`'s, with or without the open names."""
        records = _load("factory_records_instructions_pin", RECORDS_PY)
        factory = _load("factory_instructions_pin_theirs", FACTORY_PY)
        assert records.read_instructions(text) == factory.read_instructions(text)
        rows, _ = records.read_instructions(text)
        closed = ["290-open-two", "100-other"]
        for opened in (None, ["008-reopen-drafts"], []):
            theirs = factory.instruction_state(rows, closed, opened)
            assert records.instruction_state(rows, closed, opened) == theirs, opened
        assert {"SUPERVISOR_LEDGER", "INSTRUCTION_UNTIL_RE"} <= set(vars(records)) & set(vars(factory))


    def _comparable(value) -> bool:
        """Whether `value` is plain data, so two copies of it compare by value: no function, no
        object."""

### Call 7

Command:
    grep -n "instructionsBand\|instruction" scripts/board.html | head -40; grep -rln "instruction-check\|INSTRUCTION_CHECK_FILE\|instructionsBand\|instruction_line" tests plugins/factory/tests 2>/dev/null
Exit: 2
Output:
    163:/* The person's instructions about the queue (434). */
    166:.instruction-words { white-space: pre-line; }
    502:<div id="instructions" class="queue-strip" aria-label="Your instructions" hidden></div>
    1481:// The person's open instructions about the queue (434 R9), from `st.instructions` alone, in the
    1485:function instructionsBand(lines) {
    1487:  return h("div", { class: "queue-strip" }, h("strong", {}, `your instructions: ${lines.length}`),
    1488:    ...lines.map((i) => h("span", { class: "instruction" },
    1492:      h("span", { class: "instruction-words" }, i.words),
    1497:      i.check ? h("span", { class: "instruction-words" }, ` · how to check: ${i.check}`) : null)));
    1537:  const told = instructionsBand(st.instructions);
    1541:    $("instructions").replaceChildren(...(told ? told.childNodes : []));
    1542:    $("instructions").hidden = !told;
    tests/test_board.py
    tests/test_supervisor.py

### Call 8

Command:
    sed -n 140,175p scripts/board.html; sed -n 495,510p scripts/board.html; sed -n 1475,1550p scripts/board.html; grep -n "instruction" tests/test_board.py | head -40
Exit: 0
Output:
      // The register's count, and its view while it is open, follow every poll: the button says
      // `Seeds` and the count, and is named by the count in words (450 R5).
      const reg = st.register;
      const count = !reg ? "" : reg.problem ? "register: can't read" : plural(reg.count, "open seed");
      if ($("seeds").getAttribute("aria-label") !== count) {
        $("seeds").setAttribute("aria-label", count);
        $("seeds").replaceChildren("Seeds", h("span", { class: "n", "aria-hidden": "true" },
    5090:def test_the_state_lists_the_persons_open_instructions(repo: Path) -> None:
    5091:    """434 R9: `state()`'s `instructions` lists the supervisor ledger's open lines as `status`
    5111:    assert [(i["id"], i["stale"]) for i in st["instructions"]] == [("S1", False), ("S4", False)]
    5112:    assert st["instructions"][0]["words"] == "words S1"
    5116:    band = page.split("function instructionsBand", 1)[1].split("\n}\n", 1)[0]
    5119:    assert board.state(repo)["instructions"] == []
    5122:def test_the_state_lists_ranked_instructions_first(repo: Path) -> None:
    5123:    """485 R8, R11: `state()`'s `instructions` carries each open line's `rank` and `check`, the
    5141:    got = [(i["id"], i["rank"], i["check"]) for i in st["instructions"]]
    5146:    band = page.split("function instructionsBand", 1)[1].split("\n}\n", 1)[0]
    5149:    assert ".instruction-words" in page and "white-space: pre-line" in page
    5692:    instructions, then the board, each in the page's own markup."""
    5696:        body.index(f'id="{name}"') for name in ("autopilot", "gate-queue", "instructions", "board")

### Call 9

Command:
    sed -n 5085,5152p tests/test_board.py; sed -n 5685,5705p tests/test_board.py; grep -n "def test.*instruct\|INSTRUCTION_CHECK\|instruction-check\|instruction_line" tests/test_supervisor.py | head -50
Exit: 0
Output:
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        body = page[page.index("<body>") : page.index("<script>")]
        at = [
            body.index(f'id="{name}"') for name in ("autopilot", "gate-queue", "instructions", "board")
        ]
        assert body.index("</header>") < at[0] and at == sorted(at), at
        assert re.search(r"body\.autopilot \{[^}]*border[^}]*\}", page), "the run's border"


    # ---------------------------------------------------------------- 455: the board reads at a glance


    def _intent_with(folder: Path, line: str) -> None:
    49:    path = factory.main_checkout(root) / factory.INSTRUCTION_CHECK_FILE
    85:def test_instruct_writes_a_line_from_the_words_file(tmp_path, capsys) -> None:
    103:def test_instruct_takes_words_of_any_length_with_no_names(tmp_path, capsys) -> None:
    136:def test_instruct_keeps_its_line_when_the_words_file_cannot_be_removed(
    190:def test_instruct_refuses_and_writes_nothing(tmp_path, capsys, monkeypatch, case) -> None:
    220:def test_instruct_refuses_through_an_agents_child_env(tmp_path, capsys, monkeypatch) -> None:
    237:def test_instruct_keeps_the_how_to_check_words_as_given(tmp_path, capsys) -> None:

### Call 10

Command:
    grep -n "def _text\|def _run_js\|node\b\|def _page_fn\|def _js" tests/test_board.py | head -20; sed -n 1,140p tests/test_supervisor.py; sed -n 230,420p tests/test_supervisor.py
Exit: 0
Output:
                             "check"}, line  # fmt: skip
        assert (
            line["id"] == "S2" and line["words"] == WORDS and line["points"] == ["after:2026-12-18-3"]
        )
        assert path.read_bytes() == before and path.stat().st_mtime_ns == mtime
        assert not (factory._slot_dir(root) / factory.SUPERVISOR_LOCK).exists(), "no lock is made"


    def test_list_with_no_ledger_is_empty(tmp_path, capsys) -> None:
        root, tree = _scene(tmp_path)
        code, out = _run(capsys, factory.cmd_instruct_list, tree)
        assert code == 0 and out["instructions"] == [], out
        assert _bytes(root) is None


    # ---------------------------------------------------------------- 485 R7, R8, R9: rank and order


    def test_an_old_ledger_reads_unranked(tmp_path, capsys) -> None:
        """485 R7: lines written before 485 read with their words unchanged, `rank: null` and

### Call 11

Command:
    grep -rn "instruction_line\|Your instructions" tests/*.py | head; grep -n "Focus\|instruction" plugins/factory/prompts/orienting.md | head -40; grep -n "instruction\|Words about the queue" plugins/factory/skills/build/SKILL.md | head -30
Exit: 0
Output:
    61:5. The next seed that serves a ranked instruction, the highest rank first.
    65:An unranked instruction can change a pick at any rank (*Standing instructions*, below); it never
    124:**Focus.** The person's ranked instructions, in rank order, each with where it stands: what a
    127:next. With no ranked instruction, the part is left out.
    141:Focus
    161:### Standing instructions
    163:An instruction with no rank is a standing instruction: it is applied as written, at every pick it
    170:When the person gives an instruction, the supervisor drafts its how-to-check words from what the
    173:say where the instruction stands. They may name any command or file, outside the repo included.
    177:### Recording instructions
    179:An instruction is recorded only on the person's words, never on the supervisor's reading of what
    197:before the next update, with the open instructions the factory's hook prints after the summary
    89:ledger (*Words about the queue*, below) with `instruct --list`, and act on what they say: a hold
    90:through `hold`, never through the ledger itself. `start`'s `instructions` gives the lines naming
    97:instructions. It says how to read and judge; this skill still says what to run.
    1129:### Words about the queue
    1133:instruction, and it goes in the supervisor ledger, in the git common dir, where it outlives this
    1137:gave them and of any length, to `.sdlc/reports/instruction.md` in the main checkout. Draft
    1140:`.sdlc/reports/instruction-check.md` there; with none, write no file. Then run:
    1147:for a standing instruction, applied as written. `--names` is the change numbers and seed ids it

### Call 12

Command:
    sed -n 115,200p plugins/factory/prompts/orienting.md; sed -n 1125,1175p plugins/factory/skills/build/SKILL.md; sed -n 90,175p tests/test_status.py
Exit: 0
Output:
        at = [section.index(f"    {i}  ") for i in ("S7", "S5", "S6", "S1", "S4")]
        assert at == sorted(at), section


    def test_status_prints_rank_words_and_check(tmp_path, capsys, monkeypatch) -> None:
        """485 R10: a ranked line prints its id, `#<rank>` and the first line of its words, each
        further line indented beneath, its how-to-check words on a line of their own, and no
        `names`, `until` or pointer it lacks; an old line prints as before."""
        root = _repo(tmp_path)
        _ranked(root)
        before = _common(root)
        out = _status(root, capsys, monkeypatch)
        lines = out.split("■ Your instructions: 5", 1)[1].split("\n■ ", 1)[0].splitlines()
        at = lines.index("    S7  #1  ranked first")
        assert lines[at + 1] == "        over two lines", lines
        assert lines[at + 2] == "        how to check: count the seeds in ../other-repo/plan.md"
        assert lines[at + 3].startswith("    S5  #2  wait for 008  · names 2026-12-18-3"), lines
        assert "    S6  #2  ranked second" in lines, lines
        s1 = next(ln for ln in lines if ln.startswith("    S1  "))
        assert s1 == "    S1  land 008 alone first  · names 008  · until said  → after:2026-12-18-3"

### Call 13

Command:
    sed -n 2440,2510p tests/test_board.py; grep -n "waitingRows" tests/test_board.py | head -5
Exit: 0
Output:
        return found


    def _text(tree) -> str:
        if isinstance(tree, str):
            return tree
        if isinstance(tree, list):
            return "".join(_text(n) for n in tree)
        return _text(tree["kids"])


    needs_node = pytest.mark.skipif(
        not shutil.which("node"), reason="needs node to run the page's script"
    )

    MARKDOWN = """\
    ---
    5675:    waits = _run_cards("[waitingRows(input), waitingRows([input[2]])]", [
    5964:    rows = _run_cards("waitingRows(input)", [
    5982:    rows = _run_cards("waitingRows(input)", [

### Call 14

Command:
    grep -n "def _run_cards" -A30 tests/test_board.py; sed -n 5660,5684p tests/test_board.py; grep -n "^// ---- cards\|^// ---- end cards" scripts/board.html; which node
Exit: 0
Output:
        assert "mem stale · 2h 0m ago" in _text(strip[0]), "the strip is given the served time"
        [row] = [n for n in _nodes(strip[0], "li") if n["attrs"].get("class") == "row"]
        assert _text(row) == "1. 003 gate · memory pressure · waited 2m", _text(row)
        assert row["attrs"]["title"] == "3 slots · land · 1 change waiting on it · 003-draft-export"
        assert "Gate queue · 1" in _text(strip[0]) and "Gate queue · 0" in _text(strip[1])
        assert "no step waits for a slot" in _text(strip[1]) and strip[2] is None

        waits = _run_cards("[waitingRows(input), waitingRows([input[2]])]", [
            {**CARD, "id": "018", "waits_on": ["005"], "held": ["005"], "next": "waits on 005",
             "waited": 7500, "waited_from": "held"},
            {**CARD, "id": "019", "waits_on": ["005", "007"], "held": None, "next": "plan mode",
             "waited": None, "waited_from": None},
            {**CARD, "id": "020", "waits_on": [], "held": None},
        ])  # fmt: skip
        rows = _nodes(waits[0], "li")
        assert [_text(r) for r in rows] == ["018 waits on 005 paused · asks when they land 2h 5m",
                                            "019 waits on 005, 007 lands after"]  # fmt: skip
    729:// ---- cards: what the page builds from the state, each node by h(), none reading the page.
    1499:// ---- end cards
    <home>/.nvm/versions/node/v20.0.0/bin/node

### Call 15

Command:
    git grep -n "instruction-check\|instruction\.md\|Your instructions\|your instructions\|\*\*Focus\*\*\|Focus priorities" -- docs README.md plugins/factory/README.md scripts/board.py plugins/factory/prompts plugins/factory/skills .sdlc/*.md | grep -v "^.sdlc/work" | head -40
Exit: 0
Output:
    docs/REFERENCE.md:907:**Your instructions.** With `sdlc-factory`'s supervisor ledger holding open lines, `sdlc.py
    docs/REFERENCE.md:908:status` prints `■ Your instructions` after `■ Next up`, the ranked lines first, by rank: each
    docs/REFERENCE.md:912:*Your instructions about the queue*).
    docs/REFERENCE.md:2493:  to `.sdlc/reports/instruction.md` in the main checkout, and any how-to-check words to
    docs/REFERENCE.md:2494:  `.sdlc/reports/instruction-check.md` beside it, and `factory.py instruct [--rank <n>] [--names
    docs/REFERENCE.md:2503:  *Your instructions* (and `status --json` as `instructions`, each with `rank` and `check`), the
    plugins/factory/README.md:871:**Your instructions about the queue.** What you tell the supervisor about the queue rather than one
    plugins/factory/README.md:876:`.sdlc/reports/instruction.md` in the main checkout, and the how-to-check words it drafted from
    plugins/factory/README.md:877:what the repo has and showed you to `.sdlc/reports/instruction-check.md`; then `factory.py
    plugins/factory/README.md:887:shows them under *Your instructions*, the board in a band of its own, `start` the lines naming its
    plugins/factory/skills/build/SKILL.md:1137:gave them and of any length, to `.sdlc/reports/instruction.md` in the main checkout. Draft
    plugins/factory/skills/build/SKILL.md:1140:`.sdlc/reports/instruction-check.md` there; with none, write no file. Then run:

### Call 16

Command:
    sed -n 903,914p docs/REFERENCE.md; sed -n 2488,2510p docs/REFERENCE.md; sed -n 868,895p plugins/factory/README.md; sed -n 38,48p scripts/board.py; grep -n "Focus" tests/*.py plugins/factory/tests/*.py 2>/dev/null | head
Exit: 0
Output:
    change or seed, and `land --close`'s `released` the lines naming each change it releases. The
    ledger records and reminds, and never acts: a line that should stop a run does it through `hold`
    or `depends_on:`. `instruct`, `--set` and `--close` refuse inside an agent's own session, as `tell`
    does, and never take your words on their command line.

    **The supervisor keeps you oriented.** `plugins/factory/prompts/orienting.md` is the first prompt a
    session reads, not one `factory.py` hands an agent: the build and land skills name it, and it says
    how the supervisor reads where things stand (`status`, `sweep`, `train`, `instruct --list` and each
    `register` is the register as `status` ranks it, one `sdlc.next_up()` call reshaped and never
    ranked again (`register()`), and `seed_drafts` each seed group `/sdlc-factory:build <register id>`
    is drafting before any change exists, read from its folder under `.sdlc/reports/seeds/` by
    `factory_records.seed_drafts()`: a card the page puts in Designing, never a change, and never a
    file `/file` serves. `instructions` is the person's open instructions about the queue, as `status`
    lists them (`sdlc.instructions()`, 434), ranked first, each with its `rank` and `check` (485):
    the supervisor ledger read, never locked or written.
    `deploys` is each landed change's open deploy, as `status` lists them (`sdlc.deploys_of()`, 448,
    488): the deploy record read, never written, and each deploy's lock tried read-only, never made;
    each a card, never a change, the page puts in Landing while its close runs it and in the attention
    band otherwise.
    (eval):1: no matches found: plugins/factory/tests/*.py

### Call 17

Command:
    grep -rn '"Focus\|Focus\*\*\|\*\*Focus\|Focus\\n' tests/ | head; grep -rn "orienting" tests/*.py | head
Exit: 0
Output:
    tests/test_prompts.py:679:    assert "orienting" in factory.SESSION_PROMPTS
    tests/test_skills.py:1483:    to `prompts/orienting.md` and the open instructions; no hook before a shell call, no other
    tests/test_supervisor.py:504:    """485 R12: outside an agent's session `instruct --hook` prints the path of `orienting.md` in
    tests/test_supervisor.py:509:    prompt = (factory.PROMPTS_DIR / "orienting.md").as_posix()

### Call 18

Command:
    uv run --group dev pytest -q tests/test_supervisor.py -k "name" 2>&1 | tail -8
Exit: 0
Output:
    E       KeyError: 'name'

    tests/test_supervisor.py:313: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_supervisor.py::test_instruct_keeps_the_name_as_given - Attr...
    FAILED tests/test_supervisor.py::test_set_gives_a_line_a_new_name - Attribute...
    FAILED tests/test_supervisor.py::test_a_line_with_no_name_reads_as_before - K...
    3 failed, 5 passed, 33 deselected in 2.55s

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for p in ["plugins/factory/scripts/factory.py", "scripts/factory_records.py"]:
        f = Path(p); t = f.read_text()
        old1 = '''        ) or kind == "set" and "rank" not in row and "check" not in row or not (
                _rank_ok(row.get("rank")) and (row.get("check") is None
                                               or isinstance(row["check"], str))
            ):  # fmt: skip'''
        new1 = '''        ) or kind == "set" and not {"rank", "check", "name"} & set(row) or not (
                _rank_ok(row.get("rank"))
                and all(row.get(k) is None or isinstance(row[k], str) for k in ("check", "name"))
            ):  # fmt: skip'''
        assert t.count(old1) == 1; t = t.replace(old1, new1)
        old2 = '''nor null, or whose `check` is neither text nor null (485 R9).'''
        new2 = '''nor null, or whose `check` or `name` is neither text nor null (485 R9, 494).'''
        assert t.count(old2) == 1; t = t.replace(old2, new2)
        old3 = '''            given.update({k: row[k] for k in ("rank", "check") if k in row})'''
        new3 = '''            given.update({k: row[k] for k in ("rank", "check", "name") if k in row})'''
        assert t.count(old3) == 1; t = t.replace(old3, new3)
        old4 = '''        line |= {"rank": row.get("rank"), "check": row.get("check")} | sets.get(row["id"], {})'''
        new4 = '''        given = {k: row.get(k) for k in ("rank", "check", "name")}
            line |= given | sets.get(row["id"], {})'''
        assert t.count(old4) == 1; t = t.replace(old4, new4)
        old5 = '''    """Each `line` row with its state: `rank` and `check`, as the line gave them'''
        new5 = '''    """Each `line` row with its state: `rank`, `check` and `name` (494), as the line gave them'''
        assert t.count(old5) == 1; t = t.replace(old5, new5)
        f.write_text(t)
    EOF
    grep -n "Each \`line\` row with its state" -A3 scripts/factory_records.py
Exit: 0
Output:
    486:    """Each `line` row with its state: `rank`, `check` and `name` (494), as the line gave them and each `set`
    487-    row since changed them, in file order, the latest winning per field (a `set` row naming no
    488-    line changes nothing); `open`, `why` (`said` for a `close` row, `landed` once its
    489-    `lands:<NNN>` change is among `closed_names`, else None), `closed_at` and `stale`, an open

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for p in ["plugins/factory/scripts/factory.py", "scripts/factory_records.py"]:
        f = Path(p); t = f.read_text()
        old = '''    """Each `line` row with its state: `rank`, `check` and `name` (494), as the line gave them and each `set`
        row since changed them, in file order,'''
        new = '''    """Each `line` row with its state: `rank`, `check` and `name` (494), as the line gave them
        and each `set` row since changed them, in file order,'''
        assert t.count(old) == 1; t = t.replace(old, new); f.write_text(t)
    EOF
    uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py && uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py
Exit: 1
Output:
    440 |     `words` isn't text or whose `names` or `points` isn't a list of text (442 R13), a `set` row
    441 |     setting nothing, or a `line` or `set` row whose `rank` is neither a whole number of at least 1
    442 |     nor null, or whose `check` or `name` is neither text nor null (485 R9, 494). A copy of `factory.py`'s,
        |                                                                                                     ^^^^^^
    443 |     pinned."""
    444 |     rows, problems = [], []
        |

    E501 Line too long (109 > 100)
       --> scripts/factory_records.py:487:101
        |
    485 | ) -> list[dict]:
    486 |     """Each `line` row with its state: `rank`, `check` and `name` (494), as the line gave them
    487 |     and each `set` row since changed them, in file order, the latest winning per field (a `set` row naming no
        |                                                                                                     ^^^^^^^^^
    488 |     line changes nothing); `open`, `why` (`said` for a `close` row, `landed` once its
    489 |     `lands:<NNN>` change is among `closed_names`, else None), `closed_at` and `stale`, an open
        |

    Found 3 errors.

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    for p in ["plugins/factory/scripts/factory.py", "scripts/factory_records.py"]:
        f = Path(p); t = f.read_text()
        i = t.index('    """Each `line` row with its state:')
        j = t.index('"""', i + 8) + 3
        body = t[i+7:j-3]
        words = body.split()
        lines, cur = [], "    \"\"\""
        for w in words:
            if len(cur) + 1 + len(w) > 99 and cur.strip() not in ('"""',):
                lines.append(cur); cur = "    " + w
            else:
                cur = cur + ("" if cur.endswith('"""') else " ") + w
        lines.append(cur + '"""')
        t = t[:i] + "\n".join(lines) + t[j:]
        if "records" in p:
            old = '''    nor null, or whose `check` or `name` is neither text nor null (485 R9, 494). A copy of `factory.py`'s,
        pinned."""'''
            new = '''    nor null, or whose `check` or `name` is neither text nor null (485 R9, 494). A copy of
        `factory.py`'s, pinned."""'''
            assert old in t; t = t.replace(old, new)
        f.write_text(t)
    EOF
    sed -n 8921,8935p plugins/factory/scripts/factory.py; uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py
Exit: 0
Output:
    def instruction_state(
        rows: list[dict], closed_names: list[str], open_names: list[str] | None = None
    ) -> list[dict]:
        """Each `line` row with its state: `rank`, `check` and `name` (494), as the line gave them and
        each `set` row since changed them, in file order, the latest winning per field (a `set` row
        naming no line changes nothing); `open`, `why` (`said` for a `close` row, `landed` once its
        `lands:<NNN>` change is among `closed_names`, else None), `closed_at` and `stale`, an open
        `lands:` line whose change is neither closed nor among `open_names` (with `open_names` given).
        The ranked lines first, by rank then by the number of `S<n>`, then the unranked by `S<n>` (485
        R8). Pure: the caller reads the closed and open changes."""
        closes, sets = {}, {}
        for row in rows:
            if row["kind"] == "close":
                closes.setdefault(row["id"], row)
            elif row["kind"] == "set":
    All checks passed!

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    reps = [
    ('''INSTRUCTION_CHECK_FILE = Path(".sdlc") / "reports" / "instruction-check.md"
    ''', '''INSTRUCTION_CHECK_FILE = Path(".sdlc") / "reports" / "instruction-check.md"
    # And the short name the supervisor drafted and showed the person, one line, beside them (494).
    INSTRUCTION_NAME_FILE = Path(".sdlc") / "reports" / "instruction-name.md"
    '''),
    ('''# unread). It still carries''', '''# unread), and an optional short `name`, from `INSTRUCTION_NAME_FILE` (494), shown where the
    # words are too long to (a line with none shows its words). It still carries'''),
    ('''# `points` (empty now). A `set` row gives a line a new rank or check, the latest winning per''',
     '''# `points` (empty now). A `set` row gives a line a new rank, check or name, the latest winning per'''),
    ('''    keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check")
        lines = [
            {k: s[k] for k in keys}
            for s in instruction_state(rows, closed, _open_names(root))''',
    '''    keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check", "name")
        lines = [
            {k: s[k] for k in keys}
            for s in instruction_state(rows, closed, _open_names(root))'''),
    ('''    `INSTRUCTION_CHECK_FILE` when it holds any, stored as given and never read for what they name
        (485 R4). Then remove both files; its output gives the `id`, `words`, `rank`, `check` and
        `names`. Refused, writing nothing and leaving both files,''',
    '''    `INSTRUCTION_CHECK_FILE` when it holds any, stored as given and never read for what they name
        (485 R4), and the short name from `INSTRUCTION_NAME_FILE` the same way (494). Then remove the
        files; its output gives the `id`, `words`, `rank`, `check`, `name` and `names`. Refused,
        writing nothing and leaving the files,'''),
    ('''    check, why = _instruction_text(root, INSTRUCTION_CHECK_FILE)
        if why:
            return emit({"refusals": [why]}, 1)
        row = {"by": "person", "words": words, "names": named, "until": None, "points": [],
               "rank": ranked, "check": check or None}  # fmt: skip''',
    '''    check, why = _instruction_text(root, INSTRUCTION_CHECK_FILE)
        name, why = (None, why) if why else _instruction_text(root, INSTRUCTION_NAME_FILE)
        if why:
            return emit({"refusals": [why]}, 1)
        row = {"by": "person", "words": words, "names": named, "until": None, "points": [],
               "rank": ranked, "check": check or None, "name": name or None}  # fmt: skip'''),
    ('''    _remove_read(root, INSTRUCTION_FILE, INSTRUCTION_CHECK_FILE)
        return emit({"id": row["id"], "words": words, "rank": ranked, "check": check or None,
                     "names": named, "refusals": []})  # fmt: skip''',
    '''    _remove_read(root, INSTRUCTION_FILE, INSTRUCTION_CHECK_FILE, INSTRUCTION_NAME_FILE)
        return emit({"id": row["id"], "words": words, "rank": ranked, "check": check or None,
                     "name": name or None, "names": named, "refusals": []})  # fmt: skip'''),
    ('''    """`instruct --set S<n>` (485 R5): append a `set` row holding only what was given, `--rank
        <n>` or `--rank none`, the how-to-check words from `INSTRUCTION_CHECK_FILE`, or both, then
        remove the check file;''',
    '''    """`instruct --set S<n>` (485 R5): append a `set` row holding only what was given, `--rank
        <n>` or `--rank none`, the how-to-check words from `INSTRUCTION_CHECK_FILE`, the short name
        from `INSTRUCTION_NAME_FILE` (494), or any of them, then remove the files it read;'''),
    ('''    check, why = _instruction_text(root, INSTRUCTION_CHECK_FILE)
        if why:
            return emit({"refusals": [why]}, 1)
        given = ({"rank": ranked} if rank is not None else {}) | ({"check": check} if check else {})
        if not given:
            why = f"nothing to set: give --rank, or write {INSTRUCTION_CHECK_FILE.as_posix()}"
            return emit({"refusals": [why]}, 1)''',
    '''    check, why = _instruction_text(root, INSTRUCTION_CHECK_FILE)
        name, why = (None, why) if why else _instruction_text(root, INSTRUCTION_NAME_FILE)
        if why:
            return emit({"refusals": [why]}, 1)
        given = ({"rank": ranked} if rank is not None else {}) | ({"check": check} if check else {})
        given |= {"name": name} if name else {}
        if not given:
            files = f"{INSTRUCTION_CHECK_FILE.as_posix()} or {INSTRUCTION_NAME_FILE.as_posix()}"
            why = f"nothing to set: give --rank, or write {files}"
            return emit({"refusals": [why]}, 1)'''),
    ('''    if "check" in given:
            _remove_read(root, INSTRUCTION_CHECK_FILE)''',
    '''    _remove_read(root, *(f for k, f in (("check", INSTRUCTION_CHECK_FILE),
                                            ("name", INSTRUCTION_NAME_FILE)) if k in given))  # fmt: skip'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:60]; t = t.replace(a, b)
    f.write_text(t)
    EOF
    sed -n 8847,8866p plugins/factory/scripts/factory.py; uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py
Exit: 1
Output:
         |
    9137 | …ng only what was given, `--rank
    9138 | …TION_CHECK_FILE`, the short name
    9139 | …move the files it read; the latest `set` row wins per field and nothing earlier is rewritten.
         |                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    9140 | …ng to set or a bad rank, and,
    9141 | … one."""
         |

    E501 Line too long (101 > 100)
        --> plugins/factory/scripts/factory.py:9171:101
         |
    9169 |         return emit({"refusals": [f"the supervisor ledger couldn't take the set: {e}"]}, 1)
    9170 |     _remove_read(root, *(f for k, f in (("check", INSTRUCTION_CHECK_FILE),
    9171 |                                         ("name", INSTRUCTION_NAME_FILE)) if k in given))  # fmt: skip
         |                                                                                                     ^
    9172 |     return emit({"set": ident, **given, "refusals": []})
         |

    Found 3 errors.

### Call 23

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py && git diff --stat
Exit: 0
Output:
    E501 Line too long (143 > 100)
        --> plugins/factory/scripts/factory.py:8859:101
         |
    8857 | …re 485 holds `lands:<NNN>` or `said`, and
    8858 | …nts` (empty now). A `set` row gives a line
    8859 | …d; a `close` row ends one when the person says so. A line's state is read, never stored
         |                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    8860 | …records and reminds, and never acts:
    8861 | …ever it holds. `factory_records.py`'s
         |

    Found 1 error.

### Call 24

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py && uv run --group dev pytest -q tests/test_supervisor.py 2>&1 | tail -8
Exit: 1
Output:
    E501 Line too long (134 > 100)
        --> plugins/factory/scripts/factory.py:8862:101
         |
    8860 | …struction_state()`), and nothing is rewritten.
    8861 | …he hold and the landing decide the same
    8862 | …f `SUPERVISOR_LEDGER`, `read_instructions()` and `instruction_state()` are pinned.
         |                                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    8863 | …
    8864 | …
         |

    Found 1 error.

### Call 25

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py && uv run --group dev pytest -q tests/test_supervisor.py 2>&1 | tail -8
Exit: 0
Output:
    All checks passed!
    2 files already formatted
    E         Extra items in the left set:
    E         'name'
    E         Use -v to get more diff

    tests/test_supervisor.py:461: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_supervisor.py::test_list_prints_open_lines_and_writes_nothing
    1 failed, 40 passed in 8.08s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_supervisor.py tests/test_modules.py -k "instruction or instruct or name or set or list" 2>&1 | tail -3
Exit: 0
Output:
    ...................................................................      [100%]
    67 passed, 152 deselected in 9.50s

### Call 27

Command:
    sed -n 1,90p tests/test_status.py | grep -n "def _line\|def _repo" -A14 | head -50; sed -n 175,200p tests/test_status.py
Exit: 0
Output:
            "stderr": ["warned", '{"run": "./admin.sh 291"}']}  # fmt: skip


    def _deploys(root: Path) -> None:
        """Three open deploys in the record: 290's deploying (its lock as the test leaves it),
        291's stopped with its tail, 292's stopped before it ran."""
        record = {
            "290-open-two": {"state": "deploying", "command": "make deploy 290", "at": AT},
            "291-open-three": {"state": "stopped", "command": "make deploy 291", "exit": 77,
                               "line": '{"run": "./admin.sh 291"}', "tail": TAIL, "at": AT},
            "292-open-four": {"state": "stopped", "command": "make deploy 292", "exit": None,
                              "why": "the push was refused", "at": AT},
        }  # fmt: skip
        path = root / ".git" / sdlc.DEPLOY_RECORD
        path.write_text(json.dumps(record), encoding="utf-8", newline="\n")


    def _hold(root: Path, change: str) -> int:
        """`change`'s deploy lock, held as its close would hold it, until the descriptor is closed."""
        fd = os.open(root / ".git" / sdlc.DEPLOY_LOCK.format(change), os.O_RDWR | os.O_CREAT, 0o644)

### Call 28

Command:
    uv run --group dev pytest -q tests/test_status.py -k "leads_with_the_name" 2>&1 | grep -E "Error|assert|passed|failed" | head -8
Exit: 0
Output:
    E       KeyError: 'name'
    <path-to-clone>/.claude/worktrees/494-instruction-names-and-panel/tests/test_status.py:194: KeyError
    FAILED tests/test_status.py::test_status_leads_with_the_name - KeyError: 'name'
    1 failed, 7 deselected in 0.56s

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("scripts/sdlc.py"); t = f.read_text()
    reps = [
    ('''    `open_names` nor closed on `trunk`), `rank` and `check` (485), ranked lines first, read''',
     '''    `open_names` nor closed on `trunk`), `rank` and `check` (485) and `name` (494), ranked lines
        first, read'''),
    ('''    keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check")
        lines = [
            {k: s[k] for k in keys}
            for s in factory_records.instruction_state''',
     '''    keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check", "name")
        lines = [
            {k: s[k] for k in keys}
            for s in factory_records.instruction_state'''),
    ('''    """One open instruction as `status` prints it (485 R10): its id, `#<rank>` when ranked and
        the first line of its words, then what it names, its condition and any pointer, each only
        when it has one; each further line of the words indented beneath; then its how-to-check
        words on a line of their own when it has them."""
        first, *more = line["words"].splitlines() or [""]''',
     '''    """One open instruction as `status` prints it (485 R10): its id, `#<rank>` when ranked and
        its name (494), or with none the first line of its words, then what it names, its condition
        and any pointer, each only when it has one; each further line of the words (every line, under
        a name) indented beneath; then its how-to-check words on a line of their own when it has
        them."""
        words = line["words"].splitlines() or [""]
        first, *more = [line["name"], *words] if line.get("name") else words'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:60]; t = t.replace(a, b)
    f.write_text(t)
    EOF
    sed -n 4455,4465p scripts/sdlc.py; uv run --group dev ruff check scripts/sdlc.py && uv run --group dev ruff format --check scripts/sdlc.py && uv run --group dev pytest -q tests/test_status.py 2>&1 | tail -3
Exit: 0
Output:
    def instructions(
        home: Path, trunk: str | None, open_names: list[str]
    ) -> tuple[list[dict], list[str]]:
        """The person's open instructions about the factory's queue (434 R8), as `status` and the
        board show them: each open line of the supervisor ledger in the git common dir, its `id`,
        `at`, `words`, `names`, `until`, `points`, `stale` (a `lands:` change neither among
        `open_names` nor closed on `trunk`), `rank` and `check` (485) and `name` (494), ranked lines
        first, read
        through `factory_records.py`'s copies; and the problems of reading it. Read-only: no lock is
        opened and nothing is written. Empty outside git or with no ledger."""
        common = git_common_dir(home)
    All checks passed!
    1 file already formatted
    ........                                                                 [100%]
    8 passed in 2.07s
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 30

Command:
    grep -n "^  --[a-z-]*:" scripts/board.html | head -50; grep -n "^function h(" -A22 scripts/board.html; grep -n "summary\b\|details" scripts/board.html | head -20
Exit: 75
Output:
    494-instruction-names-and-panel: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 31

Command:
    grep -n "^function h(" -A20 scripts/board.html; grep -n "<summary\|\"summary\"\|\"details\"\|details" scripts/board.html | head
Exit: 75
Output:
    494-instruction-names-and-panel: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 32

Command:
    uv run --group dev pytest -q tests/test_board.py -k "focus_panel or bands_keep or instructions" 2>&1 | grep -E "^E  |passed|failed" | head -10
Exit: 0
Output:
    E       AssertionError: {'tag': 'div', 'attrs': {'class': 'queue-strip'}, 'kids': [{'tag': 'strong', 'attrs': {}, 'kids': ['your instructions:...}, 'kids': ['S2', ' · ', {'tag': 'span', 'attrs': {'class': 'instruction-words'}, 'kids': ['lan
    E       assert (None is None and 'queue-strip' == 'focus-panel'
    E
    E         - focus-panel
    E         + queue-strip)
    E       assert 'id="instructions" class="focus-panel"' in '<body>\n<header>\n  <button class="seeds-btn" id="seeds" type="button" aria-haspopup="dialog" hidden></button>\n  <di..." tabindex="0" role="region" aria-label="File contents" id="d
    2 failed, 2 passed, 626 deselected in 33.70s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_board.py -k "focus_panel or bands_keep or instructions" 2>&1 | grep -E "^E  |passed|failed" | head -10
Exit: 0
Output:
    4 passed, 626 deselected in 1.11s

### Call 34

Command:
    git grep -n "queue-strip\|queue strip\|your instructions:" -- scripts tests docs plugins README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/prompts/orienting.md"); t = f.read_text()
    reps = [
    ('''**Focus.** The person's ranked instructions, in rank order, each with where it stands: what a
    command counted,''',
    '''**Focus priorities.** The person's ranked instructions, in rank order, each led by its id and its
    name (its words where it has none), with where it stands: what a command counted,'''),
    ('''Focus
    - [ ] S4 Reopened drafts, phase 1: 4 of 6 seeds landed; 012 building, round 2 (counted)
            plan: 7 decisions open, 4 decided today (from the plan, read 10:40)
    - [x] S2 Get 010 landed: done today''',
    '''Focus priorities
    - [ ] S4 Reopen drafts, phase 1: 4 of 6 seeds landed; 012 building, round 2 (counted)
            plan: 7 decisions open, 4 decided today (from the plan, read 10:40)
    - [x] S2 Land 010: done today'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:60]; t = t.replace(a, b)
    f.write_text(t)
    EOF
    sed -n 120,130p plugins/factory/prompts/orienting.md; sed -n 166,186p plugins/factory/prompts/orienting.md
Exit: 0
Output:
    ### How to check

    When the person gives an instruction, the supervisor drafts its how-to-check words from what the
    repo already has (a command, a file, a count `status` gives, a plan the person keeps), shows them
    to the person with the words, and records them only as shown. At each update it follows them to
    say where the instruction stands. They may name any command or file, outside the repo included.
    Nothing guards what it runs or reads: the repo's own scripts refuse what they should, every command
    still runs behind the session's permissions, and the person allows a write outside the repo.

    ### Recording instructions

    An instruction is recorded only on the person's words, never on the supervisor's reading of what
    they might want, and every write stays behind its own question, as the build skill's *Words about
    the queue* says: the words and the how-to-check words each through their file, then `factory.py
    instruct`. Only the person marks one done: the supervisor may propose it, when a count says it is
    met, and closes it (`instruct --close`) only on their yes. A rank is the person's to give or
    change, through `instruct --set`, never the supervisor's to move.

    ### Claude Code's own features

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/prompts/orienting.md"); t = f.read_text()
    reps = [
    ('''**Focus priorities.** The person's ranked instructions, in rank order, each led by its id and its
    name (its words where it has none), with where it stands: what a command counted, marked `(counted)`, apart from what the supervisor read elsewhere, with where and
    when. One the person marked done since the last update is shown ticked once, then gone from the
    next.''',
    '''**Focus priorities.** The person's ranked instructions, in rank order, each led by its id and its
    name (its words where it has none), with where it stands: what a command counted, marked
    `(counted)`, apart from what the supervisor read elsewhere, with where and when. One the person
    marked done since the last update is shown ticked once, then gone from the next.'''),
    ('''to the person with the words, and records them only as shown. At each update''',
    '''to the person with the words, and records them only as shown. It drafts a short name the same
    way, one line that says what the instruction is for ("Build the newer milestones"), shown beside
    the words and recorded only as shown: the person's words stay as they gave them, and the name is
    what the board and the update show in their place. At each update'''),
    ('''the queue* says: the words and the how-to-check words each through their file, then `factory.py
    instruct`.''',
    '''the queue* says: the words, the how-to-check words and the name each through their file, then
    `factory.py instruct`.'''),
    ('''A rank is the person's to give or
    change, through `instruct --set`, never the supervisor's to move.''',
    '''A rank is the person's to give or
    change, through `instruct --set`, never the supervisor's to move; so is a new name, which the
    supervisor may draft for a line that has none, and sets only once the person has seen it.'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:60]; t = t.replace(a, b)
    f.write_text(t)
    EOF
    awk 'length > 100' plugins/factory/prompts/orienting.md
Exit: 0
Output:
    marked done since the last update is shown ticked once, then gone from the next. With no ranked instruction, the part is left out.
    `factory.py instruct`. Only the person marks one done: the supervisor may propose it, when a count says it is

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/prompts/orienting.md"); t = f.read_text()
    reps = [
    ('''marked done since the last update is shown ticked once, then gone from the next. With no ranked instruction, the part is left out.''',
    '''marked done since the last update is shown ticked once, then gone from the next. With no ranked
    instruction, the part is left out.'''),
    ('''`factory.py instruct`. Only the person marks one done: the supervisor may propose it, when a count says it is
    met, and closes it''',
    '''`factory.py instruct`. Only the person marks one done: the supervisor may propose it, when a
    count says it is met, and closes it'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:60]; t = t.replace(a, b)
    f.write_text(t)
    EOF
    awk 'length > 100' plugins/factory/prompts/orienting.md; sed -n 183,195p plugins/factory/prompts/orienting.md
Exit: 0
Output:
    count says it is met, and closes it (`instruct --close`) only on their yes. A rank is the person's to give or
    An instruction is recorded only on the person's words, never on the supervisor's reading of what
    they might want, and every write stays behind its own question, as the build skill's *Words about
    the queue* says: the words, the how-to-check words and the name each through their file, then
    `factory.py instruct`. Only the person marks one done: the supervisor may propose it, when a
    count says it is met, and closes it (`instruct --close`) only on their yes. A rank is the person's to give or
    change, through `instruct --set`, never the supervisor's to move; so is a new name, which the
    supervisor may draft for a line that has none, and sets only once the person has seen it.

    ### Claude Code's own features

    The supervisor reuses what Claude Code already has rather than building its own. `/goal` may hold
    a bounded stretch the person sets ("until 010 lands"), and a self-paced `/loop` may be a fallback
    heartbeat between events: both optional, both the person's to start, never the supervisor's.

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/skills/build/SKILL.md"); t = f.read_text()
    reps = [
    ('''show them to the person beside their words, and `Write` them, as shown, to
    `.sdlc/reports/instruction-check.md` there; with none, write no file. Then run:''',
    '''show them to the person beside their words, and `Write` them, as shown, to
    `.sdlc/reports/instruction-check.md` there; with none, write no file. Draft a short name too, one
    line that says what it is for (*Build the newer milestones*), show it beside the words with the
    check, and `Write` it, as shown, to `.sdlc/reports/instruction-name.md` there: the board and the
    update show it in place of the words, which are kept as given. Then run:'''),
    ('''seed it names. It appends a line with the next `S<n>` and removes both files. Say back the `id`,
    `words`, `rank` and `check` it reports, exactly.''',
    '''seed it names. It appends a line with the next `S<n>` and removes the files. Say back the `id`,
    `name`, `words`, `rank` and `check` it reports, exactly.'''),
    ('''When the person re-ranks a line (`none` unranks it), or gives it new how-to-check words, through
    the check file:''',
    '''When the person re-ranks a line (`none` unranks it), or gives it new how-to-check words through
    the check file, or a new name through the name file (a line written with none, too, once they
    have seen the name you drafted), leaving `--rank` out when the rank stays:'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:60]; t = t.replace(a, b)
    f.write_text(t)
    EOF
    awk 'length > 100' plugins/factory/skills/build/SKILL.md | head
Exit: 0
Output:
    description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder plans and implements it in its own session in the change's worktree, reviewers check it
    argument-hint: "[NNN — the change to add, or one or more register ids (YYYY-MM-DD-N …) — the seeds to open and build as one change] [--model fable — its builder on Fable, on your word]"
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <NNN> --for build --model fable
    and gives `fable`: `chosen` true, the `round` its record names, its `roles` and the `preview` its yes
    changed (the landing's gate still runs `check`), and a red one sends the builder back, at most twice a round; a third red gate
    nothing: the landing train absorbs it. A `depends_on:` id that names a dropped change, or no change at all, is a `warnings`
    section filled. With `nits`, a Tier 1's Approach holds a `Nits taken in: <id>, <id>.` line naming every
    <their words>; the design notes were corrected: <what changed>`). With `hold_only` there is no spec draft to revise: rewrite the intent and run S4
    before the yes, all in the seed folder, each deciding nothing. **A no** (a dismissed dialog, a typed no, or `no` on a
    yes approves is what the run does. Its fullest form without a spec draft, each clause there only when the base

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(p, reps):
        f = Path(p); t = f.read_text()
        for a, b in reps:
            assert t.count(a) == 1, (p, a[:70]); t = t.replace(a, b)
        f.write_text(t)
    edit("plugins/factory/README.md", [
    ('''what the repo has and showed you to `.sdlc/reports/instruction-check.md`; then `factory.py
    instruct [--rank <n>] [--names <ids>]` appends a line `S<n>`: your words, its rank, its
    how-to-check words, stored as given and never run by the script, and the change numbers and seed
    ids it names, if any.''',
    '''what the repo has and showed you to `.sdlc/reports/instruction-check.md`, and the short name it
    drafted and showed you (*Build the newer milestones*) to `.sdlc/reports/instruction-name.md`; then
    `factory.py instruct [--rank <n>] [--names <ids>]` appends a line `S<n>`: your words, its rank,
    its how-to-check words, stored as given and never run by the script, its name, and the change
    numbers and seed ids it names, if any. A line with no name shows its words where the name would
    go.'''),
    ('''`instruct --set S<n>
    --rank <n|none>` re-ranks a line, or, with the check file written, gives it new how-to-check words:
    a `set` row, the latest winning, nothing earlier rewritten.''',
    '''`instruct --set S<n>
    --rank <n|none>` re-ranks a line, or, with the check file or the name file written, gives it new
    how-to-check words or a new name: a `set` row, the latest winning, nothing earlier rewritten.'''),
    ('''`/sdlc:status`
    shows them under *Your instructions*, the board in a band of its own,''',
    '''`/sdlc:status`
    shows them under *Your instructions*, each led by its name, the board in a *Focus priorities*
    panel of its own above the Machine strip, a row a line that opens to the rest,'''),
    ])
    edit("docs/REFERENCE.md", [
    ('''line's id, `#<rank>` when ranked, the person's words (each further line indented beneath), what it
    names,''',
    '''line's id, `#<rank>` when ranked, its name, or with none the person's words (each further line of
    the words, every line under a name, indented beneath), what it names,'''),
    ('''`.sdlc/reports/instruction-check.md` beside it, and `factory.py instruct [--rank <n>] [--names
      <ids>]` appends `{"kind": "line", "id": "S<n>", "at", "by": "person", "words", "names", "until":
      null, "points": [], "rank", "check"}`, under its own lock: `rank` a whole number of at least 1
      or null, `check` the how-to-check words, stored as given and never run, or null. `instruct --set
      S<n> --rank <n|none>`, with or without the check file, appends `{"kind": "set", "id", "at",
      "by": "person"}` with the `rank` or `check` it gives, the latest winning per field.''',
    '''`.sdlc/reports/instruction-check.md` beside it, and any short name to
      `.sdlc/reports/instruction-name.md`, and `factory.py instruct [--rank <n>] [--names <ids>]`
      appends `{"kind": "line", "id": "S<n>", "at", "by": "person", "words", "names", "until": null,
      "points": [], "rank", "check", "name"}`, under its own lock: `rank` a whole number of at least 1
      or null, `check` the how-to-check words, stored as given and never run, or null, `name` one line
      shown in place of the words, or null (a line written before names has none, and reads so).
      `instruct --set S<n> --rank <n|none>`, with or without the check or name file, appends `{"kind":
      "set", "id", "at", "by": "person"}` with the `rank`, `check` or `name` it gives, the latest
      winning per field.'''),
    ('''*Your instructions* (and `status --json` as `instructions`, each with `rank` and `check`), the
      board in a band,''',
    '''*Your instructions* (and `status --json` as `instructions`, each with `rank`, `check` and
      `name`), the board in a *Focus priorities* panel above the Machine strip, a `details` row a
      line,'''),
    ])
    edit("scripts/board.py", [
    ('''lists them (`sdlc.instructions()`, 434), ranked first, each with its `rank` and `check` (485):''',
    '''lists them (`sdlc.instructions()`, 434), ranked first, each with its `rank` and `check` (485)
    and `name` (494), which the page shows in a panel above the Machine strip:'''),
    ])
    EOF
    for f in plugins/factory/README.md docs/REFERENCE.md scripts/board.py; do git diff -U0 $f | grep '^+' | awk 'length > 101'; done; sed -n 38,46p scripts/board.py
Exit: 0
Output:
    +how-to-check words or a new name: a `set` row, the latest winning, nothing earlier rewritten. `instruct --close S<n>` ends a line
    +panel of its own above the Machine strip, a row a line that opens to the rest, `start` the lines naming its
    +the words, every line under a name, indented beneath), what it names, an older line's condition and pointers, each only when present, and its how-to-check words
    `register` is the register as `status` ranks it, one `sdlc.next_up()` call reshaped and never
    ranked again (`register()`), and `seed_drafts` each seed group `/sdlc-factory:build <register id>`
    is drafting before any change exists, read from its folder under `.sdlc/reports/seeds/` by
    `factory_records.seed_drafts()`: a card the page puts in Designing, never a change, and never a
    file `/file` serves. `instructions` is the person's open instructions about the queue, as `status`
    lists them (`sdlc.instructions()`, 434), ranked first, each with its `rank` and `check` (485)
    and `name` (494), which the page shows in a panel above the Machine strip:
    the supervisor ledger read, never locked or written.
    `deploys` is each landed change's open deploy, as `status` lists them (`sdlc.deploys_of()`, 448,

### Call 40

Command:
    cat > /tmp/reflow494.py <<'EOF'
    import sys, textwrap
    from pathlib import Path
    p, start = sys.argv[1], sys.argv[2]
    f = Path(p); lines = f.read_text().split("\n")
    i = next(n for n, l in enumerate(lines) if l.startswith(start))
    j = i
    while j < len(lines) and lines[j].strip():
        j += 1
    text = " ".join(l.strip() for l in lines[i:j])
    new = textwrap.wrap(text, 100, break_long_words=False, break_on_hyphens=False)
    lines[i:j] = new
    f.write_text("\n".join(lines))
    EOF
    python3 /tmp/reflow494.py plugins/factory/README.md "**Your instructions about the queue.**" && python3 /tmp/reflow494.py docs/REFERENCE.md "**Your instructions.**" && git diff --stat plugins/factory/README.md docs/REFERENCE.md && awk 'length > 100 {print FILENAME": "FNR}' plugins/factory/README.md docs/REFERENCE.md | head
Exit: 0
Output:
     docs/REFERENCE.md         | 32 ++++++++++++++++++--------------
     plugins/factory/README.md | 39 +++++++++++++++++++++------------------
     2 files changed, 39 insertions(+), 32 deletions(-)
    plugins/factory/README.md: 75
    plugins/factory/README.md: 115
    plugins/factory/README.md: 116
    plugins/factory/README.md: 117
    plugins/factory/README.md: 119
    plugins/factory/README.md: 197
    plugins/factory/README.md: 199
    plugins/factory/README.md: 246
    plugins/factory/README.md: 332
    plugins/factory/README.md: 355

### Call 41

Command:
    git diff -U0 docs/REFERENCE.md plugins/factory/README.md | grep '^+' | awk 'length > 101'; git diff docs/REFERENCE.md | head -60
Exit: 0
Output:
    +  `.sdlc/reports/instruction-check.md` beside it, and any short name to
    +  `.sdlc/reports/instruction-name.md`, and `factory.py instruct [--rank <n>] [--names <ids>]`
    +  appends `{"kind": "line", "id": "S<n>", "at", "by": "person", "words", "names", "until": null,
    +  "points": [], "rank", "check", "name"}`, under its own lock: `rank` a whole number of at least 1
    +  or null, `check` the how-to-check words, stored as given and never run, or null, `name` one line
    +  shown in place of the words, or null (a line written before names has none, and reads so).
    +  `instruct --set S<n> --rank <n|none>`, with or without the check or name file, appends `{"kind":
    +  "set", "id", "at", "by": "person"}` with the `rank`, `check` or `name` it gives, the latest
    +  winning per field. `instruct
       --close S<n>` appends a `close` row, and a line written before ranks whose `until` is
       `lands:<NNN>` reads closed once that change's `Close` commit is on the base branch, never by a
       rewrite. `instruct --list` prints the open lines, ranked first. `/sdlc:status` lists them under
    -  *Your instructions* (and `status --json` as `instructions`, each with `rank` and `check`), the
    -  board in a band, each read through core's copies in `scripts/factory_records.py` and never
    +  *Your instructions* (and `status --json` as `instructions`, each with `rank`, `check` and
    +  `name`), the board in a *Focus priorities* panel above the Machine strip, a `details` row a
    +  line, each read through core's copies in `scripts/factory_records.py` and never
       written; an old `lands:` line whose change was dropped is `stale`. The ledger records and never
       acts. `instruct`, `--set` and `--close` refuse inside an agent's session, as `tell` does. The
       one hook in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs `instruct --hook` after a

### Call 42

Command:
    git grep -n "\`rank\` and \`check\`\|rank and check\|\"rank\", \"check\"\|a band of its own\|board in a band\|\*\*Focus\.\*\*" -- docs README.md plugins scripts AGENTS.md .sdlc/*.md
Exit: 0
Output:
    docs/REFERENCE.md:2497:  "points": [], "rank", "check", "name"}`, under its own lock: `rank` a whole number of at least 1
    plugins/factory/scripts/factory.py:8904:        ) or kind == "set" and not {"rank", "check", "name"} & set(row) or not (
    plugins/factory/scripts/factory.py:8941:            given.update({k: row[k] for k in ("rank", "check", "name") if k in row})
    plugins/factory/scripts/factory.py:8947:        given = {k: row.get(k) for k in ("rank", "check", "name")}
    plugins/factory/scripts/factory.py:8990:    keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check", "name")
    plugins/factory/skills/build/SKILL.md:1153:`name`, `words`, `rank` and `check` it reports, exactly. Never put the words on a command line, never write
    scripts/board.py:43:lists them (`sdlc.instructions()`, 434), ranked first, each with its `rank` and `check` (485)
    scripts/factory_records.py:462:        ) or kind == "set" and not {"rank", "check", "name"} & set(row) or not (
    scripts/factory_records.py:499:            given.update({k: row[k] for k in ("rank", "check", "name") if k in row})
    scripts/factory_records.py:505:        given = {k: row.get(k) for k in ("rank", "check", "name")}
    scripts/sdlc.py:4461:    `open_names` nor closed on `trunk`), `rank` and `check` (485) and `name` (494), ranked lines
    scripts/sdlc.py:4475:    keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check", "name")

### Call 43

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_supervisor.py tests/test_modules.py tests/test_status.py tests/test_board.py tests/test_skills.py tests/test_prompts.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 93%]
    ........................................................................ [ 98%]
    ......................                                                   [100%]
    1466 passed, 68 skipped in 260.83s (0:04:20)

### Call 44

Command:
    uv run --group dev pytest -q tests/test_supervisor.py::test_instruct_keeps_the_name_as_given 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 75
Output:
    494-instruction-names-and-panel: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 45

Command:
    uv run --group dev pytest -q tests/test_supervisor.py::test_instruct_keeps_the_name_as_given 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert (None == 'Land 288 alone')
    1 failed in 3.89s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_supervisor.py::test_set_gives_a_line_a_new_name 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'refusals': ['nothing to set: give --rank, or write .sdlc/reports/instruction-check.md or .sdlc/reports/instruction-name.md']}
    E       assert (1 == 0)
    1 failed in 31.47s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_supervisor.py::test_set_gives_a_line_a_new_name tests/test_modules.py::test_the_instruction_readers_are_the_factorys 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 75
Output:
    494-instruction-names-and-panel: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 48

Command:
    uv run --group dev pytest -q tests/test_supervisor.py::test_set_gives_a_line_a_new_name tests/test_modules.py::test_the_instruction_readers_are_the_factorys 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: {'id': 'S1', 'at': '2026-12-18T01:00:00Z', 'words': 'land 288 alone first, then the rest', 'names': ['288'], ...}
    E       assert (None, 2, 'la...hen the rest') == ('Build the m...hen the rest')
    E
    E         At index 0 diff: None != 'Build the milestones'
    E         Use -v to get more diff
    E           AssertionError: None

### Call 49

Command:
    uv run --group dev pytest -q tests/test_supervisor.py::test_a_line_with_no_name_reads_as_before 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: {'kind': 'line', 'id': 'S1', 'at': '2026-12-18T00:00:00Z', 'by': 'person', ...}
    E           assert ([{'kind': 'li...person', ...}] == []
    E
    E             Left contains one more item: {'kind': 'line', 'id': 'S1', 'at': '2026-12-18T00:00:00Z', 'by': 'person', ...}

### Call 50

Command:
    uv run --group dev pytest -q tests/test_status.py::test_status_leads_with_the_name 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       ValueError: '    S6  #1  Build the newer milestones  · names 008' is not in list
    1 failed in 0.46s

### Call 51

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_focus_panel_shows_a_row_a_line 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: ['S1 #1 Okay, as a standing instruction
    E         start the newer milestone goals.', 'S2 land 008 alone first']
    E       assert ['S1 #1 Okay,... alone first'] == ['S1 #1 Build... alone first']
    E

### Call 52

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_bands_keep_their_place 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: [801, 942, 858, 1058]
    E       assert (786 < 801 and [801, 942, 858, 1058] == [801, 858, 942, 1058]
    E        +  where 786 = <built-in method index of str object at 0xc084fb000>('</header>')
    E        +    where <built-in method index of str object at 0xc084fb000> = '<body>\n<header>\n  <button class="seeds-btn" id="seeds" type="button" aria-haspopup="dialog" hidden></button>\n  <di..." tabindex="0" role="region" aria-label="Fil

### Call 53

Command:
    grep -q '^\*\*Focus priorities\.\*\*' plugins/factory/prompts/orienting.md && grep -qx 'Focus priorities' plugins/factory/prompts/orienting.md && ! grep -q '^\*\*Focus\.\*\*' plugins/factory/prompts/orienting.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 54

Command:
    grep -qF '.sdlc/reports/instruction-name.md' plugins/factory/skills/build/SKILL.md && tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF 'Draft a short name too'
Exit: 0
Output:
    (Bash completed with no output)

### Call 55

Command:
    uv run --group dev ruff check scripts plugins/factory/scripts tests && uv run --group dev ruff format --check scripts plugins/factory/scripts tests
Exit: 0
Output:
    All checks passed!
    198 files already formatted

### Call 56

Command:
    uv run --group dev pytest -q tests/test_supervisor.py tests/test_status.py tests/test_modules.py::test_the_instruction_readers_are_the_factorys tests/test_board.py::test_the_focus_panel_shows_a_row_a_line tests/test_board.py::test_the_bands_keep_their_place tests/test_board.py::test_the_state_lists_the_persons_open_instructions tests/test_board.py::test_the_state_lists_ranked_instructions_first
Exit: 0
Output:
    ............................................................             [100%]
    60 passed in 10.43s

### Call 57

Command:
    git status --short && git diff --stat | tail -1 && git grep -n 'given |= {}$\|"name": None}  # fmt' -- plugins scripts; git diff scripts/board.html | grep '^[-+]<div'
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_modules.py
     M tests/test_status.py
     M tests/test_supervisor.py
    ?? .sdlc/work/494-instruction-names-and-panel/
     13 files changed, 303 insertions(+), 128 deletions(-)
    +<div id="instructions" class="focus-panel" role="region" aria-label="Focus priorities" hidden></div>
    -<div id="instructions" class="queue-strip" aria-label="Your instructions" hidden></div>

### Call 58

Command:
    ! git grep -n "queue-strip\|your instructions:\|board in a band\|\*\*Focus\.\*\*" -- docs README.md plugins scripts tests
Exit: 0
Output:
    (Bash completed with no output)

### Call 59

Command:
    uv run --group dev pytest -q -n 2 tests/test_skills.py tests/test_prompts.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 20%]
    ........................................................................ [ 30%]
    ........................................................................ [ 41%]
    ........................................................................ [ 51%]
    ........................................................................ [ 61%]
    ........................................................................ [ 72%]
    ........................................................................ [ 82%]
    ........................................................................ [ 92%]
    ..................................................                       [100%]
    698 passed in 3.12s

## Run 2

Session: 1f54a627-6637-4dc1-93ce-8577b2b8a778
Task: direct

### Call 1

Command:
    cat <home>/.claude/projects/-Users-<user>-projects-personal-sdlc/memory/update-format.md; cd <path-to-clone>/.claude/worktrees/494-instruction-names-and-panel && cat .sdlc/work/494-instruction-names-and-panel/decisions.md; ls .sdlc/work/494-instruction-names-and-panel/ .sdlc/work/494-instruction-names-and-panel/build 2>/dev/null; sed -n 112,162p plugins/factory/prompts/orienting.md
Exit: 0
Output:
    - [ ] S4 Reopen drafts, phase 1: 4 of 6 seeds landed; 012 building, round 2 (counted)
            plan: 7 decisions open, 4 decided today (from the plan, read 10:40)
    - [x] S2 Land 010: done today

    Where things stand
    - **010** (S2): gate green, reviewers on round 1
    - **008** (no focus): landed and deployed; you ran the deploy

    Next for you
    - [x] Ran the deploy for 008
    - [ ] 1. Land 010 now: alone on main, nothing else close to ready
    - [ ] 2. `! ./deploy.sh 011` from main
    ```

    ### When nothing changed

    When nothing changed since the last update, the update is one line, never the list again, such as:
    "Nothing needs you; 010's reviewers still running."

    ### Standing instructions

### Call 2

Command:
    git grep -n "counted)\|checkbox\|Next for you\|Where things stand\|Focus priorities\|ticked once" -- plugins docs README.md tests scripts skills AGENTS.md | grep -v "board.html\|test_board"
Exit: 0
Output:
    plugins/factory/prompts/orienting.md:44:`(counted)`. Anything else, a plan file's open questions, another repo's log, a page the person
    plugins/factory/prompts/orienting.md:124:**Focus priorities.** The person's ranked instructions, in rank order, each led by its id and its
    plugins/factory/prompts/orienting.md:126:`(counted)`, apart from what the supervisor read elsewhere, with where and when. One the person
    plugins/factory/prompts/orienting.md:127:marked done since the last update is shown ticked once, then gone from the next. With no ranked
    plugins/factory/prompts/orienting.md:130:**Where things stand.** Three to six bullets, the changes and steps that moved or matter now, each
    plugins/factory/prompts/orienting.md:134:**Next for you.** A checklist of the person's own steps, in the order of picks, each an exact
    plugins/factory/prompts/orienting.md:137:update are shown ticked once, then dropped.
    plugins/factory/prompts/orienting.md:142:Focus priorities
    plugins/factory/prompts/orienting.md:143:- [ ] S4 Reopen drafts, phase 1: 4 of 6 seeds landed; 012 building, round 2 (counted)
    plugins/factory/prompts/orienting.md:147:Where things stand
    plugins/factory/prompts/orienting.md:151:Next for you
    plugins/factory/prompts/orienting.md:198:session can read. The reply's markdown checkboxes render *Next for you*.
    plugins/factory/scripts/factory.py:503:# The ledger, `decisions.md`: one line each, ticked once a person has decided it.
    scripts/metrics.py:1263:        or any(stage[k] for k in counted)
    scripts/sdlc.py:8986:    if n and len(counted) >= n:
    scripts/sdlc.py:8987:        why.append(f"{len(counted)} changes of minor impact or higher")
    scripts/sdlc.py:8990:    return {"due": bool(why), "why": why, "minor": len(counted), "oldest": oldest}
    tests/test_next_up.py:391:    monkeypatch.setattr(sdlc, "closed_changes", counted)
    tests/test_train.py:1314:    assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    tests/test_train.py:2028:    monkeypatch.setattr(factory.landing, "_status_entries", counted)

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    f = Path("plugins/factory/prompts/orienting.md"); t = f.read_text()
    i = t.index("The update has three parts, in this order.")
    j = t.index("### When nothing changed")
    new = '''The update has three parts, in this order, each opened by its name as a bold line in capitals,
    with a `---` rule between them and no `###` heading, so the three read apart without a page of
    white space. It uses no checkboxes. What goes in each part is chosen to fit what is being
    reported, which differs by host and by instruction: an instruction may have no milestones, and an
    item may be a change, a seed, a task or a step.

    **Focus priorities.** One line for each ranked instruction, in rank order: its id, its short name
    (its words where it has none) and its rank, then how far along it is, a count or a percentage
    where its parts can be counted (`3 of 8 landed, 38%`), or a short description where they can't.
    Under the lines, one small line says when the counts were read and what was read elsewhere, where
    and when (*Counted and read*). With no ranked instruction, the part is left out.

    **Where things stand.** The changes on the board and the background steps and tasks, in two status
    groups, **In progress** and **Blocked**, each a top-level bullet with its label in bold, its items
    nested bullets under it, and no blank line between the groups. A landing is in progress, said in
    its item; one that needs the person, waits or has stalled is blocked, with what blocks it said
    plainly first, so a blocker or a delay is never buried in a sentence. Each item names what it is,
    the focus item it serves (or none), and where it is or what it waits on. A group with no items is
    left out. Keep it to what bears on a pick: a list the person won't read is no update.

    **Next for you.** The person's own steps, numbered 1, 2, 3 in the order of picks, never
    checkboxes, so the person can say "do 2"; a sub-step is indented under its step and numbered 2.1,
    2.2. Each leads with the exact command or answer, in code, then a few words of why. A command only
    the person can run (outside the session's permissions, or one a step reserved for them) carries
    `!` before it, as they'd type it. A step done since the last update is dropped, and said in the
    next update's other parts if it matters.

    One possible rendering, not a template:

    ```markdown
    **FOCUS PRIORITIES**
    - S4 Reopen drafts, phase 1 (#1): 4 of 6 seeds landed, 67%
    - S2 Land 010 (#2): reviewers on round 1
    - S5 Tidy the deploy handling (#3): plan drafted, 7 decisions open

    counts read 10:42; S5's plan read 10:40

    ---
    **WHERE THINGS STAND**
    - **In progress**
      - **010** (S2): gate green, reviewers on round 1
      - **012** (S4): building, round 2
      - **008** (none): landing, its deploy running
    - **Blocked**
      - **011** (S4): needs you: a blocking decision on retention, D3
      - **013** (S4): stalled: its builder stopped 20m ago with no reply

    ---
    **NEXT FOR YOU**
    1. `/sdlc-factory:decide 011`: D3 holds its build
    2. `/sdlc-factory:land 010`: alone on main once its reviewers pass
       2.1. `! ./deploy.sh 010` from main, after it lands
    ```

    '''
    t = t[:i] + new + t[j:]
    t = t.replace("session can read. The reply's markdown checkboxes render *Next for you*.",
                  "session can read. *Next for you* is a numbered list in the reply's markdown.")
    f.write_text(t)
    EOF
    grep -n "Next for you\*\|ticked\|checkbox" plugins/factory/prompts/orienting.md; awk 'length > 100 {print FNR}' plugins/factory/prompts/orienting.md
Exit: 0
Output:
    124:white space. It uses no checkboxes. What goes in each part is chosen to fit what is being
    143:checkboxes, so the person can say "do 2"; a sub-step is indented under its step and numbered 2.1,
    217:session can read. *Next for you* is a numbered list in the reply's markdown.

### Call 4

Command:
    grep -q '^\*\*Focus priorities\.\*\*' plugins/factory/prompts/orienting.md && grep -qx '\*\*FOCUS PRIORITIES\*\*' plugins/factory/prompts/orienting.md && ! grep -q '^\*\*Focus\.\*\*' plugins/factory/prompts/orienting.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    f=plugins/factory/prompts/orienting.md && ! grep -qF -- '- [ ]' "$f" && ! grep -qF -- '- [x]' "$f" && ! grep -qF '(counted)' "$f" && grep -qx -- '---' "$f" && grep -qx -- '- \*\*In progress\*\*' "$f" && grep -qx -- '- \*\*Blocked\*\*' "$f" && grep -q '^   2\.1\. ' "$f" && tr -s '[:space:]' ' ' < "$f" | grep -qF 'never checkboxes, so the person can say "do 2"'
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    uv run --group dev pytest -q -n 2 tests/test_prompts.py tests/test_skills.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 21%]
    ........................................................................ [ 31%]
    ........................................................................ [ 42%]
    ........................................................................ [ 52%]
    ........................................................................ [ 63%]
    ........................................................................ [ 73%]
    ........................................................................ [ 84%]
    ........................................................................ [ 94%]
    .....................................                                    [100%]
    685 passed in 2.66s

### Call 7

Command:
    ! git grep -n "counted)\|checkboxes render\|ticked once" -- plugins docs README.md
Exit: 1
Output:
    docs/REFERENCE.md:1765:wrote that a later one replaced, found by blame and asked about, never counted), open changes and
    docs/REFERENCE.md:2171:`By:` line existed can't be told from a person's, and is counted); and `conflicts`, the landing's
    plugins/factory/README.md:538:  bound (a process orphaned by a timeout, or left in the background, isn't counted), the peak is
    plugins/factory/scripts/factory.py:503:# The ledger, `decisions.md`: one line each, ticked once a person has decided it.

### Call 8

Command:
    ! git grep -nF -e '`(counted)`' -e 'checkboxes render' -e 'shown ticked once' -- plugins docs README.md
Exit: 75
Output:
    494-instruction-names-and-panel: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 9

Command:
    ! git grep -nF -e '`(counted)`' -e 'checkboxes render' -e 'shown ticked once' -- plugins docs README.md
Exit: 0
Output:
    (Bash completed with no output)

