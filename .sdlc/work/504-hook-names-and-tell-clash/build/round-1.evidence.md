# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 64ccf99c-3d9a-44eb-8a46-4d79e3c7f27a
Task: build

### Call 1

Command:
    ls .sdlc/work/504-hook-names-and-tell-clash && cat .sdlc/work/504-hook-names-and-tell-clash/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `tell` still refuses inside an agent's session, and still refuses a real clash, before it
      writes anything.

    ## Approach

    In `cmd_instruct_hook()`, when a line has a `name`, print `- <id><rank>: <name>` and each line of
    its words indented beneath. With no name, print as today. Anchor `cmd_tell()`'s check to a ledger
    line's start: `re.search(rf"^\s*- \[[ x]\] {ident_r} \(", was, re.M)`. Extend the hook test and add
    a `tell` test with an in-text `R<n> (`.

    Nits taken in: 2026-12-20-39, 2026-12-20-42.

    ## Open questions

    - Should the hook also print a clarified line's own words and its how-to-check words, as `status`
      does, or only the name and its words?
    ?? .sdlc/work/504-hook-names-and-tell-clash/
    6905e334 Release 2.1.0
    5acc8ef1 Close 503-remove-older-deploy-shim
    1171e604 Remove the older-deploy-record shim

### Call 2

Command:
    grep -n "def cmd_instruct_hook\|def cmd_tell\|ident_r" plugins/factory/scripts/factory.py | head; grep -n "def instruction_line" -A40 scripts/sdlc.py
Exit: 0
Output:
    4507-
    4508-def machine_use(home: Path, trunk: str | None = None) -> dict:
    4509-    """The machine's pool as the board's band shows it (359 R7): `slots`, the pool's size from the
    4510-    base branch's `[machine]` (`_machine_at()`); `used`, the slots the live holds take, and
    4511-    `by_kind`, those slots by kind of step, and `by_admission`, by how each was admitted (`fit`
    4512-    or `weight`, 366 R13; a hold with no `admitted` is an older writer's, by weight); and
    4513-    `reading`, the last memory reading, with the CPU figures read beside it (449) and memory
    4514-    wanted and has, its parts and whether the kernel said critical (464)
    4515-    (`run_records.read_reading()`), or None; and `rules`, the note for a `claude` newer than
    4516-    the one whose Bash rule matching was rechecked, as the newest per-command session recorded it
    4517-    (`run_records.seen_note()`, 425), or None. Read-only: each hold's lock is opened read-only
    4518-    and never created, as `gate_queue()` tries a ticket's; no slot lock is opened, and no file is
    4519-    removed or written. A dead hold is left for the factory to clear, and not counted."""
    4520-    records = run_records
    4521-    if trunk is None:
    4522-        trunk = load_config(home)[0]["git"]["base"]
    4523-    out = {"slots": _machine_at(home, trunk)["slots"], "used": 0, "by_kind": {},
    4524-           "by_admission": {"fit": 0, "weight": 0}, "reading": None, "rules": None}  # fmt: skip
    4525-    where = git_common_dir(home)
    4526-    if not where:

### Call 3

Command:
    sed -n 7225,7290p plugins/factory/scripts/factory.py; sed -n 7595,7650p plugins/factory/scripts/factory.py; grep -n "instruct_hook\|def test.*hook\|def test.*tell\|in decisions.md already" tests/test_supervisor.py | head -40
