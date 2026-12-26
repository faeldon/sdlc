# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2010d1f4-b5f9-4836-b878-a81dfd8f9e92
Task: rework

### Call 1

Command:
    cat .sdlc/work/585-triage-adopts-the-filed-issue/reviews/round-1/verified.md; ls .sdlc/work/585-triage-adopts-the-filed-issue/ .sdlc/work/585-triage-adopts-the-filed-issue/reviews/round-1/; cat .sdlc/work/585-triage-adopts-the-filed-issue/decisions.md 2>/dev/null
Exit: 0
Output:
    notes.md
    plan.md
    reviews
    runs
    spec.md

    .sdlc/work/585-triage-adopts-the-filed-issue/reviews/round-1/:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md
    # Decisions

    - [ ] D1 (builder round 1, default): An issue holding any comment the register marked (entry, retired, moved or notes) can't be adopted, not only one holding an entry. Going ahead with that unless told otherwise. OPTION: any register mark:
      - WHY: an issue the register already wrote on isn't plainly "someone filed it", and refusing it costs only a separate issue
      - REASON: spec
    - [ ] D2 (builder round 1, finding): R7 and R8 keep the filer's body byte for byte only off Windows. The tracker's `_gh()` writes stdin in text mode, which on Windows turns every `\n` into `\r\n`, and bodies written in GitHub's web form alr
    - [ ] D3 (code round 1, default): D1 and D2 (builder's) stand as logged. The D1 default (refuse an issue the register has already marked) is safe because the entry then goes to an issue of its own. D2 (byte-for-byte keeping only off Windows

### Call 2

Command:
    cat .sdlc/work/585-triage-adopts-the-filed-issue/reviews/round-1/security.md
Exit: 0
Output:
    - **A planted marker can steal another seed's id** (scripts/register_github.py:296). On an adopted issue, `view()` still reads `SEED_RE` from the body, which the filer wrote. The spec (R4, *Contracts touched*) says a filer's body is never r
      - A filer whose issue number is lower than another seed's issue can add `<!-- sdlc:seed:<that seed's id> -->` to their body. `setdefault` then maps that id to the filer's issue.
      - `adopt()` for the real seed then fails with `isn't marked as <id>'s issue`, so no change can take that seed up.
      - Writes stay safe: `_Run.holder()` finds an existing entry's holder through `entries`.
      - Fix: on a holder that carries a member's entry comment, take the seed id from the comment, and make a body marker that disagrees with it a `problems()` line. Alternatively, trust a body marker only on issues the plugin opened.
    - **A non-member can turn adoption off** (`adoptable()`, `NOT_ADOPTED`). An outsider can post a marked comment on their own issue to make it non-adoptable. The only effect is today's behaviour, a separate issue, so this is harmless.

    **Low findings.**
    - **A missing issue reads as "not filed"** (scripts/register_github.py:976). When the change's own issue isn't in the cached view (a seed label removed by hand, or the issue closed), `filed_by_someone()` returns False rather than "can't tel
    - **The filer's edits can race `sync`.** The spec accepts that an edit between `sync`'s read and its write can be lost. Only the integrity of the filer's own text is at stake, and it is accepted and named.
    - **D2 (Windows `\r\n`) is not a security issue.** It is a byte-for-byte fidelity problem, recorded by the builder.

    **Done well.**
    - Adoption labels the issue before posting the entry, under `REGISTER_SENDS` keys, so a rerun can't post the entry twice.
    - An `Issue:` number GitHub can't read fails the write with a reason and never falls back to opening a copy.
    - `adoptable()` refuses an issue that is closed, belongs to a change, has landed, or already holds a register mark.
    - `mark(label=False)` leaves an adopted issue out of the `triaged`, `dangling` and withdraw paths.
    - The tracker still never reads `.sdlc/`: core hands it the mark as `keep_from`.

    **What I checked.** I read `intent.md`, `spec.md`, `decisions.md`, the round-1 gate record (PASS, scope round) and the diff of `register_github.py`, `sdlc.py`, `trackers/github.py`, `landing.py`, `factory.py` and `autopilot.py`. I also read

### Call 3

Command:
    grep -n "def record_closes\|def recorded_closes\|def _working_closes\|def _closes_items\|CLOSES_KIND\|\"closes\"" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    3897:def _working_closes(folder: Path) -> str | None:
    3902:    value = run_records.frontmatter(text).get("closes", "").strip()
    3906:def _closes_items(value: str | None) -> list[str]:
    5757:# started on it, `{"change", "closes"}`. With no `record` or `sha256` it never vouches for a
    5765:    return json.dumps({"change": change, "closes": value}) + "\n"
    5768:def recorded_closes(folder: Path) -> list[str]:
    5789:        if isinstance(row, dict) and row.get("change") == folder.name and "closes" in row:
    5790:            found.append(str(row["closes"]))
    5794:def record_closes(root: Path, folder: Path) -> None:
    12675:        "closes": closes,
    12879:        closes += [n for n in e["closes"] or [] if n not in closes]
    12884:        "closes": closes,
    12997:        if fields["closes"] is None or (item is not None and item.get("issues") is None):
    13005:            "closes": fields["closes"], "origin": fields["origin"],
    13764:    if group["closes"]:
    13767:        others = [str(n) for n in group["closes"] if n != int(number)]
    13768:        values["closes"] = _listed_value(others) if others else ""

### Call 4

Command:
    sed -n 3890,3930p plugins/factory/scripts/factory.py; sed -n 5750,5830p plugins/factory/scripts/factory.py; grep -n "record_closes(" plugins/factory/scripts/*.py
Exit: 0
Output:
            lines = (
                (where / run_records.RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
                if where
                else []
            )
        except (OSError, UnicodeDecodeError):
            return None, False
        newest, gated = None, False
        for line in lines:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if not isinstance(row, dict) or row.get("change") != folder.name:
    plugins/factory/scripts/factory.py:2587:            record_closes(root, folder)
    plugins/factory/scripts/factory.py:5758:# record. Appended by `record_closes()` before any agent runs and never rewritten, so a build
    plugins/factory/scripts/factory.py:5771:    cache: an `agent` run calls it twice (its reading's `intent_closes()` and `record_closes()`),
    plugins/factory/scripts/factory.py:5794:def record_closes(root: Path, folder: Path) -> None:
    plugins/factory/scripts/factory.py:11149:            record_closes(root, folder)
    plugins/factory/scripts/factory.py:13809:        record_closes(main, change)

### Call 5

Command:
    grep -n "intent_closes(\|recorded_closes(" plugins/factory/scripts/*.py scripts/*.py | grep -v "def "
Exit: 0
Output:
    plugins/factory/scripts/factory.py:3914:    intent's `closes:` (`recorded_closes()`) and the working copy's, so a build can add an issue
    plugins/factory/scripts/factory.py:3920:    for item in [i for r in recorded_closes(folder) for i in _closes_items(r)] + working:
    plugins/factory/scripts/factory.py:5771:    cache: an `agent` run calls it twice (its reading's `intent_closes()` and `record_closes()`),
    plugins/factory/scripts/factory.py:5798:    if value is not None and value not in recorded_closes(folder):
    plugins/factory/scripts/factory.py:10434:            read_ledger(folder), state.get("sensitive") or [], intent_closes(folder)
    plugins/factory/scripts/landing.py:1678:    if said.get("closes") or factory.intent_closes(folder):
    plugins/factory/scripts/run_state.py:351:    closes = factory.intent_closes(folder)

### Call 6

Command:
    sed -n 10425,10440p plugins/factory/scripts/factory.py; sed -n 340,360p plugins/factory/scripts/run_state.py; sed -n 13800,13815p plugins/factory/scripts/factory.py; sed -n 1340,1372p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        intent = folder / "intent.md"
        direction = direction or {}
        serves = intent_serves(state.get("goal"), meta.get("serves") or "",
                               direction.get("outcomes"), direction.get("goals") or [])  # fmt: skip
        intent.write_text(
            opened_intent(intent.read_text(encoding="utf-8"), draft, seed, depends, list(issues),
                          number=created.split("-")[0], serves=serves,
                          origin=seed_origin(main, seed)),
            encoding="utf-8", newline="\n",
        )  # fmt: skip
        head = factory._git(tree, "rev-parse", "--short", "HEAD") or ""
        return {"seed": seed, "change": created, "worktree": str(tree), "tier": int(tier),
                "depends": depends, "after": after, "head": head, "results": [result],
                "call": {"kind": "intent", "change": created, "id": seed,
                         "text": f"intent opened from seed {seed}",
                         "answer": f"tier {tier}"}}  # fmt: skip


    def _slug(text: str) -> str:
        """A kebab-case slug, as `sdlc.py new` makes one; `new` checks it again."""

### Call 7

Command:
    grep -n "\"issues\"\|issues=\|Issue: #" tests/test_autopilot.py | head -20; grep -n "def _append_ledger" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    804:        {"id": S3, "group": "ready", "theme": None, "issues": []},
    1759:    steps.items = [{**SEEDS[0], "issues": [12, 15]}, {**SEEDS[1], "issues": None}]
    2692:        f"## [{S3}] [bug] The export drops a column\n\nSeverity: high\nIssue: #7\n\nIt drops.\n",
    2698:    assert {i["id"]: i["issues"] for i in items} == {S1: [], S2: [], S3: [7]}
    4386:            return 0, {"register": {"backend": "issues"}}, ""
    4391:    (root / ".sdlc" / "config.toml").write_text('[register]\nbackend = "issues"\n', "utf-8")
    4393:    _git(root, "commit", "-q", "-m", "issues")
    5448:def _append_ledger(root: Path, line: str) -> None:
    5449-    """Append `line` to the records ledger under an exclusive lock on `RECORDS_LOCK`, waited for
    5450-    up to `RECORDS_LOCK_WAIT` seconds. Raises OSError when it can't."""
    5451-    where = _slot_dir(root)
    5452-    if where is None:
    5453-        raise OSError("no git common dir to keep the records ledger in")
    5454-    fd = os.open(where / run_records.RECORDS_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    5455-    try:
    5456-        start = time.monotonic()
    5457-        while not _try_lock(fd):
    5458-            if time.monotonic() - start >= RECORDS_LOCK_WAIT:
    5459-                raise OSError(
    5460-                    f"{run_records.RECORDS_LOCK} stayed locked for {RECORDS_LOCK_WAIT:g}s"

### Call 8

Command:
    sed -n 1745,1790p tests/test_autopilot.py
Exit: 0
Output:
    ALLOWED = {tuple(t) for ts in ap.AUTOPILOT_STEPS.values() for t in ts}


    def _named(argv: list[str]) -> bool:
        """Whether `argv` is one of `AUTOPILOT_STEPS`' templates, filled, or a landing's step."""
        for template in ALLOWED | {tuple(t) for t in ap.TRAIN_COMMANDS.values()}:
            if template[0] == "land-check" and argv[0] == "land-check":
                return True
            if template[:2] == ("train", "--begin") and argv[:2] == ["train", "--begin"]:
                return argv[-2:] == ["--by", "autopilot"]
            if len(template) == len(argv) and all(
                t.startswith("{") or t == a for t, a in zip(template, argv, strict=True)
            ):
                return True
        return False


    def test_build_step_runs_only_the_named_commands(tmp_path, capsys, monkeypatch) -> None:
        """R14: every step `verdicts` can name is taken by the commands `AUTOPILOT_STEPS` holds, and

### Call 9

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    t = p.read_text()
    anchor = 'SPLIT = ("## [2026-12-02-2]'
    new = '''def _rebody(tmp_path: Path, root: Path, number: int, body: str) -> None:
        """Issue `number`'s body edited on GitHub, as its filer can, and the register's copy dropped."""
        state = json.loads((tmp_path / "gh.json").read_text())
        next(i for i in state["issues"] if i["number"] == number)["body"] = body
        (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
        (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE).unlink(missing_ok=True)


    @pytest.mark.parametrize("edit", ["mark-removed", "seed-marker-planted"])
    def test_a_filed_own_issue_stays_filed_whatever_its_body(tmp_path, gh, capsys, edit) -> None:
        """585 R11 (round 1): `filed` is read from the member's entry, whose `Issue:` names its own
        issue, never from the body its filer can edit: removing the mark, or planting a seed marker,
        leaves it `filed`."""
        root, folder = _taken(tmp_path, capsys)
        planted = "<!-- sdlc:seed:2026-12-02-1 -->\\n" if edit == "seed-marker-planted" else ""
        _rebody(tmp_path, root, 10, f"<!-- sdlc:keep-pins -->\\n{planted}{FILED_BODY}")
        said = sdlc._closes_report(root, folder)
        assert said.get("filed") == [10], said


    def test_a_planted_seed_marker_still_gets_the_filed_mark(tmp_path, gh, capsys) -> None:
        """585 R7 (round 1): a filer who plants `<!-- sdlc:seed:<id> -->` in their body before a change
        takes it still has their body kept below `FILED_MARK`: what decides is the member's entry."""
        root = _repo(tmp_path)
        _seeded(tmp_path, [*_holders(), _filed()])
        assert _commit(root, capsys, _edit(root, FILED_BUG))[0] == 0
        planted = f"<!-- sdlc:seed:2026-12-02-1 -->\\n{FILED_BODY}"
        _rebody(tmp_path, root, 10, planted)
        code, said = _new(root, capsys, "keep-pins", "2026-12-02-1")
        assert code == 0, said
        mark = sdlc.register_github.FILED_MARK
        assert _issues(gh())[10]["body"] == f"<!-- sdlc:keep-pins -->\\n{mark}\\n{planted}"


    def test_a_planted_seed_marker_takes_no_other_seed() -> None:
        """585 R4 (round 1): a body marker naming another seed, on a holder whose member's entry is its
        own, never takes that seed's id: the entry decides, and the disagreement is a problem."""
        rg = sdlc.register_github

        def holder(n: int, kind: str, body: str, ident: str, text: str) -> dict:
            comment = {"id": n, "body": rg.entry_comment(ident, text), "association": "OWNER",
                       "author": "me", "created": f"2026-12-01T00:0{n}"}  # fmt: skip
            return {"number": n, "url": "u", "state": "OPEN", "labels": [f"sdlc:{kind}"],
                    "body": body, "comments": [comment]}  # fmt: skip

        seen = rg.view([
            holder(5, "bug", "<!-- sdlc:seed:2026-12-01-1 -->\\nmine", "2026-12-02-1", FILED_BUG),
            holder(7, "idea", "<!-- sdlc:seed:2026-12-01-1 -->\\n", "2026-12-01-1", IDEA),
        ])  # fmt: skip
        assert seen["seeds"] == {"2026-12-02-1": 5, "2026-12-01-1": 7}, seen["seeds"]
        assert any(p.startswith("#5 ") and "2026-12-01-1" in p for p in seen["problems"])


    '''
    assert anchor in t
    p.write_text(t.replace(anchor, new + anchor, 1), encoding="utf-8")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py -k "whatever_its_body or planted" 2>&1 | grep -E "^E  +assert|^E  .*Error|passed|failed" | head -10
Exit: 0
Output:
    E       AssertionError: {'change': '010-keep-pins', 'closes': []}
    E       assert None == [10]
    E       AssertionError: {'change': '010-keep-pins', 'closes': []}
    E       assert None == [10]
    E       AssertionError: assert '<!-- sdlc:ke...ne, reload.\n' == '<!-- sdlc:ke...ne, reload.\n'
    E       AssertionError: {'2026-12-01-1': 5}
    E       assert {'2026-12-01-1': 5} == {'2026-12-02-...6-12-01-1': 7}
    4 failed, 53 deselected in 2.36s

### Call 10

Command:
    grep -n "marked = SEED_RE\|if marked:\|out\[\"seeds\"\].setdefault\|if not marked\|marked = True" scripts/register_github.py
Exit: 0
Output:
    296:        marked = SEED_RE.search(h.get("body") or "")
    297:        if marked:
    298:            out["seeds"].setdefault(marked.group(1), h["number"])
    335:                if not marked and KIND_LABELS["nit"] not in h["labels"]:
    337:                    marked = True
    338:                    out["seeds"].setdefault(ident, h["number"])
    339:        if not marked and KIND_LABELS["nit"] not in h["labels"]:

### Call 11

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    t = p.read_text()
    reps = [
    ('''        marked = SEED_RE.search(h.get("body") or "")
            if marked:
                out["seeds"].setdefault(marked.group(1), h["number"])
            if (theme''',
    '''        said = SEED_RE.search(h.get("body") or "")
            held = None  # the first entry a member wrote on it, which decides its seed (585 R4)
            if (theme'''),
    ('''                if not marked and KIND_LABELS["nit"] not in h["labels"]:
                        # An issue someone filed, adopted (585 R4): its seed is its first entry.
                        marked = True
                        out["seeds"].setdefault(ident, h["number"])
            if not marked and KIND_LABELS["nit"] not in h["labels"]:
                out["problems"].append(''',
    '''                held = held or ident
            if KIND_LABELS["nit"] in h["labels"]:
                continue
            # An idea's or a bug's seed is its member's entry; the body, which an issue's filer can
            # edit, decides only while no entry is posted yet (a stopped run's), and never against one.
            if held:
                out["seeds"].setdefault(held, h["number"])
                if said and said.group(1) != held:
                    out["problems"].append(
                        f"#{h['number']}'s body is marked {said.group(1)}'s, but its entry is {held}: "
                        f"read as {held}'s"
                    )
            elif said:
                out["seeds"].setdefault(said.group(1), h["number"])
            else:
                out["problems"].append('''),
    ]
    for o, n in reps:
        assert o in t, o[:50]
        t = t.replace(o, n, 1)
    p.write_text(t, encoding="utf-8")
    EOF
    sed -n 335,360p scripts/register_github.py
Exit: 0
Output:
            if held:
                out["seeds"].setdefault(held, h["number"])
                if said and said.group(1) != held:
                    out["problems"].append(
                        f"#{h['number']}'s body is marked {said.group(1)}'s, but its entry is {held}: "
                        f"read as {held}'s"
                    )
            elif said:
                out["seeds"].setdefault(said.group(1), h["number"])
            else:
                out["problems"].append(
                    f"#{h['number']} carries a seed label with no seed marker and no entry a member "
                    "wrote: it holds no seed"
                )
        return out


    def _order(ident: str) -> tuple[str, int]:
        day, _, n = ident.rpartition("-")
        return day, int(n)

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    t = p.read_text()
    o = '''        # An idea's or a bug's seed is its member's entry; the body, which an issue's filer can
            # edit, decides only while no entry is posted yet (a stopped run's), and never against one.
            if held:
                out["seeds"].setdefault(held, h["number"])
                if said and said.group(1) != held:
                    out["problems"].append(
                        f"#{h['number']}'s body is marked {said.group(1)}'s, but its entry is {held}: "
                        f"read as {held}'s"
                    )
            elif said:'''
    n = '''        # An idea's or a bug's seed is its member's entry; the body, which an issue's filer can
            # edit, decides only while no entry is posted yet (a stopped run's), and never against one.
            # A marker that disagrees is no problem: a rename (`_renames()`) edits only the entry.
            if held:
                out["seeds"].setdefault(held, h["number"])
            elif said:'''
    assert o in t
    p.write_text(t.replace(o, n), encoding="utf-8")
    p = Path("tests/test_register_github.py")
    t = p.read_text()
    o = '''    own, never takes that seed's id: the entry decides, and the disagreement is a problem."""'''
    n = '''    own, never takes that seed's id: the entry decides."""'''
    o2 = '''    assert any(p.startswith("#5 ") and "2026-12-01-1" in p for p in seen["problems"])
    '''
    assert o in t and o2 in t
    t = t.replace(o, n).replace(o2, "")
    p.write_text(t, encoding="utf-8")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    grep -n "def filed_by_someone" -A6 scripts/register_github.py; grep -n "kept = \"\" if SEED_RE" -B4 -A2 scripts/register_github.py
Exit: 0
Output:
    978:def filed_by_someone(root: Path, number: int) -> bool:
    979-    """Whether issue `number` is a change's issue someone filed (585 R11): its body holds
    980-    `FILED_MARK` as the copy readers read has it. Raises `OSError` when it can't be read."""
    981-    holder = view(_holders(root))["issues"].get(number) or {}
    982-    return filed_text(holder.get("body") or "") is not None
    983-
    984-
    943-    if number in used:
    944-        return None, None, f"#{number} is a number an open change here holds already"
    945-    was = holder.get("body") or ""
    946-    # An issue someone filed keeps their words below the mark, which sync never rewrites (R7).
    947:    kept = "" if SEED_RE.search(was) else f"{FILED_MARK}\n"
    948-    body = f"<!-- sdlc:{slug} -->\n{kept}{was}"
    949-    added = {CHANGE_LABEL, f"tier: {tier}", "stage: plan"}

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    t = p.read_text()
    reps = [
    ('''    # An issue someone filed keeps their words below the mark, which sync never rewrites (R7).
        kept = "" if SEED_RE.search(was) else f"{FILED_MARK}\\n"''',
    '''    # An issue someone filed keeps their words below the mark, which sync never rewrites (R7).
        # Which it is, the member's entry says, never the body its filer can edit.
        own = filed_from_itself(sdlc.parse_entries(found["text"])[0], number)
        kept = f"{FILED_MARK}\\n" if own else ""'''),
    ('''def filed_by_someone(root: Path, number: int) -> bool:
        """Whether issue `number` is a change's issue someone filed (585 R11): its body holds
        `FILED_MARK` as the copy readers read has it. Raises `OSError` when it can't be read."""
        holder = view(_holders(root))["issues"].get(number) or {}
        return filed_text(holder.get("body") or "") is not None
    ''',
    '''def filed_from_itself(entry: dict, number: int) -> bool:
        """Whether seed `entry`, held on issue `number`, was filed from that issue itself (585): its
        `Issue:` line's first number is its holder's. Read from the member's entry comment, which the
        issue's filer can't edit, never from the body, which they can."""
        return (sdlc.entry_issues(entry) or [None])[0] == number


    def filed_by_someone(root: Path, number: int) -> bool:
        """Whether issue `number` is a change's issue someone filed (585 R11): the seed entry it holds
        was filed from it (`filed_from_itself()`), or its body holds `FILED_MARK`, as the copy readers
        read has it. The entry decides even once the filer has edited the mark out of their body, or
        planted a seed marker in it. Raises `OSError` when it can't be read."""
        seen = view(_holders(root))
        holder = seen["issues"].get(number) or {}
        for found in seen["entries"].values():
            if found["issue"] == number and KIND_LABELS["nit"] not in holder.get("labels", []):
                if filed_from_itself(sdlc.parse_entries(found["text"])[0], number):
                    return True
        return filed_text(holder.get("body") or "") is not None
    '''),
    ]
    for o, n in reps:
        assert o in t, o[:50]
        t = t.replace(o, n, 1)
    p.write_text(t, encoding="utf-8")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py -k "whatever_its_body or planted" 2>&1 | grep -E "^E  +assert|^E  .*Error|passed|failed" | head -10
Exit: 0
Output:
    4 passed, 53 deselected in 2.41s

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    t = p.read_text()
    o = '''    _, change = _change_of(root, out["change"])
        text = (change / "intent.md").read_text(encoding="utf-8")
        assert _line(text, "closes") == closes, text


    '''
    n = '''    tree, change = _change_of(root, out["change"])
        text = (change / "intent.md").read_text(encoding="utf-8")
        assert _line(text, "closes") == closes, text
        # Round 1: the ledger records the issue it took as its own, which a branch can't edit, so the
        # landing's `issue` signal holds whatever the issue's body or the intent says.
        assert "1" in factory._closes_items(factory.intent_closes(change)), factory.intent_closes(change)
        kinds: list[str] = []
        cfg = factory.load_config(tree)[0]
        factory.landing.land_signals(change, tree, "READY", cfg, pre={"closes": {}}, kinds=kinds)
        assert "issue" in kinds, kinds


    '''
    assert o in t
    p.write_text(t.replace(o, n, 1), encoding="utf-8")
    p = Path("tests/test_autopilot.py")
    t = p.read_text()
    anchor = "\n\nALLOWED = {tuple(t) for ts in ap.AUTOPILOT_STEPS.values() for t in ts}\n"
    new = '''


    def test_a_seed_on_its_own_issue_records_it_in_the_ledger(tmp_path, capsys, monkeypatch) -> None:
        """585 R10, R11 (round 1): a seed whose `Issue:` names the issue `new` took as the change's own
        is opened with that number off `closes:`, and the ledger records it, so `intent_closes()`, and
        with it the landing's `issue` signal, still names it."""
        root = _repo(tmp_path)
        steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []],
                      {"keep-drafts": ["stop"]})  # fmt: skip
        steps.items = [{**SEEDS[0], "issues": [1, 15]}]
        _begin(root, capsys, seeds=[S1])
        _loop(root, capsys)
        (name,) = ap.read_state(root)["changes"]
        assert name.startswith("001-"), name
        folder = root / ".claude" / "worktrees" / name / ".sdlc" / "work" / name
        head = (folder / "intent.md").read_text(encoding="utf-8").split("---")[1]
        assert re.search(r"^closes: \\[15\\]$", head, re.M), head
        assert set(factory._closes_items(factory.intent_closes(folder))) == {"1", "15"}'''
    assert anchor in t
    p.write_text(t.replace(anchor, new + anchor, 1), encoding="utf-8")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_seed.py::test_open_seed_leaves_the_taken_issue_off_closes tests/test_autopilot.py::test_a_seed_on_its_own_issue_records_it_in_the_ledger 2>&1 | grep -E "^E  +assert|^E  .*Error|passed|failed" | head -10
Exit: 0
Output:
    E       AssertionError: [15]
    E       assert '1' in ['15']
    E       AssertionError: None
    E       assert '1' in []
    E       AssertionError: assert {'15'} == {'1', '15'}
    3 failed in 3.80s

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    reps = [
    ('''def record_closes(root: Path, folder: Path) -> None:
        """Record change `folder`'s intent's `closes:` as it stands, unless it has none or the ledger
        already holds that value. Raises OSError when the ledger can't be appended to."""
        value = _working_closes(folder)
        if value is not None and value not in recorded_closes(folder):
            _append_ledger(root, _closes_line(folder.name, value))
    ''',
    '''def record_closes(root: Path, folder: Path) -> None:
        """Record change `folder`'s intent's `closes:` as it stands, unless it has none or the ledger
        already holds that value. Raises OSError when the ledger can't be appended to."""
        value = _working_closes(folder)
        if value is not None and value not in recorded_closes(folder):
            _append_ledger(root, _closes_line(folder.name, value))


    def record_own_issue(root: Path, folder: Path, number: int) -> None:
        """Record that change `folder` closes issue `number`, the seed's issue `new` took as its own,
        which its `closes:` never names (585 R10): so `intent_closes()`, and the landing's `issue`
        signal with it, names it whatever a branch or the issue's filer edits later. Once only. Raises
        OSError when the ledger can't be appended to."""
        value = f"[{int(number)}]"
        if value not in recorded_closes(folder):
            _append_ledger(root, _closes_line(folder.name, value))
    '''),
    ('''    try:
            record_closes(main, change)
        except OSError as e:''',
    '''    try:
            record_closes(main, change)
            if int(number) in group["closes"]:
                record_own_issue(main, change, int(number))
        except OSError as e:'''),
    ]
    for o, n in reps:
        assert o in t, o[:50]
        t = t.replace(o, n, 1)
    p.write_text(t, encoding="utf-8")
    p = Path("plugins/factory/scripts/autopilot.py")
    t = p.read_text()
    o = '''        encoding="utf-8", newline="\\n",
        )  # fmt: skip
        head = factory._git(tree, "rev-parse", "--short", "HEAD") or ""'''
    n = '''        encoding="utf-8", newline="\\n",
        )  # fmt: skip
        own = int(created.split("-")[0])
        if own in [int(n) for n in issues]:
            # Off its `closes:`, so the ledger keeps it for the landing's `issue` signal (585).
            try:
                factory.record_own_issue(main, folder, own)
            except OSError as e:
                return {"seed": seed, "change": created, "worktree": str(tree),
                        "hold": f"couldn't record #{own} in the ledger: {e}",
                        "results": [result]}  # fmt: skip
        head = factory._git(tree, "rev-parse", "--short", "HEAD") or ""'''
    assert o in t
    p.write_text(t.replace(o, n, 1), encoding="utf-8")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_seed.py::test_open_seed_leaves_the_taken_issue_off_closes tests/test_autopilot.py::test_a_seed_on_its_own_issue_records_it_in_the_ledger 2>&1 | grep -E "^E  +assert|^E  .*Error|passed|failed" | head -10
Exit: 0
Output:
    3 passed in 3.46s

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py")
    t = p.read_text()
    o = '''            return {"seed": seed, "change": created, "worktree": str(tree),
                        "hold": f"couldn't record #{own} in the ledger: {e}",
                        "results": [result]}  # fmt: skip'''
    n = '''            return {"seed": seed, "hold": f"couldn't record #{own} in the ledger: {e}",
                        "results": [result]}  # fmt: skip'''
    assert o in t
    p.write_text(t.replace(o, n, 1), encoding="utf-8")
    EOF
    grep -n "^AUTOPILOT\|record_own_issue\|record_closes" plugins/factory/scripts/autopilot.py tests/test_autopilot.py | head
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:51:AUTOPILOT_CANCEL = "sdlc-factory-autopilot.cancel"
    plugins/factory/scripts/autopilot.py:97:AUTOPILOT_STEPS = {
    plugins/factory/scripts/autopilot.py:1367:            factory.record_own_issue(main, folder, own)
    tests/test_autopilot.py:2637:    for its reading (`loop_state()`'s `intent_closes()`), once to record them (`record_closes()`),

### Call 18

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py -k "whatever_its_body or planted" 2>&1 | grep -E "^E  +assert|^E  .*Error|passed|failed|^FAILED" | head -12
Exit: 0
Output:
    E       AssertionError: {'change': '010-keep-pins', 'closes': []}
    E       assert None == [10]
    E       AssertionError: {'change': '010-keep-pins', 'closes': []}
    E       assert None == [10]
    E       AssertionError: assert '<!-- sdlc:ke...ne, reload.\n' == '<!-- sdlc:ke...ne, reload.\n'
    E       AssertionError: {'2026-12-01-1': 5}
    E       assert {'2026-12-01-1': 5} == {'2026-12-02-...6-12-01-1': 7}
    FAILED tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body[mark-removed]
    FAILED tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body[seed-marker-planted]
    FAILED tests/test_register_github.py::test_a_planted_seed_marker_still_gets_the_filed_mark
    FAILED tests/test_register_github.py::test_a_planted_seed_marker_takes_no_other_seed
    4 failed, 53 deselected in 2.32s

### Call 19

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_seed.py::test_open_seed_leaves_the_taken_issue_off_closes tests/test_autopilot.py::test_a_seed_on_its_own_issue_records_it_in_the_ledger 2>&1 | grep -E "^E  +assert|passed|failed|^FAILED" | head -8
Exit: 0
Output:
    E       assert '1' in ['15']
    E       assert '1' in []
    FAILED tests/test_factory_seed.py::test_open_seed_leaves_the_taken_issue_off_closes[#1, #15-[15]]
    FAILED tests/test_factory_seed.py::test_open_seed_leaves_the_taken_issue_off_closes[#1-]
    FAILED tests/test_autopilot.py::test_a_seed_on_its_own_issue_records_it_in_the_ledger
    3 failed in 3.35s

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    t = p.read_text()
    reps = [
    ("""  again). A reused gate's PASS is vouched before it is written, as a gate that ran. It also records the intent's `closes:` when
      a run starts, before any agent runs, and what a change closes is that record and the intent's
      `closes:` together:""",
    """  again). A reused gate's PASS is vouched before it is written, as a gate that ran. It also records the intent's `closes:` when
      a run starts, before any agent runs, and, as `open-seed` and autopilot open a change on the issue
      someone filed for its seed, that issue, which `closes:` never names (585); what a change closes
      is those records and the intent's `closes:` together:"""),
    ("""`/sdlc:intent` writes, less the issue the change took as its own, which `preflight` names as
    `filed` (585), so its landing carries the `issue` signal and the issue is closed; one whose""",
    """`/sdlc:intent` writes, less the issue the change took as its own, which the records ledger keeps
    and `preflight` names as `filed` (585), so its landing carries the `issue` signal and the issue is
    closed; one whose"""),
    ]
    for o, n in reps:
        assert o in t, o[:50]
        t = t.replace(o, n, 1)
    p.write_text(t, encoding="utf-8")
    p = Path("docs/REFERENCE.md")
    t = p.read_text()
    o = """Such a change's own number is never on its `closes:` line, and `preflight` names it as `filed`,
    which the factory's landing reads as its `issue` signal."""
    n = """Such a change's own number is never on its `closes:` line, and `preflight` names it as `filed`,
    read from the member's entry, whose `Issue:` names its own issue, never from the body its filer can
    edit; the factory's landing reads it as its `issue` signal, and the records ledger keeps the number
    for a change `open-seed` or autopilot opened."""
    assert o in t
    p.write_text(t.replace(o, n, 1), encoding="utf-8")
    p = Path("scripts/register_github.py")
    t = p.read_text()
    o = """  filer's and never read, its seed's id read from the entry (`view()`); once a change takes it,
      the filer's body is kept below `FILED_MARK` (`adopt()`), and a drop gives it back as filed."""
    n = """  filer's and never read, its seed's id read from the entry (`view()`), and whether it was filed
      from itself too (`filed_from_itself()`); once a change takes it, the filer's body is kept below
      `FILED_MARK` (`adopt()`), and a drop gives it back as filed."""
    assert o in t
    p.write_text(t.replace(o, n, 1), encoding="utf-8")
    EOF
    sed -n 450,462p plugins/factory/README.md
Exit: 0
Output:
      (`build/round-<N>.gate.md`, `build/land-<n>.gate.md`, `build/land-<n>.build.md`,
      `build/land-accept.md`, and `sdlc.py gate`'s `build/gate.md`), the script appends the record's
      hash to `sdlc-factory-records.jsonl` in the git common dir, beside the train's state. A record
      no line vouches for is never read as a verdict: `land` refuses the change, a landing round stops
      on it, the train stops before copying from it, reuses no round gate or build from it, a hand
      gate clears nothing, and `gate` and `accept` refuse to add to it (remove it and run them
      again). A reused gate's PASS is vouched before it is written, as a gate that ran. It also records the intent's `closes:` when
      a run starts, before any agent runs, and, as `open-seed` and autopilot open a change on the issue
      someone filed for its seed, that issue, which `closes:` never names (585); what a change closes
      is those records and the intent's `closes:` together: a build can add an issue to it, never drop one, so it can't lift the bar on
      carrying a default or the landing's `issue` signal. The ledger protects against an agent's Edit
      and Write tools, which work in the change's worktree; it does not protect against a shell
      command that can reach the git common dir, which could append to the ledger itself.

### Call 21

Command:
    uv run --group dev ruff format scripts plugins tests >/dev/null; uv run --group dev ruff check .; uv run --group dev ruff format --check . | tail -1; git diff --stat | tail -1
Exit: 0
Output:
    SIM102 Use a single `if` statement instead of nested `if` statements
       --> scripts/register_github.py:996:9
        |
    994 |       holder = seen["issues"].get(number) or {}
    995 |       for found in seen["entries"].values():
    996 | /         if found["issue"] == number and KIND_LABELS["nit"] not in holder.get("labels", []):
    997 | |             if filed_from_itself(sdlc.parse_entries(found["text"])[0], number):
        | |_______________________________________________________________________________^
    998 |                   return True
    999 |       return filed_text(holder.get("body") or "") is not None
        |
    help: Combine `if` statements using `and`

    Found 1 error.
    507 files already formatted
     18 files changed, 797 insertions(+), 59 deletions(-)
    [This command modified 1 file you've previously read: tests/test_autopilot.py. Call Read before editing.]

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    t = p.read_text()
    o = '''    holder = seen["issues"].get(number) or {}
        for found in seen["entries"].values():
            if found["issue"] == number and KIND_LABELS["nit"] not in holder.get("labels", []):
                if filed_from_itself(sdlc.parse_entries(found["text"])[0], number):
                    return True
        return filed_text(holder.get("body") or "") is not None'''
    n = '''    holder = seen["issues"].get(number) or {}
        if KIND_LABELS["nit"] not in holder.get("labels", []) and any(
            filed_from_itself(sdlc.parse_entries(found["text"])[0], number)
            for found in seen["entries"].values()
            if found["issue"] == number
        ):
            return True
        return filed_text(holder.get("body") or "") is not None'''
    assert o in t
    p.write_text(t.replace(o, n), encoding="utf-8")
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check scripts/register_github.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    [This command modified 1 file you've previously read: scripts/register_github.py. Call Read before editing.]

### Call 23

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_intake.py tests/test_modules.py tests/test_factory_docs.py tests/test_skills.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 97%]
    ......................                                                   [100%]
    958 passed in 121.36s (0:02:01)

### Call 24

Command:
    uv run --quiet --script scripts/sdlc.py accept 585 | grep -E '^  "passed"'; uv run --quiet --script scripts/sdlc.py vet --strict | tail -1
Exit: 0
Output:
      "passed": true,
        none ✅

### Call 25

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 585 > /tmp/585-check.log 2>&1; echo "exit $?"; grep -E "Remote gate|passed|failed|Validation" /tmp/585-check.log | head
Exit: 0
Output:
    exit 0
    Remote gate run 51885156728 dispatched
    Remote gate passed: run 51885156728
    ✔ Validation passed
    ✔ Validation passed

### Call 26

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body tests/test_register_github.py::test_a_planted_seed_marker_still_gets_the_filed_mark tests/test_register_github.py::test_a_planted_seed_marker_takes_no_other_seed tests/test_register_github.py::test_preflight_names_a_filed_own_issue tests/test_register_github.py::test_a_change_takes_an_adopted_issue tests/test_factory_seed.py::test_open_seed_leaves_the_taken_issue_off_closes tests/test_autopilot.py::test_a_seed_on_its_own_issue_records_it_in_the_ledger tests/test_autopilot.py::test_a_seed_with_an_issue_is_opened_with_closes tests/test_land.py::test_a_filed_own_issue_is_an_issue_signal
Exit: 0
Output:
    ............                                                             [100%]
    12 passed in 8.48s

### Call 27

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 585
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 28

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 585
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

