# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e10d43bf-1906-4faa-9998-f69add4793d3
Task: build

### Call 1

Command:
    ls .sdlc/work/483-slow-gate-step-done-is-not-unbuilt && cat .sdlc/work/483-slow-gate-step-done-is-not-unbuilt/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    `unbuilt_answers()` (456) doesn't know that. It counts every decided blocking line whose answer is neither the kept default nor `confirmed` as a changed answer, unbuilt until a later builder round or a done patch round writes `- BUILT:` for

    ## Outcome

    - A `Before the slow gate:` line answered `done` or `not needed` is never in `unbuilt_answers()`, nor in `factory_records.py`'s `unbuilt()`: `ask --answered` names what the other lines call for (`ship` when nothing else is open), the landin
    - A `Before the slow gate:` line answered in the person's own words (neither option) is still a changed answer, built as a direction, and cleared by a `- BUILT:` line as now.
    - Every other line reads as it does today.
    - A test of each case, in `factory.py` and in core's copy, each failing on today's code, and `tests/test_modules.py`'s pin between the two still holds.

    ## Adds or removes

    It adds no command, key or record: one case in the rule both copies share. Removing the line's blocking kind instead would lose the stop the slow gate needs before it runs.

    ## Approach

    In `unbuilt_answers()`, skip a line whose text starts with `BEFORE_BUILD_TEXT` and whose answer, version dropped, is exactly `done` or `not needed` (the two options `decisions` files it with; read them from where it builds them rather than
    ?? .sdlc/work/483-slow-gate-step-done-is-not-unbuilt/
    a163a36e File 2026-12-20-6
    393a2b25 Close 479-findings-never-hold-a-change
    cb91beb3 An informational finding never holds a change in Needs you; the landing lists it and its yes records it as seen

### Call 2

Command:
    grep -n "BEFORE_BUILD\|def unbuilt_answers\|not needed" plugins/factory/scripts/factory.py | head -40; grep -n "def unbuilt\|BEFORE_BUILD" scripts/factory_records.py; grep -n "unbuilt" tests/test_modules.py | head
Exit: 0
Output:
    3180:    line the person decided `done` or `not needed` (R18): it was done, or needed by nothing, before
    3189:        and BEFORE_BUILD_SETTLED_RE.match(d.get("answer") or "")
    3192:             if not (before and BEFORE_BUILD_TEXT + s in settled)]  # fmt: skip
    3205:    `raised_decisions()`'s shape: a blocking line, `BEFORE_BUILD_TEXT` and the step, from the
    3206:    builder's round that first names it, its options `done` and `not needed`. Its why names the
    3210:        {"option": "not needed", "notes": "the slow gate doesn't need it: the build goes on"},
    3215:            text = BEFORE_BUILD_TEXT + step
    4333:def unbuilt_answers(root: Path, folder: Path) -> list[dict]:
    4544:    if entry["text"].startswith(BEFORE_BUILD_TEXT):
    1020:def unbuilt(folder: Path, ledger: Path | None = None) -> list[dict]:
    2604:def test_unbuilt_copies_agree_on_a_look_fix(tmp_path, capsys) -> None:
    2605:    """465 R8: core's `unbuilt()` reads a look answered `fix:` as `factory.py`'s
    2606:    `unbuilt_answers()` does, before and after the patch round that builds it, with the records
    2614:    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    2615:    assert [u["id"] for u in records.unbuilt(folder)] == ["D1"]
    2617:    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder) == []
    2628:def test_core_reads_unbuilt_answers_as_the_factory_does(tmp_path, capsys, monkeypatch) -> None:
    2629:    """456 R4: `factory_records.unbuilt()` reads the R1, R2 and R28 fixtures as `factory.py`'s
    2630:    `unbuilt_answers()` does, with the records ledger; with none, no directed or answered record or
    2637:    records = _load("factory_records_unbuilt_pin", RECORDS_PY)

