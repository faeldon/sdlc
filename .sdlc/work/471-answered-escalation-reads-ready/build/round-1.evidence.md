# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 01f9b9aa-f8e6-45a9-82dd-c083d95d22c2
Task: build

### Call 1

Command:
    ls .sdlc/work/471-answered-escalation-reads-ready && cat .sdlc/work/471-answered-escalation-reads-ready/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    465 left it, gets one sentence where it lists what escalates: a ticked line is answered, and no
    reason. Tests in `tests/test_board.py`,
    `tests/test_sdlc.py` and the factory's decision tests.

    ## Constraints

    - `verdicts` decides from the rounds alone; nothing here makes it read a new file.
    - `factory_records.py`'s copies of `factory.py`'s parsing stay pinned (`tests/test_modules.py`).
    - A ledger written before this change still reads: an old `finding` line `none.` already ticked
      stays as it is.
    - The approver's prompt is the only agent text that changes.

    ## Open questions

    - Should an approver reason naming a ticked `D<n>` be refused as unread by `verdicts`, so the run
      mends it, rather than only read as ready afterwards? This change takes the reading only.
    ?? .sdlc/work/471-answered-escalation-reads-ready/
    998d9f9e Close 467-fewer-files-per-test
    8e8f1855 Each test writes fewer files: an empty git template for every repo the suite makes, and a shared template repo only where it pays
    c3b92ea4 Close 466-gate-scratch-folder

### Call 2

Command:
    grep -n "FINDING_RE\|def raised_findings" -n plugins/factory/scripts/factory.py | head; grep -n "def reading\|FINDING\|D<n>\|_REF\|def needs_of" scripts/factory_records.py scripts/sdlc.py | head -40
Exit: 0
Output:
    scripts/sdlc.py:2111:            wrong.append(f"pass must be one of {'|'.join(FINDING_PASSES)}, got {pass_!r}")
    scripts/sdlc.py:2125:        if "By" in fields and fields["By"] not in FINDING_BY:
    scripts/sdlc.py:2126:            wrong.append(f"By must be one of {'|'.join(FINDING_BY)}, got {fields['By']!r}")
    scripts/sdlc.py:2128:            problems += [f"{FINDINGS}: {ident}: {w}" for w in wrong]
    scripts/sdlc.py:2131:            {"id": ident, "rank": FINDING_RANKS[rank], "pass": pass_, "title": title.strip(),
    scripts/sdlc.py:2151:    counts = {r: sum(e["rank"] == r for e in entries) for r in FINDING_RANKS.values()}
    scripts/sdlc.py:2152:    passes = {p: sum(e["pass"] == p for e in entries) for p in FINDING_PASSES}
    scripts/sdlc.py:2156:              for p in FINDING_PASSES}  # fmt: skip
    scripts/sdlc.py:2258:ISSUE_REF_RE = re.compile(r"^#(\d+)$")
    scripts/sdlc.py:2269:        m = ISSUE_REF_RE.match(part.strip())
    scripts/sdlc.py:3788:    counts = {r: sum(e["rank"] == r for e in own) for r in FINDING_RANKS.values()}
    scripts/sdlc.py:6158:            f"⚠  {path.name}/{FINDINGS} has {len(unanswered)} finding(s) still open or proposed "
    scripts/sdlc.py:6168:            f"⚠  {path.name}/{FINDINGS}: {', '.join(unfixed)} approved for fixing but not `fixed` "
    scripts/sdlc.py:6180:            f"⚠  {path.name}/{FINDINGS}: the rerun raised {', '.join(new)}, after the question "
    scripts/sdlc.py:6190:            f"⚠  {path.name} touches a sensitive path, and its {FINDINGS} doesn't say whether the "
    scripts/sdlc.py:6206:            f"⚠  {path.name}'s {FINDINGS} doesn't say whether {_and(unsaid)} ran, and "
    scripts/sdlc.py:6220:            f"⚠  {path.name} {what}, and its {FINDINGS} doesn't say whether "
    scripts/sdlc.py:6955:RESOLVE_REFS = ("start", "aside", "end", "pending")
    scripts/sdlc.py:7127:    `refs/sdlc/end/<branch>` (`RESOLVE_REFS`). Ship's side file for it is
    scripts/sdlc.py:7155:    ref = {kind: _resolve_ref(kind, branch) for kind in RESOLVE_REFS}

### Call 3

Command:
    sed -n 3720,3775p plugins/factory/scripts/factory.py; sed -n 80,130p scripts/factory_records.py; sed -n 830,960p scripts/factory_records.py