Exit: 0
Output:
        if why := _agent_refusal("instruct --close"):
            return emit({"refusals": [why]}, 1)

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
        return emit({"closed": ident, "refusals": []})


    620:def test_the_hook_points_back_and_is_silent_in_an_agents_session(

### Call 4

Command:
    sed -n 600,680p tests/test_supervisor.py; grep -rn "in decisions.md already\|doesn't read: fix" tests/ | head; grep -n "^def \|^from\|^import" tests/test_supervisor.py | head -40
Exit: 0
Output:
    146:def test_instruct_keeps_its_line_when_the_words_file_cannot_be_removed(
    166:def test_no_flag_takes_the_persons_words() -> None:
    182:def test_the_forms_that_take_no_line_refuse_its_flags(tmp_path, capsys, monkeypatch, argv) -> None:
    204:def test_instruct_refuses_and_writes_nothing(tmp_path, capsys, monkeypatch, case) -> None:
    242:def test_instruct_refuses_through_an_agents_child_env(tmp_path, capsys, monkeypatch) -> None:
    259:def test_instruct_keeps_the_how_to_check_words_as_given(tmp_path, capsys) -> None:
    284:def _name(root: Path, text: str) -> Path:
    290:def test_instruct_keeps_the_name_as_given(tmp_path, capsys) -> None:
    311:def test_set_gives_a_line_a_new_name(tmp_path, capsys) -> None:
    331:def test_a_line_with_no_name_reads_as_before() -> None:
    345:def test_instruct_records_a_clarified_line_with_the_persons_words(tmp_path, capsys) -> None:
    377:def test_set_reranks_and_never_rewrites(tmp_path, capsys, monkeypatch) -> None:
    420:def test_close_appends_and_never_rewrites(tmp_path, capsys, monkeypatch) -> None:
    449:def test_a_line_closes_when_its_change_lands(tmp_path, capsys) -> None:
    478:def test_a_malformed_row_is_skipped_and_counted() -> None:
    495:def test_a_row_of_the_wrong_types_is_a_problem() -> None:
    506:def test_list_prints_open_lines_and_writes_nothing(tmp_path, capsys) -> None:
    528:def test_list_with_no_ledger_is_empty(tmp_path, capsys) -> None:
    538:def test_an_old_ledger_reads_unranked(tmp_path, capsys) -> None:
    556:def test_list_puts_ranked_lines_first(tmp_path, capsys) -> None:

### Call 5

Command:
    grep -rln "cmd_tell\|\"tell\"" tests/ ; grep -rn "def test.*tell\|def _tell" tests/ | head -30; sed -n 284,310p tests/test_supervisor.py; sed -n 20,92p tests/test_supervisor.py
Exit: 0
Output:
                  points: list[str] = ()) -> None:  # fmt: skip
        """A `line` row as `instruct` wrote it before 485: `until` and `points`, no `rank` or
        `check`; `instruct` no longer writes one."""
        row = {"kind": "line", "id": ident, "at": "2026-12-18T01:00:00Z", "by": "person",
               "words": words, "names": names, "until": until, "points": list(points)}  # fmt: skip
        path = _ledger(root)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(row) + "\n")


    def _scene(tmp_path: Path) -> tuple[Path, Path]:
        """A host with 288 and 290 open, and 008 at design: the host and 008's checkout."""
        root = _host(tmp_path)
        _open(root, "288-open-one")
        _open(root, "290-open-two")
        return root, _open(root, "008-reopen-drafts", "design", 2)


    # ---------------------------------------------------------------- R1: a line from the words file

### Call 6

Command:
    sed -n 2835,2920p tests/test_factory_decisions.py; sed -n 3100,3140p tests/test_factory_decisions.py
Exit: 0
Output:
            words = _tell(root, "Seen.")
            code, out = _run(capsys, factory.cmd_tell, root, "008", target)
            assert code == 1 and "isn't an open finding" in out["refusals"][0], out
            assert words.exists()
        assert (folder / "decisions.md").read_text(encoding="utf-8") == ledger


    def test_the_landing_reads_an_unread_finding_as_no_decision(tmp_path, capsys, monkeypatch) -> None:
        """378 R7: an open finding is no open or assumed decision at the landing; it asks for it in
        its own words, `a finding no person has read: D<n>`, and once read the landing names none."""
        monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **kw: (0, {}, ""))
        root = _change(tmp_path, stage="test")
        folder = root / ".sdlc" / "work" / NAME
        _build_report(root, 1, FINDINGS.splitlines(keepends=True)[0])
        _run(capsys, factory.cmd_decisions, root, "008")
        _decision(root, "", head="DECISION: READY")
        cfg = factory.load_config(root)[0]
        kinds: list[str] = []
        signals = factory.landing.land_signals(folder, root, "READY", cfg, pre={}, kinds=kinds)[0]
        assert "decisions still open or assumed in decisions.md" not in signals, signals

### Call 7