### Call 3

Command:
    sed -n 375,395p plugins/factory/scripts/factory.py; sed -n 3140,3230p plugins/factory/scripts/factory.py; sed -n 4300,4420p plugins/factory/scripts/factory.py; sed -n 4535,4555p plugins/factory/scripts/factory.py
Exit: 0
Output:
        (465 R12): an actionable look and the approach are the person's choice."""
        if entry["kind"] == "default":
            return KEPT_ANSWER, None
        if entry["kind"] == "look":
            return None, AUTOPILOT_LOOKS
        if is_reconsider(entry["source"], entry["kind"], entry["text"]):
            return None, AUTOPILOT_RECONSIDERS
        if entry["kind"] == "finding":
            return None, AUTOPILOT_FINDINGS
        if entry["text"].startswith(BEFORE_BUILD_TEXT):
            # Ticking `done` would say a step nobody ran was run (448 R17).
            return None, AUTOPILOT_PERSON
        if not entry["options"]:
            return None, f"{entry['id']} is blocking with no option recommended: it is the person's"
        answer = entry["options"][0]["option"]
        if UPGRADE_ANSWER_RE.match(answer):
            return None, AUTOPILOT_UPGRADES
        if MOVE_ANSWER_RE.match(answer):
            return None, AUTOPILOT_MOVES
        return answer, None

### Call 4

Command:
    sed -n 1,60p scripts/factory_records.py; grep -n "KEPT_ANSWER\|CONFIRMED\|answer_version" scripts/factory_records.py | head; sed -n 1000,1080p scripts/factory_records.py
Exit: 0
Output:
            if m.group(4) == "blocking" and approver_line(m.group(3), m.group(4), m.group(5)):
                continue  # the reconsider line: a restart or nothing, never built (R9)
            look = m.group(4) == "look"
            if look:
                words, _, answer = m.group(5).partition(DECIDED)
                if not (m.group(3) == newest and words.strip() in looked
                        and LOOK_FIX_RE.match(answer.strip())):  # fmt: skip
                    continue
            elif m.group(4) not in ("blocking", "default"):
                continue
            rest, _, settled = m.group(5).partition(SETTLED)
            rest, robot, answer = rest.partition(DECIDED_AUTOPILOT)
            if not robot:
                rest, _, answer = rest.partition(DECIDED)
            rest, _, by = rest.partition(SUPERSEDED)
            if by.strip() or settled.strip():
                continue
            words = answer.strip()
            if v := VERSION_RE.match(words):
                words = v.group(1)

### Call 5

Command:
    sed -n 1080,1110p scripts/factory_records.py; grep -n "def test_every_shared_name_is_the_factorys" -A40 tests/test_modules.py | head -60; sed -n 2600,2700p tests/test_modules.py
Exit: 0
Output:
        ledger = Path(factory._slot_dir(root)) / factory.RECORDS_LEDGER
        assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
        assert [u["id"] for u in records.unbuilt(folder, ledger)] == ["D3"]

        ask = factory.patch_path(folder, 1, "ask")
        ask.write_text("ANSWER: D3\n", encoding="utf-8", newline="\n")
        assert records.patch_reading(folder, ledger) is factory.patch_state(root, folder) is None
        factory._vouch(root, folder, ask, "ANSWER: D3\n")
        assert records.patch_reading(folder, ledger) == factory.patch_state(root, folder)
        assert factory.patch_state(root, folder)["state"] == "running"
        assert records.patch_reading(folder) is None, "no ledger: no patch round counts"
        stop = factory.patch_path(folder, 1, "stop")
        stop.write_text("WHY: red\n", encoding="utf-8", newline="\n")
        factory._vouch(root, folder, stop, "WHY: red\n")
        assert records.patch_reading(folder, ledger) == factory.patch_state(root, folder)
        assert factory.patch_state(root, folder) == {"round": 1, "state": "stopped", "why": "red"}

        cases = ["a\n```\nb\n```\nc", "~~~~\nx\n~~~\ny\n~~~~\nz", "```text\nnever closed", "``` `x`\nk"]
        for text in cases:
            assert list(records.unfenced_lines(text)) == list(factory.unfenced_lines(text)), text

