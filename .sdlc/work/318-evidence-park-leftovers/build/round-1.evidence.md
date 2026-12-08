# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 385ed8d6-2d98-40d9-997f-67063173f451
Task: build

### Call 1

Command:
    ls .sdlc/work/318-evidence-park-leftovers && cat .sdlc/work/318-evidence-park-leftovers/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Both copies change together, so their pins hold.

    ## Open questions

    - None.

    ## Approach

    In `_through_links()`, walk the path's leading components and resolve only as far as the first
    prefix that resolves to the main checkout, replacing that prefix with `<path-to-clone>` and
    keeping the rest as written; mirror it in `factory_records.py`'s copy, and test a linked path to
    an in-checkout symlink that points outside. Strip control characters from `NOTE` lines where
    `read_park()` and core's copy read them, as for the resource and holder. Add the two-line
    tampered-note test for `_note_unrecorded()`. Run the gate.

    Nits taken in: 2026-12-08-2.
    ?? .sdlc/work/318-evidence-park-leftovers/
    dd9537a6 Retire 2026-11-22-47
    d7c9a45a Retire 2026-11-20-37
    5dde159b Retire 2026-11-18-99

### Call 2

Command:
    grep -n "_through_links\|_CLONE\|path-to-clone" plugins/factory/scripts/*.py scripts/*.py tests/*.py | head -50; grep -n "NOTE\|_control\|def read_park\|_clean" plugins/factory/scripts/parking.py scripts/factory_records.py | head -50
Exit: 0
Output:
    tests/test_evidence_record.py:1083:    cited = f"cd <path-to-clone> && {PYTEST}"
    tests/test_evidence_record.py:1087:    assert _parted(tmp_path, f"! cd <path-to-clone> && {ABSENT}", [_call(ABSENT, 1)]) == []
    tests/test_evidence_record.py:1088:    assert _parted(tmp_path, f"cd <path-to-clone> && {PYTEST} | tail -3",
    tests/test_evidence_record.py:1113:    `<path-to-clone>` (300's one-way rule), is satisfied; one into another change's worktree
    tests/test_evidence_record.py:1116:    for dir in (f"<path-to-clone>/.claude/worktrees/{NAME}", "<path-to-clone>", tree):
    tests/test_evidence_record.py:1119:    theirs = f"cd <path-to-clone>/.claude/worktrees/999-other && {PYTEST}"
    plugins/factory/scripts/parking.py:15:what is held, by whom, since when, the retry, the deadline and the attempts, then a `- NOTE:` line
    plugins/factory/scripts/parking.py:165:    """`runs/parked.md`'s text: its key lines in order, then a `- NOTE:` line each."""
    plugins/factory/scripts/parking.py:172:    lines += [""] + [f"- NOTE: {' '.join(n.split())}" for n in notes] if notes else []
    plugins/factory/scripts/parking.py:176:def read_park(text: str) -> dict | None:
    plugins/factory/scripts/parking.py:199:    out["notes"] = [m.group(1) for m in map(factory.NOTE_RE.match, lines) if m]
    scripts/factory_records.py:92:AUTOPILOT_NOTES = Path("runs") / "autopilot.md"
    scripts/factory_records.py:93:AUTOPILOT_NOTE_RE = re.compile(r"^- \S+ decided by autopilot: (D\d+) \(([^)]*)\): (.*?)\s*$")
    scripts/factory_records.py:151:# its key lines then `- NOTE:` lines. Copies of `factory.py`'s, pinned by name and over a table of
    scripts/factory_records.py:160:NOTE_RE = re.compile(r"^- NOTE: (.+?)\s*$")
    scripts/factory_records.py:259:def read_park(text: str) -> dict | None:
    scripts/factory_records.py:281:    out["notes"] = [m.group(1) for m in map(NOTE_RE.match, lines) if m]
    scripts/factory_records.py:1001:        "autopilot_calls": _autopilot_calls(show(AUTOPILOT_NOTES.as_posix()) or "", by_id),
    scripts/factory_records.py:1006:    """Each call autopilot's log records (`AUTOPILOT_NOTE_RE`, the last line for an id winning)
    scripts/factory_records.py:1011:    calls = {m.group(1): m.group(3).strip() for m in map(AUTOPILOT_NOTE_RE.match,

### Call 3

Command:
    sed -n 4795,4880p plugins/factory/scripts/factory.py; echo ----; sed -n 1505,1550p scripts/factory_records.py; echo ----; sed -n 160,205p plugins/factory/scripts/parking.py; echo ----; sed -n 250,285p scripts/factory_records.py
Exit: 0
Output:
        if not step:
            return None

        def field(regex: re.Pattern) -> str | None:
            found = [m.group(1) for m in map(regex.match, lines) if m]
            return found[0] if found else None

        keys = {"round": ROUND_RE, "resource": RESOURCE_RE, "holder": HOLDER_RE, "since": SINCE_RE,
                "retry": RETRY_RE, "deadline": DEADLINE_RE, "attempts": ATTEMPTS_RE}  # fmt: skip
        out = {key: field(regex) for key, regex in keys.items()}
        if not all(out.values()):
            return None
        out.update(step=step.group(1), round=int(out["round"]), attempts=int(out["attempts"]))
        for key in ("resource", "holder"):
            out[key] = CONTROL_RE.sub("", out[key])
        out["notes"] = [m.group(1) for m in map(NOTE_RE.match, lines) if m]
        return out


    STAMP_FORMAT = "%Y-%m-%dT%H:%M:%SZ"

### Call 4

Command:
    grep -n "through_links\|symlink" tests/*.py | head -30; grep -n "CONTROL_RE\|\\\\x1b\|\\\\x07" tests/test_park*.py tests/test_modules.py tests/test_hand_gate.py 2>/dev/null | head -20; ls tests | grep -i park; grep -n "_note_unrecorded\|unrecorded" plugins/factory/scripts/evidence.py | head -20; grep -ln "unrecorded" tests/*.py
Exit: 0
Output:
    (eval):1: no matches found: tests/test_park*.py
    test_factory_park.py
    62:`runs/unrecorded`, `UNRECORDED`, vouched in the records ledger, and a note it doesn't vouch for a
    109:# (`_note_unrecorded()`). Its run's calls are in no record, so the reply is a stop (280). Each
    111:# (`unrecorded()`); `factory.py` watches it through each builder and resolver session (298 R4, R6).
    112:UNRECORDED = Path("runs") / "unrecorded"
    190:    why there is none, never raising. Either way `UNRECORDED` is told (`_note_unrecorded()`)."""
    198:            _note_unrecorded(root, folder, target, None)
    200:    _note_unrecorded(root, folder, target, problem)
    204:def _note_unrecorded(root: Path, folder: Path, target: Path, why: str | None) -> None:
    241:def unrecorded(root: Path, folder: Path, reply: Path) -> str | None:
    689:    trust, or with its latest run's write failed (`unrecorded()`), the reply is one problem naming
    695:    if (why := unrecorded(root, folder, reply)) is not None:
    tests/test_evidence_record.py
    tests/test_factory_edits.py
    tests/test_metrics.py
    tests/test_indicators.py
    tests/test_modules.py
    tests/test_retro.py
    tests/test_surface.py

### Call 5

Command:
    sed -n 180,265p plugins/factory/scripts/evidence.py; sed -n 275,320p tests/test_hand_gate.py; grep -n "unrecorded" tests/test_evidence_record.py | head -40
Exit: 0
Output:
        linked_text = shapes.format(linked, linked, linked, linked)
        assert factory._placeholders(linked_text, tree) == direct
        assert sdlc.factory_records.placeholders(linked_text, tree, sdlc._hand_main(tree)) == direct


    def test_the_placeholders_are_the_factorys(repo, monkeypatch) -> None:
        """R5: the main checkout, then the change's checkout, then home, then the temp directory and
        the login name inside a marked path, from inside a worktree; then the scan's shapes, and the
        terms in the main checkout's `.sdlc/terms.local` (nit 2026-11-18-72)."""
        monkeypatch.setenv("HOME", str(repo.parent))
    380:    `runs/unrecorded` and `evidence_problems()` names it, even beside an earlier run's record. A
    385:    unrecorded = folder / factory.evidence.UNRECORDED
    398:    assert "build/round-1.md: no evidence record: the ledger is locked" in unrecorded.read_text(
    413:    assert "round-1.md" not in unrecorded.read_text(encoding="utf-8")
    424:def test_an_unrecorded_note_with_a_line_deleted_is_a_stop(tmp_path, capsys, monkeypatch) -> None:
    425:    """298 R4 (2026-12-05-5): `runs/unrecorded` is vouched in the records ledger; a note the
    441:    assert len(found) == 1 and "runs/unrecorded isn't a record the script wrote" in found[0], found
    442:    assert "runs/unrecorded" in factory.RECORD_GLOBS
    443:    assert "runs/unrecorded" in factory.landing.forged_records(root, folder)
    463:    assert factory.evidence.unrecorded(root, folder, first) == factory.evidence.UNRECORDED_FORGED

### Call 6

Command:
    sed -n 370,500p tests/test_evidence_record.py; grep -n "def placeholders" -A25 scripts/factory_records.py | head -40
Exit: 0
Output:
    1480-    its POSIX form too, only as a whole path: never inside a longer one. Then the login name,
    1481-    where no letter or digit borders it inside a path a mark begins, is `USER_MARK`, and never in
    1482-    prose. Last, each shape the repo's scan refuses is its placeholder (`DEFUSE`), and each local
    1483-    term `TERM_MARK`. Git names `main` resolved, so right after it, before `root`, each other
    1484-    absolute path that resolves under it, through a symlink, is marked too (`_through_links()`,
    1485-    305). A copy of `factory.py`'s `_placeholders()`, pinned to it by a test: the record is
    1486-    committed with the change, and a machine's layout never reaches its history."""
    1487-    text = _through_links(_marked(text, main, CLONE_MARK), main)
    1488-    text = _marked(text, root, CLONE_MARK)
    1489-    for path, mark in ((Path.home(), HOME_MARK), (Path(tempfile.gettempdir()), TMP_MARK)):
    1490-        text = _marked(text, path, mark)
    1491-    if login := _login():
    1492-        name = re.compile(rf"(?<![A-Za-z0-9]){re.escape(login)}(?![A-Za-z0-9])")
    1493-        marked = "|".join(re.escape(m) for m in (CLONE_MARK, HOME_MARK, TMP_MARK))
    1494-        text = re.sub(rf"(?:{marked})[^\s'\"]*", lambda m: name.sub(USER_MARK, m[0]), text)
    1495-    for shape, mark in DEFUSE:
    1496-        text = re.sub(shape, mark, text, flags=re.IGNORECASE)
    1497-    for term in _terms(main):
    1498-        text = re.sub(term, TERM_MARK, text, flags=re.IGNORECASE)
    1499-    return text

### Call 7

Command:
    grep -n "read_park\|_through_links\|CONTROL_RE" tests/*.py | head -30
Exit: 0
Output:
    tests/test_factory_park.py:170:    assert factory.parking.read_park(text)["attempts"] == 1
    tests/test_factory_park.py:194:    first = factory.parking.read_park(_parked(root).read_text(encoding="utf-8"))
    tests/test_factory_park.py:198:    second = factory.parking.read_park(_parked(root).read_text(encoding="utf-8"))
    tests/test_factory_park.py:214:    park = factory.parking.read_park(_parked(root).read_text(encoding="utf-8"))
    tests/test_modules.py:181:    "_park", "busy_of", "busy_line", "park_fields", "park_text", "read_park", "capped_park",
    tests/test_modules.py:770:    "NOTE_RE", "read_park", "park", "CONTROL_RE",
    tests/test_modules.py:1120:            "ATTEMPTS_RE", "NOTE_RE", "CONTROL_RE"}  # fmt: skip
    tests/test_modules.py:1208:    for read in (records.read_park, factory.parking.read_park):
    tests/test_modules.py:1215:    """222 R16: core's `read_park()` is a copy of `parking.py`'s, reading every record alike."""
    tests/test_modules.py:1218:    assert records.read_park(text) == factory.parking.read_park(text)
    tests/test_modules.py:1228:    assert records.read_park(factory.parking.park_text(fields, ["n"])) == {**fields, "notes": ["n"]}
    tests/test_modules.py:1238:        park = records.read_park(text)

### Call 8

Command:
    sed -n 1190,1260p tests/test_modules.py; grep -n "^CONTROL_RE" plugins/factory/scripts/factory.py scripts/factory_records.py
Exit: 0
Output:
                ours = records.capped_park(given, minutes)
                theirs = factory.parking.capped_park(given, {"park": {"deadline": minutes}})
                assert ours == theirs, given


    @pytest.mark.parametrize("text", GATE_RECORDS)
    def test_both_gate_readers_read_the_command_and_tail_alike(tmp_path, text) -> None:
        """187 R19: `read_gate_attempts()` reads each attempt's command and output tail as
        `factory.py`'s `read_gate_file()` does, so the board's badge says what the factory would."""
        records = _load("factory_records_gate", RECORDS_PY)
        factory = _load("factory_records_gate_theirs", FACTORY_PY)
        path = tmp_path / "gate.md"
        path.write_text(text, encoding="utf-8", newline="\n")
        theirs = factory.read_gate_file(path)["attempts"]
        ours = records.read_gate_attempts(text)
        keys = ("verdict", "build", "exit", "command", "tail")
        assert [{k: a[k] for k in keys} for a in ours] == theirs
        assert all("Exit: 7" not in str(a["exit"]) for a in ours), "a tail line is never the record's"
    scripts/factory_records.py:162:CONTROL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f]")
    plugins/factory/scripts/factory.py:5562:CONTROL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f]")

### Call 9

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_a_linked_path_to_an_in_checkout_symlink_is_marked 2>&1 | tail -15
Exit: 0
Output:
            direct = factory._placeholders(shapes.format(main, main, main), repo)
            assert direct.startswith("<path-to-clone>/.venv/bin/python -m pytest && ls <path-to-clone>/"
                                     ".venv/ && "), direct  # fmt: skip
            linked_text = shapes.format(linked, linked, linked)
            ours = factory._placeholders(linked_text, repo)
    >       assert ours.startswith(direct.split(" && ls <path-to-clone>/..")[0]), ours
    E       AssertionError: <tmp>/pytest-of-<user>/pytest-3577/test_a_linked_path_to_an_in_ch0/link/repo/.venv/bin/python -m pytest && ls <tmp>/pytest-of-<user>/pytest-3577/test_a_linked_path_to_an_in_ch0/link/repo/.venv/ && ls <tmp>/pytest-of-
    E       assert False
    E        +  where False = <built-in method startswith of str object at 0x109a5ae20>('<path-to-clone>/.venv/bin/python -m pytest && ls <path-to-clone>/.venv/')
    E        +    where <built-in method startswith of str object at 0x109a5ae20> = '<tmp>/pytest-of-<user>/pytest-3577/test_a_linked_path_to_an_in_ch0/link/repo/.venv/bin/python -m pytest && ls <tmp>/p...0/link/repo/.venv/ && ls <tmp>/pytest-o

    tests/test_hand_gate.py:335: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_hand_gate.py::test_a_linked_path_to_an_in_checkout_symlink_is_marked
    1 failed in 83.80s (0:01:23)

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    old_body = '''    def mark(m: re.Match) -> str:
            try:
                rel = Path(m[0]).resolve().relative_to(home)
            except (OSError, RuntimeError, ValueError):
                return m[0]
            slash = "/" if m[0].endswith("/") else ""
            return CLONE_MARK + "".join(f"/{part}" for part in rel.parts) + slash
    '''
    new_body = '''    def mark(m: re.Match) -> str:
            parts = Path(m[0]).parts
            for i in range(1, len(parts) + 1):
                if ".." in parts[i:]:
                    continue
                try:
                    rel = Path(*parts[:i]).resolve().relative_to(home)
                except (OSError, RuntimeError, ValueError):
                    continue
                slash = "/" if m[0].endswith("/") else ""
                return CLONE_MARK + "".join(f"/{part}" for part in (*rel.parts, *parts[i:])) + slash
            return m[0]
    '''
    old_doc = '''    `CLONE_MARK` and its place there (305): a path through a symlink, which git never names,
        reads as the checkout it reaches, a trailing `/` kept. One that resolves elsewhere, or can't
        be resolved, is left.'''
    new_doc = '''    `CLONE_MARK` and its place there (305): a path through a symlink, which git never names,
        reads as the checkout it reaches, a trailing `/` kept. Only its leading part is resolved, the
        shortest that reaches the checkout or a place under it, past which no `..` is written, and the
        rest is kept as written, so a link inside the checkout that points out of it (`.venv/bin/
        python`) reads as a direct citation of it does (318). One that resolves elsewhere, or can't be
        resolved, is left.'''
    for f in ("plugins/factory/scripts/factory.py", "scripts/factory_records.py"):
        p = Path(f); t = p.read_text()
        assert t.count(old_body) == 1 and t.count(old_doc) == 1, f
        p.write_text(t.replace(old_body, new_body).replace(old_doc, new_doc))
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/scripts/factory.py | 24 ++++++++++++++++--------
     scripts/factory_records.py         | 24 ++++++++++++++++--------
     tests/test_hand_gate.py            | 24 ++++++++++++++++++++++++
     3 files changed, 56 insertions(+), 16 deletions(-)

### Call 11

Command:
    uv run --group dev pytest -q -n 4 tests/test_hand_gate.py::test_a_linked_path_to_an_in_checkout_symlink_is_marked tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked tests/test_hand_gate.py::test_the_placeholders_are_the_factorys 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...                                                                      [100%]
    3 passed in 5.10s

### Call 12

Command:
    grep -n "placeholders\|_marked\|getsource\|ast.dump" tests/test_modules.py tests/test_hand_gate.py | head -20
Exit: 0
Output:
    tests/test_modules.py:377:# placeholders and the folder-naming, each `factory.py`'s one implementation.
    tests/test_modules.py:378:EVIDENCE_REACHES = {"vouched", "_vouch", "_placeholders", "_own_folder"}
    tests/test_modules.py:764:    "_terms", "placeholders", "timed_rows", "land_sinces", "autonomy_counts", "spend_rows",
    tests/test_modules.py:809:    "factory_reading", "_gate_attempts", "_hand_placeholders", "_hand_login", "_hand_terms",
    tests/test_modules.py:1328:    `_placeholders()` writes."""
    tests/test_hand_gate.py:254:    same record, a red attempt then a green one, the machine's paths written as placeholders."""
    tests/test_hand_gate.py:283:def test_a_main_checkout_through_a_symlink_is_marked(repo, monkeypatch) -> None:
    tests/test_hand_gate.py:303:        ours = factory._placeholders(text, root)
    tests/test_hand_gate.py:305:        assert sdlc.factory_records.placeholders(text, root, sdlc._hand_main(root)) == ours
    tests/test_hand_gate.py:308:    direct = factory._placeholders(shapes.format(main, main, main, main), tree)
    tests/test_hand_gate.py:312:    assert factory._placeholders(linked_text, tree) == direct
    tests/test_hand_gate.py:313:    assert sdlc.factory_records.placeholders(linked_text, tree, sdlc._hand_main(tree)) == direct
    tests/test_hand_gate.py:316:def test_a_linked_path_to_an_in_checkout_symlink_is_marked(repo, monkeypatch) -> None:
    tests/test_hand_gate.py:330:    direct = factory._placeholders(shapes.format(main, main, main), repo)
    tests/test_hand_gate.py:334:    ours = factory._placeholders(linked_text, repo)
    tests/test_hand_gate.py:337:    assert sdlc.factory_records.placeholders(linked_text, repo, sdlc._hand_main(repo)) == ours
    tests/test_hand_gate.py:340:def test_the_placeholders_are_the_factorys(repo, monkeypatch) -> None:
    tests/test_hand_gate.py:366:    ours = sdlc.factory_records.placeholders(text, tree, sdlc._hand_main(tree))
    tests/test_hand_gate.py:367:    assert ours == factory._placeholders(text, tree)

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); t = p.read_text()
    old = '''    "SINCE: 2026-11-21T15:00:00Z\\nRETRY: 2026-11-21T15:05:00Z\\nDEADLINE: 2026-11-21T16:00:00Z\\n"
        "ATTEMPTS: 1\\n",
    ]'''
    new = '''    "SINCE: 2026-11-21T15:00:00Z\\nRETRY: 2026-11-21T15:05:00Z\\nDEADLINE: 2026-11-21T16:00:00Z\\n"
        "ATTEMPTS: 1\\n\\n- NOTE: busy\\x1b[2J \\x07until\\x9b noon\\n",
    ]'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old2 = '''    """299: what a hand-edited `runs/parked.md` holds reaches `status` and the board on a
        terminal, so neither reader keeps a C0 or C1 control character in its resource or holder."""'''
    new2 = '''    """299: what a hand-edited `runs/parked.md` holds reaches `status` and the board on a
        terminal, so neither reader keeps a C0 or C1 control character in its resource or holder,
        nor in its notes (318, 2026-12-07-34)."""'''
    old3 = '''        assert (park["resource"], park["holder"]) == ("db[2J", "31mh"), read.__module__
    '''
    new3 = old3 + '''        assert park["notes"] == ["busy[2J until noon"], read.__module__
    '''
    assert t.count(old2) == 1 and t.count(old3) == 1
    p.write_text(t.replace(old2, new2).replace(old3, new3))
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_a_park_s_control_characters_reach_no_reader 2>&1 | tail -4
Exit: 0
Output:
    tests/test_modules.py:1212: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_a_park_s_control_characters_reach_no_reader
    1 failed in 0.76s

### Call 14

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_a_park_s_control_characters_reach_no_reader 2>&1 | grep "^E" | head -3 && python3 - <<'EOF'
    from pathlib import Path
    for f, pre in (("plugins/factory/scripts/parking.py", "factory."), ("scripts/factory_records.py", "")):
        p = Path(f); t = p.read_text()
        old = f'    out["notes"] = [m.group(1) for m in map({pre}NOTE_RE.match, lines) if m]\n'
        new = f'    out["notes"] = [{pre}CONTROL_RE.sub("", m.group(1)) for m in map({pre}NOTE_RE.match, lines) if m]\n'
        assert t.count(old) == 1, f
        p.write_text(t.replace(old, new))
    EOF
    uv run --group dev ruff format plugins/factory/scripts/parking.py scripts/factory_records.py && git diff plugins/factory/scripts/parking.py scripts/factory_records.py | grep -A4 '"notes"'
Exit: 0
Output:
    E           AssertionError: factory_records_park_control
    E           assert ['busy\x1b[2J...til\x9b noon'] == ['busy[2J until noon']
    E
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted, 1 file left unchanged
    -    out["notes"] = [m.group(1) for m in map(factory.NOTE_RE.match, lines) if m]
    +    out["notes"] = [
    +        factory.CONTROL_RE.sub("", m.group(1)) for m in map(factory.NOTE_RE.match, lines) if m
    +    ]
         return out

    --
    -    out["notes"] = [m.group(1) for m in map(NOTE_RE.match, lines) if m]
    +    out["notes"] = [CONTROL_RE.sub("", m.group(1)) for m in map(NOTE_RE.match, lines) if m]
         return out


    @@ -1516,8 +1516,11 @@ PATH_TOKEN_RE = <redacted>,;:()<>|&*]+")
    [This command modified 2 files you've previously read: plugins/factory/scripts/parking.py, scripts/factory_records.py. Call Read before editing.]

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/parking.py"); t = p.read_text()
    old = '''    `attempts` and its `notes`. The resource and holder reach a terminal, so a hand-edited
        record's C0 and C1 control characters are dropped from them (299)."""'''
    new = '''    `attempts` and its `notes`. The resource and holder reach a terminal, so a hand-edited
        record's C0 and C1 control characters are dropped from them (299), and from each note, for
        whatever shows one (318)."""'''
    assert t.count(old) == 1; p.write_text(t.replace(old, new))
    p = Path("scripts/factory_records.py"); t = p.read_text()
    old = '''    `attempts` and its `notes`, its resource and holder with every C0 and C1 control character
        dropped (299). A copy'''
    new = '''    `attempts` and its `notes`, its resource, holder and notes with every C0 and C1 control
        character dropped (299, 318). A copy'''
    assert t.count(old) == 1; p.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_factory_park.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 53%]
    ...............................................................          [100%]
    135 passed in 31.13s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_two_line_note_with_one_line_deleted_stays_unvouched 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 4.43s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_two_line_note_with_one_line_deleted_stays_unvouched tests/test_evidence_record.py::test_a_tampered_note_stays_a_stop_after_another_replys_run 2>&1 | tail -4
Exit: 0
Output:
    tests/test_evidence_record.py:491: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_two_line_note_with_one_line_deleted_stays_unvouched
    1 failed, 1 passed in 1.60s

### Call 18

Command:
    git diff --quiet plugins/factory/scripts/evidence.py && echo restored; uv run --group dev ruff format tests/test_hand_gate.py tests/test_evidence_record.py tests/test_modules.py plugins/factory/scripts/factory.py scripts/factory_records.py plugins/factory/scripts/parking.py 2>&1 | tail -1
Exit: 0
Output:
    restored
    6 files left unchanged

### Call 19

Command:
    uv run --group dev pytest -q -n 4 tests/test_hand_gate.py tests/test_evidence_record.py tests/test_modules.py tests/test_factory_park.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 27%]
    ........................................................................ [ 54%]
    ........................................................................ [ 81%]
    .................................................                        [100%]
    265 passed in 65.12s (0:01:05)

### Call 20

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py plugins/factory/scripts/parking.py tests/test_hand_gate.py tests/test_evidence_record.py tests/test_modules.py && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    378 files already formatted