Exit: 0
Output:
    PATCH_RECORDS = {
        "ask": "build/patch-{k}.ask.md", "report": "build/patch-{k}.md",
        "gate": "build/patch-{k}.gate.md", "done": "build/patch-{k}.done.md",
        "stop": "build/patch-{k}.stop.md", "snapshot": "build/patch-{k}.snapshot",
        "amended": "build/patch-{k}.amended", "fixes": "build/patch-{k}.fixes",
        "reviews": "reviews/patch-{k}",
    }  # fmt: skip


    def unfenced_lines(text: str) -> Iterator[str]:
        """Each line of `text` outside a fenced code block: a copy of `factory.py`'s, pinned."""
        fence = None
        for line in text.splitlines():
            m = FENCE_MARK_RE.match(line)
            if fence:
                if (
                    m
                    and m.group(1)[0] == fence[0]
                    and len(m.group(1)) >= len(fence)
                    and not m.group(2).strip()

### Call 4

Command:
    grep -n "def needs_of" scripts/sdlc.py
Exit: 0
Output:
    7636:def needs_of(rec: dict) -> list[str]:

### Call 5

Command:
    sed -n 7560,7760p scripts/sdlc.py; grep -n "^def reasons" -A40 scripts/factory_records.py
Exit: 0
Output:
    778-
    779-def look_risk(line: str, rest: list[str]) -> dict | None:
    780-    """A look's risk, `{"severity", "breaks"}`, or None: a copy of `factory.py`'s, pinned."""
    781-    indent = len(line) - len(line.lstrip())
    782-    for i, text in enumerate(rest):
    783-        if not text.strip():
    784-            continue
    785-        if len(text) - len(text.lstrip()) <= indent:
    786-            return None
    787-        m = RISK_RE.match(unwrapped(text))
    788-        if m:
    789-            if m.group(1).lower() not in RISK_WORDS:
    790-                return None
    791-            more, _ = question_lines(text, [unwrapped(x) for x in rest[i + 1 :]])
    792-            return {"severity": m.group(1).lower(), "breaks": " ".join([m.group(2), *more])}
    793-    return None
    794-
    795-
    796-def question_lines(line: str, lines: list[str]) -> tuple[list[str], int]:
    797-    """The lines `line` continues in, from `lines`, and how many it takes: a copy of

### Call 6

Command:
    grep -n "^def column" -A45 scripts/sdlc.py; grep -n "reading(" scripts/*.py plugins/factory/scripts/*.py | grep -v "def " | head -20
Exit: 0
Output:
    scripts/board.py:161:    stall = sdlc._stall_reading(home)
    scripts/board.py:470:    is the state read's `sdlc._stall_reading()`, one of its own when none is given."""
    scripts/board.py:540:        entry.update(sdlc.factory_records.card_reading(folder, problems, ledger))
    scripts/board.py:629:        lambda: (stall or sdlc._stall_reading(home))(folder, entry),
    scripts/factory_records.py:27:Two readers of the ledger sit side by side, as they were before they moved: `reading()`, what
    scripts/factory_records.py:28:`status` and `needs_of()` read, and `card_reading()`, a board card's. Merging them would change a
    scripts/factory_records.py:201:# `factory.py`'s, pinned (`tests/test_modules.py`), read by `card_reading()`.
    scripts/factory_records.py:830:    """Whether a ledger line is one an approver's round files, whose currency `reading()` checks:
    scripts/factory_records.py:852:    (`unbuilt()`), and `patch`, the newest patch round (`patch_reading()`), each read with the
    scripts/factory_records.py:924:    found["patch"] = patch_reading(folder, ledger)
    scripts/factory_records.py:929:# `tests/test_modules.py`, read by `unbuilt()` and `patch_reading()`.
    scripts/factory_records.py:1176:            p["id"] == m.group(2) for p in reading(folder)["pending"]
    scripts/factory_records.py:1302:        # decision (`reading()`, which gives the reconsider line while current); a finding asks
    scripts/factory_records.py:1303:        # nothing (378 R7), and `reading()` gives it.
    scripts/factory_records.py:1313:    # asks to reconsider the approach, as `status` reads them: `reading()` itself, so the card
    scripts/factory_records.py:1315:    read = reading(folder, ledger)
    scripts/factory_records.py:1316:    # The current reconsider line, as `reading()` gives it: pending while open, a decision line.
    scripts/factory_records.py:1443:    `UNRUN` note lists, or `no verdict`, as `card_reading()` reads each."""
    scripts/sdlc.py:4501:    (`factory_records.read_reading()`), or None; and `rules`, the note for a `claude` newer than
    scripts/sdlc.py:4528:        out["reading"] = records.read_reading(

### Call 7

Command:
    grep -n "^def answered" -A25 scripts/sdlc.py; sed -n 1290,1345p scripts/factory_records.py; grep -n "factory_records.reading\|records.reading\|\.reading(folder" scripts/sdlc.py | head
Exit: 0
Output:
        }  # fmt: skip


    def _round(
        folder: Path, kind: str, n: int, unrun: dict[str, str], problems: list[str],
        ledger: Path | None,
    ) -> dict:  # fmt: skip
        """One review round of `kind` (`round`, or a landing's `land`), as a card shows it: each
        reply's verdict and its changes (`UNRUN` for one the `UNRUN` note lists, one with no verdict
        a line added to `problems`), the arbiter's kept and dropped counts, whether its builder
        reported (`build/<kind>-<n>.md`), and its gate (`round_gate()`)."""
        path = folder / "reviews" / f"{kind}-{n}"
        reviews = {}
        for file in sorted(path.glob("*.md")):
            if file.name == VERIFIED:
                continue
            if f"reviews/{path.name}/{file.name}" in unrun:
                reviews[file.stem] = {"verdict": "UNRUN", "changes": 0}
                continue
    14220:            factory_records.reading(folder, ledger)

### Call 8

Command:
    sed -n 14200,14240p scripts/sdlc.py; grep -n "ESCALATED\|ticked\|escalat" plugins/factory/agents/approver.md | head -40
Exit: 0
Output:
    26:never the person's word. Read it as one line beside D<m>, the default that replaced it. A ticked
    47:find code or a test for; a blocking decision in `decisions.md` still unticked; a default you
    48:escalate (below), since the build rests on an assumption only the person can decide before it
    63:**Information is no reason to escalate.** An ESCALATE carries only choices the person makes. What
    70:look. What escalates still escalates: an open Critical or High finding, a disagreement, a
    88:  and the person's yes there confirms it. It is never ticked on your word.
    89:- `- ESCALATED: D<n>: <why only the person can decide>` when the person must decide it before
    94:A default with no line counts as escalated. Your decision may be READY when every open default
    95:is SETTLED or CONFIRM and nothing else would escalate; it is ESCALATE while any default is
    96:escalated. Never settle a blocking line, or a default about scope, policy, cost, a destructive
    99:intent `closes:` an issue: the prompt says when, and then each default is SETTLED or ESCALATED. A
    100:READY resting on a default it may not carry is asked again, once. When in doubt, escalate it.
    119:- **Decisions to confirm**, one line each: every unticked blocking decision by its id (`D2`),
    120:  then each open default's `- SETTLED:`, `- CONFIRM:` or `- ESCALATED:` line (above).
    121:- **Every other reason you escalate for**, when the decision is ESCALATE. Every reason you
    122:  escalate for is a line of its own, with its kind, which says how it clears without a rebuild:
    123:  - `- ESCALATED: gate: <why>` for something a green `[commands] check` on the change would show is
    126:  - `- ESCALATED: look: <what to look at> — <why>` for anything else the person must decide: a
    145:  `- SHOWN: <what> — <why it is worth seeing>`. Information only, never a reason to escalate and
    156:- **Each undone item's disposition**, one line per unticked `- [ ]` item in `notes.md`, its text

### Call 9

Command:
    sed -n 18,75p plugins/factory/agents/approver.md
Exit: 0
Output:
    the person's own answer in `decisions.md` (`→ decided:`) settles, built as they approved it, is
    named under *For the person at ship*, with no ledger line and no ESCALATE on that ground alone.
    Only the person's approval covers it: a settled or assumed default never does. A Critical or High
    finding still open, a disagreement, a departure from the spec, a requirement with neither a test
    that would fail without it nor a `checks.md` check that proves it (only a revert could fail it), a
    destructive operation and a secret stay looks, whatever the spec says. A requirement a sound
    `checks.md` section proves has its test: no look and no ESCALATE on that ground.

    **Information is no reason to escalate.** An ESCALATE carries only choices the person makes. What
    they need only see (a question's wording to read, where a reading comes from, a cause written up
    with no fix, a test that leans on the session's settings) never makes the decision ESCALATE: give
    it on the decision, READY or ESCALATE, as a `- SHOWN:` line (below), which the landing shows and
    its yes records as seen. An open finding of any severity is never a SHOWN line: it is a look the
    person decides, to accept as built, file in the register or send back for a fix. A check only the
    person can run is a `- PERSON:` line (below), shown by the landing as a person's step, never a
    look. What escalates still escalates: an open Critical or High finding, a disagreement, a
    departure from the spec, a requirement with no test that would fail without it, a destructive
    operation, a secret, or a published interface the person hasn't approved.

    When in doubt, ESCALATE: a person's minute is cheaper than a wrong change on `main`.

### Call 10

Command:
    grep -n "raised_findings\|FINDING_RE" plugins/factory/scripts/*.py scripts/*.py tests/*.py plugins/factory/tests/*.py 2>/dev/null | grep -v "sdlc.py:19\|sdlc.py:20\|sdlc.py:21" | head -30; ls plugins/factory/tests 2>/dev/null | head
Exit: 0
Output:
    (eval):1: no matches found: plugins/factory/tests/*.py

### Call 11

Command:
    grep -rn "raised_findings\|FINDING_RE\b" --include=*.py . | grep -v "^./scripts/sdlc.py" | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:496:# A finding in an agent's reply, read where `- DECISION:` lines are (`raised_findings()`).
    plugins/factory/scripts/factory.py:497:FINDING_RE = re.compile(r"^\s*- FINDING:\s*(.+?)\s*$")
    plugins/factory/scripts/factory.py:3733:def raised_findings(folder: Path) -> list[tuple[str, str]]:
    plugins/factory/scripts/factory.py:3742:            m = FINDING_RE.match(line)
    plugins/factory/scripts/factory.py:3747:                (j for j, x in enumerate(rest) if FINDING_RE.match(x) or RAISED_RE.match(x)),
    plugins/factory/scripts/factory.py:4081:    for source, text in raised_findings(folder):
    scripts/sdlc.py:1941:FINDING_RE = re.compile(r"^##\s+F(\d+)\.\s*\[([^\]]+)\]\s*\[([^\]]+)\]\s*(.+)$")
    scripts/sdlc.py:2098:        m = FINDING_RE.match(heading)

### Call 12

Command:
    sed -n 4060,4100p plugins/factory/scripts/factory.py; grep -rln "FINDING:" tests | head; grep -n "findings\b" plugins/factory/scripts/factory.py | grep -in "verdict" | head
Exit: 0
Output:
            found.add(text)
            added.append(f"D{len(ledger) + 1}")
            ledger.append(
                {"id": added[-1], "source": source, "kind": "finding", "text": text}
                | {"decided": False, "open": True, "answer": None, "current": True}
                | {"superseded_by": None, "settled": None, "options": [], "why": None}
            )
            new_lines.append(f"- [ ] {added[-1]} ({source}, finding): {text}\n")
        settles, escalated, confirms = approver_weighing(folder)
        # A CONFIRM marks nothing: its line stays open, assumed, for the landing's yes. An id given two
        # of SETTLED, ESCALATED and CONFIRM is named twice.
        weighed, settled, unsettled = set(escalated) | set(confirms), [], []
        for target in sorted(set(escalated) & set(confirms), key=lambda t: int(t[1:])):
            unsettled.append({"id": target, "why": f"{target} is named twice in decision.md"})
        for target, reason in settles:
            entry = next((d for d in ledger if d["id"] == target), None)
            if target in weighed:
    tests/test_factory_docs.py
    tests/test_factory_decisions.py
    tests/test_factory_loop.py

### Call 13

Command:
    grep -n "FINDING:" tests/test_factory_decisions.py tests/test_factory_loop.py | head -20; grep -n "def test.*finding" tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_board.py tests/test_sdlc.py | head -30
Exit: 75
Output:
    471-answered-escalation-reads-ready: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 14

Command:
    grep -n "def test.*finding" tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_board.py tests/test_sdlc.py | head -30
Exit: 0
Output:
    tests/test_factory_decisions.py:2888:def test_findings_are_filed_once_in_every_shape(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:2917:def test_tell_ticks_an_open_finding_and_refuses_any_other_line(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:2945:def test_the_landing_reads_an_unread_finding_as_no_decision(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_decisions.py:2964:def test_an_escalation_never_lists_a_finding_as_its_reason(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:2978:def test_ask_lists_open_findings(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:870:def test_a_finding_takes_its_tagged_pass_else_its_roles(role, text, found) -> None:
    tests/test_factory_loop.py:968:def test_carry_writes_each_agent_finding_once_by_its_role(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1335:def test_carry_rewrites_only_the_agents_findings(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2506:def test_an_open_finding_stops_nothing(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2521:def test_verdicts_lists_open_findings_beside_any_step(tmp_path, capsys) -> None:
    tests/test_board.py:4978:def test_a_finding_is_neither_pending_nor_assumed_in_any_reader(tmp_path) -> None:
    tests/test_board.py:5265:def test_a_cards_findings_never_print_an_object() -> None:
    tests/test_sdlc.py:3777:def test_an_open_finding_is_a_need_at_build_and_test(fields, needs) -> None:

### Call 15

Command:
    sed -n 2870,2980p tests/test_factory_decisions.py; sed -n 2500,2545p tests/test_factory_loop.py
Exit: 0
Output:
        _build_report(root, 1, FINDING_LINE)
        _run(capsys, factory.cmd_decisions, root, "008")
        want = [{"id": "D1", "source": "builder round 1", "text": FINDING_LINE[11:].strip()}]
        out = _verdicts(root, capsys)
        assert (out["next"], out["findings"]) == ("review", want), out
        _review(root, 1, "code", "VERDICT: PASS")
        review = folder / "reviews" / "round-1" / "code.md"
        review.write_text(review.read_text() + "- DECISION: [blocking] Keep drafts forever?\n")
        _run(capsys, factory.cmd_decisions, root, "008")
        out = _verdicts(root, capsys)
        assert (out["next"], out["findings"]) == ("decide", want), out
        _git(root, "commit", "-q", "--allow-empty", "-m", "an agent committed")
        out = _verdicts(root, capsys, head="0000000")
        assert (out["next"], out["findings"]) == ("stop", want), out
        ledger = folder / "decisions.md"
        ledger.write_text(ledger.read_text().replace("- [ ] D1", "- [x] D1"), encoding="utf-8")
        assert _verdicts(root, capsys)["findings"] == []


    # ---------------------------------------------------------------- a requirement added (378)

### Call 16

Command:
    sed -n 3740,3800p tests/test_sdlc.py; grep -n "read the escalation" tests/*.py | head -20
Exit: 0
Output:
        rec = _rec(findings=FINDINGS, mode="factory") | fields
        got = sdlc.needs_of(rec)
        assert got == needs, got
        assert ("read finding D6" in got) == (fields["stage"] != "shipped")
        if got:
            assert sdlc.column(rec | {"needs": got}) == "needs-you"
        assert not sdlc.answered(rec)
        step = sdlc.decide_step(rec | {"id": "008", "needs": got})
        assert (step is not None) == (fields["stage"] == "test"), step
    tests/test_board.py:1477:    assert cards["022-esc-by-hand"]["needs"] == ["read the escalation"], "107 R9: no ledger"
    tests/test_board.py:2060:    assert card["needs"] == ["reconsider the approach", "read the escalation"], "not filed yet"
    tests/test_board.py:2115:    assert card["needs"] == ["read the escalation"], card
    tests/test_board.py:4118:    assert _cards(repo)["030-draft-ship"]["needs"] == ["read the escalation"]
    tests/test_board.py:6521:     "flag", "Escalated · read the escalation"),
    tests/test_sdlc.py:3127:    assert sdlc.needs_of(rec) == ["read the escalation"] and sdlc.answered(rec) is False
    tests/test_sdlc.py:3162:    assert sdlc.needs_of(_rec(**esc)) == ["read the escalation"]
    tests/test_sdlc.py:3164:        "reconsider the approach", "read the escalation",
    tests/test_sdlc.py:3401:        ({"reconsider": True}, ["reconsider the approach", "read the escalation"]),
    tests/test_sdlc.py:3410:        ({"reasons": [UNFILED], "looks": []}, ["read the escalation"]),
    tests/test_sdlc.py:3411:        ({}, ["read the escalation"]),

### Call 17

Command:
    sed -n 3380,3440p tests/test_sdlc.py; sed -n 2080,2130p tests/test_board.py
Exit: 0
Output:
        folder = _escalated(repo, "045-esc-settled", "test", commit=["src/settled.py"])
        _write(folder / "decisions.md", WEIGHED.split("- [ ] D2")[0])
        card = _cards(repo)["045-esc-settled"]
        assert (card["ledger_lines"], card["answered"]) == (0, False), card
        assert card["needs"] == ["read the escalation"], card


    @pytest.mark.portable
    def test_a_malformed_open_line_keeps_the_escalation(repo) -> None:
        """R6: an open box the ledger can't read is a problem, never an answer."""
        folder = _escalated(repo, "041-esc-garbled", "test", commit=["src/garbled.py"])
        _write(folder / "decisions.md", TICKED + "- [ ] D3 which store, blocking?\n")
        card = _cards(repo)["041-esc-garbled"]
        line = "decisions.md: an open line that doesn't read as a decision"
        assert card["problems"] == [line] and card["column"] == "needs-you"
        assert card["needs"] == [f"fix: {line}"] and card["answered"] is False


    @pytest.mark.portable
    def test_a_written_spec_at_plan_needs_the_person(repo) -> None:

### Call 18

Command:
    grep -n "^def _escalated\b" -A30 tests/test_board.py; grep -n "^TICKED" -A6 tests/test_board.py; grep -n "^def _cards" -A12 tests/test_board.py
Exit: 0
Output:
    2028:TICKED = (
    2029-    "# Decisions\n\n"
    2030-    "- [x] D1 (code round 1, blocking): keep drafts 30 days? → decided: 30\n"
    2031-    "- [x] D2 (builder round 1, default): page at 50 → decided: 50\n"
    2032-    "- [x] R1 (person, restart): try the other store\n"
    2033-)
    2034-
    131:def _cards(root: Path) -> dict[str, dict]:
    132-    return {c["change"]: c for c in board.state(root)["changes"]}
    133-
    134-
    135-@pytest.mark.portable
    136-def test_every_open_change_is_on_the_board_with_its_next_step(repo) -> None:
    137-    cards = _cards(repo)
    138-    assert list(cards) == ["001-reopen-drafts", "002-draft-history", "003-draft-export",
    139-                           "004-draft-purge"], "a shipped change is not open"  # fmt: skip
    140-    one, two = cards["001-reopen-drafts"], cards["002-draft-history"]
    141-    assert (one["tier"], one["stage"], one["mode"], one["column"]) == (
    142-        1,
    143-        "plan",

### Call 19

Command:
    grep -n "■ Ready" tests/*.py | head; grep -n "^def _status\b\|^def _status_text\|def _sections" tests/test_board.py tests/test_sdlc.py | head
Exit: 0
Output:
    tests/test_board.py:3677:    for old in ("■ Open changes", "■ Shipped", "■ Ready to close", "■ What needs me"):
    tests/test_sdlc.py:3693:    building = out.split("■ Building", 1)[1].split("■ Ready", 1)[0]
    tests/test_board.py:2150:def _status(root: Path, monkeypatch, capsys) -> tuple[str, dict]:
    tests/test_board.py:3557:def _sections(out: str) -> dict[str, list[str]]:
    tests/test_sdlc.py:3673:def _status_text(root: Path, capsys, monkeypatch) -> str:

### Call 20

Command:
    sed -n 2034,2080p tests/test_board.py; sed -n 2150,2175p tests/test_board.py; sed -n 3550,3580p tests/test_board.py
Exit: 0
Output:
        found: dict[str, list[str]] = {}
        name = None
        for line in out.splitlines():
            if line.startswith("■ "):
                name = line[2:].split(":", 1)[0]
                found[name] = []
            elif name is not None:
                found[name].append(line)
        return found


    def _placed(out: str) -> dict[str, str]:
        """Each change id `status` lists under a board state, and that state's heading."""
        return {
            m.group(1): head
            for head, lines in _sections(out).items()
            if head in (*STATES, "Needs you")
            for m in map(re.compile(r"^    (\d{3,})  ").match, lines)
            if m
        }

### Call 21

Command:
    grep -n "^def _build_report\|^def _verdicts\|^def _run\b\|^def _change\b\|^from\|^import" tests/test_factory_decisions.py | head -20
Exit: 75
Output:
    471-answered-escalation-reads-ready: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 22

Command:
    grep -n "^def _build_report\|^def _verdicts\|^def _run\b\|^def _change\b\|^from\|^import" tests/test_factory_decisions.py | head -20
Exit: 0
Output:
    9:from __future__ import annotations
    11:import json
    12:import re
    13:from pathlib import Path
    15:import pytest
    16:from factory_helpers import (

### Call 23

Command:
    sed -n 16,60p tests/test_factory_decisions.py
Exit: 0
Output:
        _verdicts,
        _verified,
        factory,
        needs_uv,
        said_calls,
        sdlc,
        slug_holding,
        unpathed,
    )

    # ---------------------------------------------------------------- decisions that are a person's


    def test_decisions_reach_the_ledger_once_with_stable_ids(tmp_path, capsys) -> None:
        root = _change(tmp_path)
        _build_report(root, 1, "- DECISION: [blocking] Keep drafts 30 days or forever? Recommend 30.\n")
        _review(root, 1, "security", "VERDICT: PASS", "")
        review = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "security.md"
        review.write_text(review.read_text() + "- DECISION: [default] Log the draft id? Assuming no.\n")
        code, out = _run(capsys, factory.cmd_decisions, root, "008")

### Call 24

Command:
    uv run --group dev pytest tests/test_factory_decisions.py::test_a_none_finding_files_nothing -q
Exit: 1
Output:
            none; a real finding beside them is still filed."""
            root = _change(tmp_path)
            folder = root / ".sdlc" / "work" / NAME
            nothing = "- FINDING: none\n- FINDING: None.\n- FINDING: - none\n- FINDING: \n"
            _build_report(root, 1, nothing + FINDINGS.splitlines(keepends=True)[0])
            _review(root, 1, "ux", "VERDICT: PASS")
            review = folder / "reviews" / "round-1" / "ux.md"
            review.write_text(review.read_text() + "`- FINDING: NONE`\n", encoding="utf-8")
            code, out = _run(capsys, factory.cmd_decisions, root, "008")
    >       assert code == 0 and out["added"] == ["D1"], out
    E       AssertionError: {'change': '008-reopen-drafts', 'decisions': [{'id': 'D1', 'source': 'builder round 1', 'kind': 'finding', 'text': 'no... round 1', 'kind': 'finding', 'text': 'NONE', ...}], 'added': ['D1', 'D2', 'D3', 'D4', 'D5', 'D
    E       assert (0 == 0 and ['D1', 'D2', ...', 'D5', 'D6'] == ['D1']
    E
    E         Left contains 5 more items, first extra item: 'D2'
    E         Use -v to get more diff)

    tests/test_factory_decisions.py:2928: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_a_none_finding_files_nothing - A...
    1 failed in 4.84s

### Call 25

Command:
    uv run --group dev pytest tests/test_factory_decisions.py::test_a_none_finding_files_nothing tests/test_factory_decisions.py::test_findings_are_filed_once_in_every_shape -q
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.52s

### Call 26

Command:
    uv run --group dev pytest tests/test_sdlc.py::test_needs_of_an_escalation_by_its_reasons -q
Exit: 75
Output:
    471-answered-escalation-reads-ready: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 27

Command:
    uv run --group dev pytest tests/test_sdlc.py::test_needs_of_an_escalation_by_its_reasons -q
Exit: 1
Output:
            ids=["ledger", "reconsider", "look", "seen", "gate", "gate-green", "gate-stale", "gate-red",
                 "all", "unfiled", "old-decision", "ticked", "refs-ticked", "refs-one-open",
                 "refs-open", "refs-reconsider", "refs-unfiled", "refs-gate"],
        )  # fmt: skip
        def test_needs_of_an_escalation_by_its_reasons(fields, needs) -> None:
            """145 R9: an ESCALATE at `test` needs what its ledger and its reasons still hold, a gate
            reason cleared only by a current green hand gate; one that needs nothing is answered. 471: an
            escalation whose only reasons name ledger lines (`refs`) all ticked needs nothing more; one
            naming a line still open, or missing (never ticked), still needs reading."""
            rec = _rec(stage="test", decision="ESCALATE") | fields
    >       assert sdlc.needs_of(rec) == needs
    E       AssertionError: assert ['read the escalation'] == []
    E
    E         Left contains one more item: 'read the escalation'
    E         Use -v to get more diff

    tests/test_sdlc.py:3433: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_sdlc.py::test_needs_of_an_escalation_by_its_reasons[refs-ticked]
    1 failed, 17 passed in 0.81s

### Call 28

Command:
    uv run --group dev pytest tests/test_sdlc.py::test_needs_of_an_escalation_by_its_reasons -q
Exit: 1
Output:
            ids=["ledger", "reconsider", "look", "seen", "gate", "gate-green", "gate-stale", "gate-red",
                 "all", "unfiled", "old-decision", "ticked", "refs-ticked", "refs-one-open",
                 "refs-open", "refs-reconsider", "refs-unfiled", "refs-gate"],
        )  # fmt: skip
        def test_needs_of_an_escalation_by_its_reasons(fields, needs) -> None:
            """145 R9: an ESCALATE at `test` needs what its ledger and its reasons still hold, a gate
            reason cleared only by a current green hand gate; one that needs nothing is answered. 471: an
            escalation whose only reasons name ledger lines (`refs`) all ticked needs nothing more; one
            naming a line still open, or missing (never ticked), still needs reading."""
            rec = _rec(stage="test", decision="ESCALATE") | fields
    >       assert sdlc.needs_of(rec) == needs
    E       AssertionError: assert ['reconsider the approach'] == ['reconsider ...e escalation']
    E
    E         Right contains one more item: 'read the escalation'
    E         Use -v to get more diff

    tests/test_sdlc.py:3433: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_sdlc.py::test_needs_of_an_escalation_by_its_reasons[refs-reconsider]
    1 failed, 17 passed in 0.31s

### Call 29

Command:
    uv run --group dev pytest tests/test_sdlc.py::test_needs_of_an_escalation_by_its_reasons -q
Exit: 0
Output:
    ..................                                                       [100%]
    18 passed in 0.42s

### Call 30

Command:
    uv run --group dev pytest tests/test_board.py::test_an_escalation_on_answered_lines_is_ready -q
Exit: 1
Output:
            ticked is Ready on the board and under `■ Ready` in `status`; one naming a line still open,
            or one the ledger lacks, still needs the person."""
            folder = _escalated(repo, "046-esc-finding", "test", commit=["src/finding.py"])
            _write(folder / "decisions.md", FINDING_SEEN)
            _write(
                folder / "decision.md",
                "DECISION: ESCALATE\n\n- `- ESCALATED: D1: the ux reviewer's finding is unread`\n",
            )
            card = _cards(repo)["046-esc-finding"]
    >       assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True), card
    E       AssertionError: {'change': '046-esc-finding', 'id': '046', 'slug': 'esc-finding', 'title': '046 — esc-finding', ...}
    E       assert ('needs-you',...tion'], False) == ('ready', [], True)
    E
    E         At index 0 diff: 'needs-you' != 'ready'
    E         Use -v to get more diff

    tests/test_board.py:2104: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_an_escalation_on_answered_lines_is_ready - A...
    1 failed in 7.92s

### Call 31

Command:
    uv run --group dev pytest tests/test_board.py::test_an_escalation_on_answered_lines_is_ready -q
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 2.27s

### Call 32

Command:
    tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A ledger line already ticked, a finding'"'"'s included, is answered: it is no reason to escalate'
Exit: 75
Output:
    471-answered-escalation-reads-ready: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 33

Command:
    tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A ledger line already ticked, a finding'"'"'s included, is answered: it is no reason to escalate'
Exit: 0
Output:
    (Bash completed with no output)

### Call 34

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/factory.py tests/test_sdlc.py tests/test_board.py tests/test_factory_decisions.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/factory.py tests/test_sdlc.py tests/test_board.py tests/test_factory_decisions.py
Exit: 1
Output:
    E501 Line too long (102 > 100)
        --> scripts/sdlc.py:7640:101
         |
    7638 |     `id`, `tier`, `problems`, `stopped`, `mending` (`factory_records.mending()`), `parked` and
    7639 |     `now` (a park and the caller's clock, as stamps), `land_stop`, `decision`, `reconsider`,
    7640 |     `pending`, `assumed`, `ledger_lines`, `reasons`, `refs`, `looks`, `gate` (the hand gate's record),
         |                                                                                                     ^^
    7641 |     `spec_filled`, `shipping` (`shipping_of()`) and `loop_idle` (a train landing in flight while
    7642 |     no process holds the train's run lock, `train_run_held()`, 401). The one place the rules
         |

    Found 1 error.

### Call 35

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/factory.py tests/test_sdlc.py tests/test_board.py tests/test_factory_decisions.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/factory.py tests/test_sdlc.py tests/test_board.py tests/test_factory_decisions.py
Exit: 1
Output:
    E501 Line too long (105 > 100)
        --> scripts/sdlc.py:7641:101
         |
    7639 |     `now` (a park and the caller's clock, as stamps), `land_stop`, `decision`, `reconsider`,
    7640 |     `pending`, `assumed`, `ledger_lines`, `reasons`, `refs`, `looks`, `gate` (the hand gate's
    7641 |     record), `spec_filled`, `shipping` (`shipping_of()`) and `loop_idle` (a train landing in flight while
         |                                                                                                     ^^^^^
    7642 |     no process holds the train's run lock, `train_run_held()`, 401). The one place the rules
    7643 |     live, so the board and `status` can't disagree; it reads nothing itself, the clock included.
         |

    Found 1 error.

### Call 36

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/factory.py tests/test_sdlc.py tests/test_board.py tests/test_factory_decisions.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/factory.py tests/test_sdlc.py tests/test_board.py tests/test_factory_decisions.py
Exit: 0
Output:
    All checks passed!
    6 files already formatted

### Call 37

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 471
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/471-answered-escalation-reads-ready/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 38

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/agents/approver.md
     M plugins/factory/scripts/factory.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_factory_decisions.py
     M tests/test_sdlc.py
    ?? .sdlc/work/471-answered-escalation-reads-ready/
    998d9f9e Close 467-fewer-files-per-test