### Call 6

Command:
    grep -n "def _unbuilt_fixture\|def _raised_and_built_fixture\|def _look_fix_fixture\|def test_.*unbuilt\|def _ledger\|def _seed\|^NAME\|def _folder\|def _write_ledger" tests/test_factory_decisions.py | head -40
Exit: 0
Output:
    100:def _ledger(root: Path) -> list[str]:
    241:def _ledger_text(root: Path) -> str:
    1167:def _unbuilt_fixture(tmp_path: Path) -> tuple[Path, Path]:
    1202:def test_unbuilt_answers_reads_both_halves_from_disk(tmp_path) -> None:
    1236:def _raised_and_built_fixture(tmp_path: Path) -> tuple[Path, Path]:
    1303:def test_ask_reads_an_unbuilt_answer_it_was_not_passed(tmp_path, capsys) -> None:
    2450:def _look_fix_fixture(tmp_path: Path, capsys) -> tuple[Path, Path]:
    2500:def _write_ledger(root: Path, text: str) -> Path:
    2727:NAMED_NIT = "2026-12-10-1"

### Call 7

Command:
    sed -n 1,100p tests/test_factory_decisions.py; sed -n 1160,1340p tests/test_factory_decisions.py; sed -n 2495,2515p tests/test_factory_decisions.py