Command:
    grep -n "^R_LINE_RE\|R_LINE_RE =" -A3 plugins/factory/scripts/factory.py plugins/factory/scripts/*.py scripts/run_records.py | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7194:R_LINE_RE = re.compile(r"^- \[[ x]\] R(\d+) \(")
    plugins/factory/scripts/factory.py-7195-
    plugins/factory/scripts/factory.py-7196-
    plugins/factory/scripts/factory.py-7197-def _tell_from(folder: Path, words: str, clarified: bool) -> tuple[str | None, str | None]:
    plugins/factory/scripts/factory.py:7194:R_LINE_RE = re.compile(r"^- \[[ x]\] R(\d+) \(")
    plugins/factory/scripts/factory.py-7195-
    plugins/factory/scripts/factory.py-7196-
    plugins/factory/scripts/factory.py-7197-def _tell_from(folder: Path, words: str, clarified: bool) -> tuple[str | None, str | None]:

### Call 8

Command:
    uv run --group dev pytest -q tests/test_supervisor.py::test_the_hook_leads_a_named_line_with_its_name tests/test_factory_decisions.py::test_tell_clashes_only_on_an_id_at_a_lines_start 2>&1 | grep -E "assert|Error|passed|failed" | head
Exit: 0
Output:
            assert _instruct(capsys, tree, None)[0] == 0
            assert _instruct(capsys, tree, None, "1")[0] == 0
            assert code == 0, out
    E       ValueError: '- S2 #1: Build the newer milestones' is not in list
    <path-to-clone>/.claude/worktrees/504-hook-names-and-tell-clash/tests/test_supervisor.py:672: ValueError
    >       assert code == 0 and out["id"] == "R2", out
    E       AssertionError: {'change': '008-reopen-drafts', 'to': 'direction', 'refusals': ["R2 is in decisions.md already, in a line tell doesn't read: fix it"]}
    E       assert (1 == 0)
    tests/test_factory_decisions.py:2928: AssertionError
    2 failed in 1.77s

### Call 9

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a='''        if re.search(rf"\\b{ident_r} \\(", was or ""):'''
    b='''        # Only at a line's start, ticked or not, is a clash (504): the id inside a line's
            # text, the person's words saying `R<n> (`, is none.
            if re.search(rf"^\\s*(?:- \\[[ x]\\] )?{ident_r} \\(", was or "", re.M):'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''                out.append(f"- {line['id']}{rank}: {line['words']}")'''
    b='''                if line.get("name"):  # name-led, as `status` prints it (504)
                        out.append(f"- {line['id']}{rank}: {line['name']}")
                        out += [f"  {w}" for w in line["words"].splitlines()]
                    else:
                        out.append(f"- {line['id']}{rank}: {line['words']}")'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    by its path in the running plugin; then, inside git, the open lines in rank order, or that
        none is open, and any problem reading the ledger.'''
    b='''    by its path in the running plugin; then, inside git, the open lines in rank order, each led
        by its name with its words indented beneath, or by its words with no name (504), or that
        none is open, and any problem reading the ledger.'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    sed -n 7270,7280p plugins/factory/scripts/factory.py
Exit: 0
Output:
        if to == "direction":
            n = 1 + max((int(m.group(1)) for m in map(R_LINE_RE.match, lines) if m), default=0)
            ident_r = f"R{n}"
            # Only at a line's start, ticked or not, is a clash (504): the id inside a line's
            # text, the person's words saying `R<n> (`, is none.
            if re.search(rf"^\s*(?:- \[[ x]\] )?{ident_r} \(", was or "", re.M):
                why = f"{ident_r} is in decisions.md already, in a line tell doesn't read: fix it"
                return emit({**out, "refusals": [why]}, 1)
            body = was if was is not None else "# Decisions\n\n"
            body += "" if not body or body.endswith("\n") else "\n"
            text = f"{body}- [x] {ident_r} (person, direction): {words}\n" + "".join(under)

### Call 10

Command:
    uv run --group dev pytest -q tests/test_supervisor.py tests/test_factory_decisions.py -k "hook or tell"
Exit: 0
Output:
    ................                                                         [100%]
    16 passed, 237 deselected in 1.79s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_supervisor.py::test_the_hook_leads_a_named_line_with_its_name tests/test_factory_decisions.py::test_tell_clashes_only_on_an_id_at_a_lines_start 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E       ValueError: '- S2 #1: Build the newer milestones' is not in list
    E       AssertionError: {'change': '008-reopen-drafts', 'to': 'direction', 'refusals': ["R2 is in decisions.md already, in a line tell doesn't read: fix it"]}
    E       assert (1 == 0)
    2 failed in 8.77s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_supervisor.py::test_the_hook_leads_a_named_line_with_its_name tests/test_factory_decisions.py::test_tell_clashes_only_on_an_id_at_a_lines_start 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: After a context summary, read <path-to-clone>/.claude/worktrees/504-hook-names-and-tell-clash/plugins/factory/prompts/orienting.md again.
    E         Your open instructions, ranked first:
    E         - S2 #1: build 288's milestones
    E         then the rest
    E         - S1: no name here
    E
    E       assert '- S2 #1: Build the newer milestones' in ['After a context summary, read <path-to-clone>/.claude/worktrees/504-hook-names-and-tell-clas...n.', 'Your open instructions, ranked first:', "- S2 #1: build 2
    E           AssertionError: {'change': '008-reopen-drafts', 'to': 'direction', 'id': 'R1', 'words': 'Three.', ...}
    E           assert (0 == 1)
    2 failed in 0.63s

### Call 13

Command:
    git grep -n "instruct --hook\|in decisions.md already\|would clash" -- README.md docs plugins/factory/README.md plugins/factory/skills plugins/factory/prompts | head
Exit: 0
Output:
    docs/FEATURES.md:83:- **`orienting`**: the supervisor's own prompt, `plugins/factory/prompts/orienting.md`, which the build and land skills name and no agent is sent: what to read, the order of picks, one change or several, landing now or w
    docs/REFERENCE.md:2544:  one hook in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs `instruct --hook` after a
    plugins/factory/README.md:932:the factory's `hooks/hooks.json` runs `factory.py instruct --hook` at a session's start after a summary
    plugins/factory/prompts/orienting.md:225:(`instruct --hook`); then read the state afresh, as *What to read* says, before saying where

### Call 14

Command:
    sed -n 2542,2548p docs/REFERENCE.md; sed -n 928,938p plugins/factory/README.md; sed -n 222,227p plugins/factory/prompts/orienting.md
Exit: 0
Output:
      context summary: it prints the path of `prompts/orienting.md` and the open lines into the
      session's context, writes nothing, and prints nothing inside an agent's session.
    - **Findings.** What an agent tells the person at once, asking nothing, is a `- FINDING: <text>`
      line in its reply. Any of the builder, a reviewer, the behaviour check or the arbiter may write
    instruction's how-to-check words), picks what comes next, weighs one change or several before a
    seed or an intent and landing now or waiting, and gives
    you an update after every turn that did work, in three parts: your ranked instructions, where
    things stand, and what's next for you. A context summary cuts a skill's text, so the one hook in
    the factory's `hooks/hooks.json` runs `factory.py instruct --hook` at a session's start after a summary
    (the `compact` matcher): it prints the file's path and the open instructions, ranked first, into
    the session's context, writes nothing, and prints nothing inside an agent's own session.

    **A direction that adds scope becomes a requirement.** At Tier 2, a direction that asks for what no
    numbered requirement covers is something the reviewers can't check. The builder raises it as a
    blocking decision whose first option is `add a requirement: <the requirement, worded to be

    A context summary cuts the skills' text, and this file's with it. After one, read this file again
    before the next update, with the open instructions the factory's hook prints after the summary
    (`instruct --hook`); then read the state afresh, as *What to read* says, before saying where
    anything stands.

### Call 15

Command:
    uv run --group dev pytest -q tests/test_supervisor.py tests/test_factory_decisions.py -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 28%]
    ........................................................................ [ 56%]
    ........................................................................ [ 85%]
    .....................................                                    [100%]
    253 passed in 12.91s

### Call 16

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_supervisor.py tests/test_factory_decisions.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_supervisor.py tests/test_factory_decisions.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted

### Call 17

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py tests/test_factory_agent.py -k tell -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 0.81s

### Call 18

Command:
    grep -n "Nits taken in" scripts/*.py plugins/factory/scripts/*.py | head -5
Exit: 0
Output:
    scripts/sdlc.py:3546:    a `Nits taken in:` or held `Retire` line (`taken_by`, `_nit_claims()`), else null. None when
    scripts/sdlc.py:10983:# `Nits taken in:` line (`TAKEN_RE`) in one of these sections. Copies of `factory.py`'s reader
    scripts/sdlc.py:10988:# An indented line that starts a list item of its own: never a `Nits taken in:` line's wrap.
    scripts/sdlc.py:10993:    """The text of `text`'s `Nits taken in:` lines after the colon, each with the lines that
    scripts/sdlc.py:11020:    """Those of `ids` the change in `folder` takes in, by id on a `Nits taken in:` line