Exit: 0
Output:
    # ---------------------------------------------------------------- the version a decision approved


    def _write_ledger(root: Path, text: str) -> Path:
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decisions.md").write_text("# Decisions\n\n" + text, encoding="utf-8")
        return folder


    VERSIONED = (
        "- [x] D1 (builder round 1, blocking): Approve the board? → decided: approved @ fig-v12\n"
        "- [x] D2 (builder round 1, blocking): Keep drafts? → decided: approved\n"
        "- [x] D3 (code round 1, default): Page at 50? → decided by autopilot: 50 @ v2\n"
        "- [x] D4 (builder round 1, default): Log ids? → settled by the approver: spec R4 @ v1\n"
        "- [x] D5 (builder round 1, default): Trim logs @ v1 → superseded by D6\n"
        "- [ ] D6 (builder round 1, default): Use the board @ v3\n"
        "- [x] D7 (approver round 1, look): Check the drawer → decided: seen @ v4\n"
        "- [x] D8 (builder round 1, blocking): Approve the doc? → decided: approved @ fig v12\n"
        "- [x] D9 (builder round 1, blocking): Approve the doc? → decided: approved @v12\n"

### Call 8

Command:
    grep -n "unbuilt_answers\|unbuilt(" plugins/factory/scripts/*.py scripts/*.py | grep -v "def " ; grep -n "slow gate" plugins/factory/README.md | head; grep -n "448\|BEFORE_BUILD\|before build" tests/test_factory_decisions.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:860:    `cmd_ask()` reads `factory.unbuilt_answers()` (456). Each as its id, source and question."""
    plugins/factory/scripts/factory.py:4434:    ledger is one the build doesn't follow (`unbuilt`, `unbuilt_answers()`, listed with any
    plugins/factory/scripts/factory.py:4487:        out["unbuilt"] = unbuilt_answers(root, folder)
    plugins/factory/scripts/factory.py:9104:# answers the build doesn't follow (`unbuilt_answers()`), the landing's kept lines, a carried fix,
    plugins/factory/scripts/factory.py:9344:            if opened or reconsider or not unbuilt_answers(root, folder):
    plugins/factory/scripts/factory.py:9352:    answers = [{**u, "answer": ledger[u["id"]]["answer"]} for u in unbuilt_answers(root, folder)]
    plugins/factory/scripts/landing.py:1308:    one never passes itself: the answers `unbuilt_answers()` returns; the newest landing round's
    plugins/factory/scripts/landing.py:1314:    if found := factory.unbuilt_answers(root, folder):
    scripts/board.py:693:    answer, at `test` while `unbuilt` (`factory_records.unbuilt()`) names any; None and [] else."""
    scripts/factory_records.py:863:    (`unbuilt()`), and `patch`, the newest patch round (`patch_reading()`), each read with the
    scripts/factory_records.py:940:    found["unbuilt"] = unbuilt(folder, ledger)
    scripts/factory_records.py:946:# `tests/test_modules.py`, read by `unbuilt()` and `patch_reading()`.
    scripts/factory_records.py:1022:    `unbuilt_answers()` (456 R4), pinned by `tests/test_modules.py` over the same fixtures, but
    624:  `- UNTESTABLE:`, in any round, `none` or `n/a` naming none. One the slow gate (`[commands]
    627:  `Before the slow gate: <step>`, its options `done` and `not needed`, so the build stops at

### Call 9

Command:
    sed -n 618,640p plugins/factory/README.md; grep -rn "before build\|BEFORE_BUILD\|Before the slow gate" tests/*.py | head -20
Exit: 0
Output:
      asks once more, and on your yes (`yes, <words>` adds your own direction) `factory.py restart`
      keeps the old `decision.md` as `decision-<n>.md`, writes `build/round-<R>.restart.md` and sets
      `stage: build`. A fresh builder rebuilds from round R told the approver's reasons, and the new
    tests/test_autopilot.py:3561:        "- [ ] D1 (builder round 1, blocking): Before the slow gate: R4: create the tables, the "
    tests/test_factory_loop.py:2709:        ("- PERSON: [before build] run the admin deploy, the maintainer",
    tests/test_factory_loop.py:2715:        ("- PERSON: `[before build]` R4: make the tables, the admin",
    tests/test_factory_loop.py:2719:        ("- PERSON: R4: make the tables [before build], the admin",
    tests/test_factory_loop.py:2720:         "R4: make the tables [before build], the admin", False),
    tests/test_factory_loop.py:2725:    """448 R15: `[before build]` right after `- PERSON:`, any case, any run of spaces inside, with
    tests/test_factory_loop.py:2734:        root, 1, "- PERSON: [before build] R4: create the tables, the admin\n",
    tests/test_factory_loop.py:2745:    `Before the slow gate: <step>`, from the builder's round, its options `done` then `not
    tests/test_factory_loop.py:2750:        root, 1, "- PERSON: [before build] R4: create the tables, the admin\n",
    tests/test_factory_loop.py:2751:        "- PERSON: [before build] load the seed rows, the admin\n",
    tests/test_factory_loop.py:2760:        "Before the slow gate: R4: create the tables, the admin",
    tests/test_factory_loop.py:2761:        "Before the slow gate: load the seed rows, the admin",
    tests/test_factory_loop.py:2771:    _build_report(root, 2, "- PERSON: [before build] R4: create the tables, the admin\n")
    tests/test_factory_loop.py:2785:    _build_report(root, 1, "- PERSON: [before build] R4: create the tables, the admin\n")
    tests/test_factory_loop.py:2792:            "- [ ] D1 (builder round 1, blocking): Before the slow gate: R4: create the tables, "
    tests/test_land.py:1327:    `[before build]` mark dropped; the landing shows them and its `person` signal fires, which
    tests/test_land.py:1336:        + f"- PERSON: {STEP}\n- `PERSON: [before build] {eval_step}`\n",

### Call 10

Command:
    grep -n "def _comparable" -A12 tests/test_modules.py; grep -n "def _shape" -A10 tests/test_modules.py
Exit: 0
Output:
    1862-        return all(_comparable(v) for v in value)
    1863-    if isinstance(value, dict):
    1864-        return all(_comparable(k) and _comparable(v) for k, v in value.items())
    1865-    return isinstance(value, str | int | float | Path | re.Pattern)
    1866-
    1867-
    1868-def _shape(value):
    1869-    """`value` with every regex replaced by its pattern and flags, and every dict by its sorted
    1870-    items, so two copies loaded apart compare equal when they say the same."""
    1868:def _shape(value):
    1869-    """`value` with every regex replaced by its pattern and flags, and every dict by its sorted
    1870-    items, so two copies loaded apart compare equal when they say the same."""
    1871-    if isinstance(value, tuple):
    1872-        return tuple(_shape(v) for v in value)
    1873-    if isinstance(value, dict):
    1874-        return ("dict", tuple(sorted((k, _shape(v)) for k, v in value.items())))
    1875-    if isinstance(value, re.Pattern):
    1876-        return ("pattern", value.pattern, value.flags)
    1877-    return value
    1878-

### Call 11

Command:
    sed -n 4425,4510p plugins/factory/scripts/factory.py; grep -n "def _reviewer_default\|def _answer" -A22 tests/test_factory_decisions.py | head -60
Exit: 0
Output:
    1075-    _build_report(root, 1, PAGING)
    1076-    _review(root, 1, "security", "VERDICT: PASS")
    1077-    review = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "security.md"
    1078-    review.write_text(
    1079-        review.read_text() + "- DECISION: [default] Guard the sensitive paths? Assuming yes.\n"
    1080-    )
    1081-    _run(capsys, factory.cmd_decisions, root, "008")
    1082-    _decision(root, "- ESCALATED: D2: a guard is the person's call\n")
    1083-    return root
    1084-
    1085-
    1086-def test_ask_says_rebuild_for_a_reviewer_s_default_never_built(tmp_path, capsys) -> None:
    1087-    """218: a reviewer's default confirmed, with no later builder report saying it built it, is a
    1088-    call the build never made: `rebuild`, naming it, by `build` for an ESCALATE and, 456 R3, for a
    1089-    READY too. The builder's own default confirmed is never unbuilt."""
    1090-    root = _reviewer_default(tmp_path, capsys)
    1091-    _answer(root, "D1", factory.KEPT_ANSWER)
    1092-    _answer(root, "D2", factory.KEPT_ANSWER)
    1093-    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1,D2")
    1094-    assert code == 0 and out["next"] == "rebuild", out

### Call 12

Command:
    grep -n "^def _decision\b\|^def _decision(" -A12 tests/test_factory_decisions.py; grep -n "^def _build_report" -A15 tests/factory_helpers.py; sed -n 1140,1160p tests/test_factory_decisions.py
Exit: 0
Output:
    KEPT = factory.KEPT_ANSWER
    UNBUILT_LEDGER = (
        "# Decisions\n\n"
        f"- [x] D1 (builder round 1, default): Page at 50? → decided: 100\n"
        f"- [x] D2 (security round 1, default): Guard the paths? → decided: {KEPT}\n"
        f"- [x] D3 (builder round 1, default): Log the id? → decided: {KEPT}\n"
        "- [x] D4 (code round 1, blocking): Keep 30 days? → decided: forever\n"
        f"- [x] D5 (approver round 2, default): Cap at 9? → decided: {factory.CONFIRMED}\n"
        "- [x] D6 (builder round 1, blocking): Retry twice? → decided: three times\n"
        "- [x] D7 (builder round 1, blocking): Notify by mail? → decided: by text\n"
        f"- [x] D8 (code round 1, default): Sort by date? → decided: {KEPT}\n"
        f"- [x] D9 (code round 1, default): Trim the title? → decided: {KEPT}\n"
        "- [x] D10 (builder round 1, default): Old page size? → superseded by D1\n"
        "- [x] D11 (builder round 1, default): Cache it? → settled by the approver: spec R2\n"
        "- [ ] D12 (approver round 2, look): read the drawer\n"
        "- [x] D13 (code round 1, finding): the spec's scope is wide → decided: seen\n"
        f"- [x] D14 (code round 1, default): Wrap the list? → decided: {KEPT}\n"
        "- [x] D15 (builder round 1, default): Page at 20? → decided by autopilot: 200\n"
        "- [ ] D16 (code round 1, blocking): Keep forever?\n"

### Call 13

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py::test_a_slow_gate_step_answered_done_is_never_unbuilt
Exit: 1
Output:
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2841/test_a_slow_gate_step_answered0')
    capsys = <_pytest.capture.CaptureFixture object at 0x10768d070>

        def test_a_slow_gate_step_answered_done_is_never_unbuilt(tmp_path, capsys) -> None:
            """483: a `Before the slow gate:` line answered `done` or `not needed` (any case, a version
            dropped) is no answer the build doesn't follow: `ask --answered` on those alone says `ship`.
            One answered in the person's own words, and a plain blocking line answered `done`, still are,
            until a `- BUILT:` line clears them."""
            root, folder = _slow_gate_fixture(tmp_path, capsys)
            texts = {d["id"]: d["text"] for d in factory.read_ledger(folder)}
    >       assert all(texts[i].startswith(factory.BEFORE_BUILD_TEXT) for i in ("D1", "D2", "D3")), texts
    E       AssertionError: {'D1': 'Run the deploy first?', 'D2': 'Before the slow gate: R4: create the tables, the admin', 'D3': 'Before the slow gate: load the seed rows, the admin', 'D4': 'Before the slow gate: warm the cache, the admin'}
    E       assert False
    E        +  where False = all(<generator object test_a_slow_gate_step_answered_done_is_never_unbuilt.<locals>.<genexpr> at 0x1085674c0>)

    tests/test_factory_decisions.py:1302: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_a_slow_gate_step_answered_done_is_never_unbuilt
    1 failed in 1.05s

### Call 14

Command:
    python3 - <<'EOF'
    p='tests/test_factory_decisions.py'
    s=open(p).read()
    old_doc='''    """483's cases, at `stage: test`, as `decisions` files them from round 1: D1 to D3 are slow-gate
        steps (`BEFORE_BUILD_TEXT`), answered `done`, `Not needed @ v1` and in the person's own words;
        D4 is a plain blocking line answered `done`."""'''
    new_doc='''    """483's cases, at `stage: test`, as `decisions` files them from round 1: D1 is a plain
        blocking line answered `done`; D2 to D4 are slow-gate steps (`BEFORE_BUILD_TEXT`), answered
        `done`, `Not needed @ v1` and in the person's own words."""'''
    assert old_doc in s; s=s.replace(old_doc,new_doc)
    old='''    for ident, answer in (("D1", "done"), ("D2", "Not needed @ v1"),
                              ("D3", "done once the seed rows are in"), ("D4", "done")):  # fmt: skip'''
    new='''    for ident, answer in (("D1", "done"), ("D2", "done"), ("D3", "Not needed @ v1"),
                              ("D4", "done once the seed rows are in")):  # fmt: skip'''
    assert old in s; s=s.replace(old,new)
    old='''    assert all(texts[i].startswith(factory.BEFORE_BUILD_TEXT) for i in ("D1", "D2", "D3")), texts
        got = [(u["id"], u["why"]) for u in factory.unbuilt_answers(root, folder)]
        assert got == [("D3", "changed"), ("D4", "changed")], got
        _build_report(root, 2, "- BUILT: D3: waited on the seed rows\\n- BUILT: D4: deployed first\\n")
        assert factory.unbuilt_answers(root, folder) == []
        code, out = _run(capsys, factory.cmd_ask, root, "008", "D1,D2")'''
    new='''    assert all(texts[i].startswith(factory.BEFORE_BUILD_TEXT) for i in ("D2", "D3", "D4")), texts
        got = [(u["id"], u["why"]) for u in factory.unbuilt_answers(root, folder)]
        assert got == [("D1", "changed"), ("D4", "changed")], got
        _build_report(root, 2, "- BUILT: D1: deployed first\\n- BUILT: D4: waited on the seed rows\\n")
        assert factory.unbuilt_answers(root, folder) == []
        code, out = _run(capsys, factory.cmd_ask, root, "008", "D2,D3")'''
    assert old in s; s=s.replace(old,new)
    s=s.replace('''SLOW_GATE_STEPS = (
        "- PERSON: [before build] R4: create the tables, the admin\\n",
        "- PERSON: [before build] load the seed rows, the admin\\n",
        "- PERSON: [before build] warm the cache, the admin\\n",
        "- DECISION: [blocking] Run the deploy first?\\n",
    )''','''SLOW_GATE_STEPS = (
        "- DECISION: [blocking] Run the deploy first?\\n",
        "- PERSON: [before build] R4: create the tables, the admin\\n",
        "- PERSON: [before build] load the seed rows, the admin\\n",
        "- PERSON: [before build] warm the cache, the admin\\n",
    )''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_decisions.py::test_a_slow_gate_step_answered_done_is_never_unbuilt 2>&1 | tail -8
Exit: 0
Output:
    E         At index 1 diff: ('D2', 'changed') != ('D4', 'changed')
    E         Left contains 2 more items, first extra item: ('D3', 'changed')
    E         Use -v to get more diff

    tests/test_factory_decisions.py:1304: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_a_slow_gate_step_answered_done_is_never_unbuilt
    1 failed in 1.26s

### Call 15

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''BEFORE_BUILD_TEXT = "Before the slow gate: "
    '''
    new='''BEFORE_BUILD_TEXT = "Before the slow gate: "
    # The options `decisions` files a before-build line with (448 R16), and their words: a line
    # answered one of them, trimmed and any case, asks the build for nothing (483).
    BEFORE_BUILD_OPTIONS = (
        ("done", "you did it: the build goes on to its slow gate"),
        ("not needed", "the slow gate doesn't need it: the build goes on"),
    )
    BEFORE_BUILD_ANSWERS = tuple(option for option, _ in BEFORE_BUILD_OPTIONS)
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''    options = [
            {"option": "done", "notes": "you did it: the build goes on to its slow gate"},
            {"option": "not needed", "notes": "the slow gate doesn't need it: the build goes on"},
        ]
    '''
    new='''    options = [{"option": option, "notes": notes} for option, notes in BEFORE_BUILD_OPTIONS]
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''        words = answer_version(d["answer"] or "")[0]
            if fix or words not in (KEPT_ANSWER, CONFIRMED):'''
    new='''        words = answer_version(d["answer"] or "")[0]
            if slow_gate_settled(d["kind"], d["text"], words):
                continue
            if fix or words not in (KEPT_ANSWER, CONFIRMED):'''
    assert old in s; s=s.replace(old,new,1)
    old='''def unbuilt_answers(root: Path, folder: Path) -> list[dict]:'''
    new='''def slow_gate_settled(kind: str, text: str, words: str) -> bool:
        """Whether a decided line is a before-build step (`BEFORE_BUILD_TEXT`) the person answered with
        one of its options, `words` its answer with any version dropped, trimmed and in any case
        (`BEFORE_BUILD_ANSWERS`): the step was done, or is needed by nothing, so the build has nothing
        to follow (483). An answer in the person's own words is still a changed answer."""
        return (
            kind == "blocking"
            and text.startswith(BEFORE_BUILD_TEXT)
            and words.strip().lower() in BEFORE_BUILD_ANSWERS
        )


    def unbuilt_answers(root: Path, folder: Path) -> list[dict]:'''
    assert old in s; s=s.replace(old,new,1)
    old='''    reconsider line, whose answer is a restart or none (465 R9); a look only while current and'''
    new='''    reconsider line, whose answer is a restart or none (465 R9), nor a before-build step answered
        with one of its options (`slow_gate_settled()`, 483); a look only while current and'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_decisions.py::test_a_slow_gate_step_answered_done_is_never_unbuilt 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.31s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_core_reads_a_slow_gate_step_as_the_factory_does 2>&1 | tail -6
Exit: 0
Output:
    E         Use -v to get more diff

    tests/test_modules.py:2631: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_core_reads_a_slow_gate_step_as_the_factory_does
    1 failed in 0.27s

### Call 17

Command:
    sed -n 120,135p scripts/factory_records.py
Exit: 0
Output:
    AUTOPILOT_NOTES = Path("runs") / "autopilot.md"
    AUTOPILOT_NOTE_RE = re.compile(r"^- \S+ decided by autopilot: (D\d+) \(([^)]*)\): (.*?)\s*$")
    # The mark `factory.py decisions` ticks a default with when the approver settled it: never the
    # person's answer, so no reader counts it as one.
    SETTLED = " → settled by the approver: "
    # A default a later one replaced, ticked by `decisions` (never the person's answer); the answer
    # `/sdlc-factory:decide` writes when the person keeps a default; the one the landing writes on
    # every default still open at its yes, which `KEPT_ANSWER` is a prefix of; and a look the person
    # acknowledged as it stood, as the decide skill worded it before 465, which the retrospective
    # still counts (core's own name: `factory.py` has none).
    SUPERSEDED = " → superseded by "
    KEPT_ANSWER = "the assumed default, confirmed"
    CONFIRMED = "the assumed default, confirmed when landing"
    LOOK_SEEN = "seen"
    KEPT_RE = re.compile(r"^\s*- KEPT:\s*([a-z]+):\s*(.+?)\s*$")
    DROPPED_RE = re.compile(r"^\s*- DROPPED:\s*([a-z]+):\s*(.+?)\s*$")

### Call 18

Command:
    python3 - <<'EOF'
    p='scripts/factory_records.py'
    s=open(p).read()
    old='''LOOK_SEEN = "seen"
    '''
    new='''LOOK_SEEN = "seen"
    # A before-build step's ledger line opens with this, and the options it is filed with are these
    # words: one answered either, trimmed and any case, asks the build for nothing (483).
    BEFORE_BUILD_TEXT = "Before the slow gate: "
    BEFORE_BUILD_ANSWERS = ("done", "not needed")
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''        source = m.group(3)
            if look or words not in (KEPT_ANSWER, CONFIRMED):'''
    new='''        source = m.group(3)
            if (m.group(4) == "blocking" and rest.strip().startswith(BEFORE_BUILD_TEXT)
                    and words.lower() in BEFORE_BUILD_ANSWERS):  # fmt: skip
                continue  # a slow-gate step done or not needed: nothing to build (483)
            if look or words not in (KEPT_ANSWER, CONFIRMED):'''
    assert old in s; s=s.replace(old,new,1)
    old='''    changed answer (465 R8); the reconsider line never is (R9). Each `{id, source, question,
        why}`."""'''
    new='''    changed answer (465 R8); the reconsider line never is (R9), nor a before-build step answered
        with one of its options (483, `factory.py`'s `slow_gate_settled()`). Each `{id, source,
        question, why}`."""'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_core_reads_a_slow_gate_step_as_the_factory_does 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.17s

### Call 19

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_modules.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_feature_map.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 38%]
    ........................................................................ [ 51%]
    ........................................................................ [ 64%]
    ........................................................................ [ 76%]
    ........................................................................ [ 89%]
    ..........................................................               [100%]
    562 passed in 94.62s (0:01:34)

### Call 20

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_modules.py tests/test_factory_decisions.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_modules.py tests/test_factory_decisions.py
Exit: 0
Output:
    All checks passed!
    4 files already formatted

