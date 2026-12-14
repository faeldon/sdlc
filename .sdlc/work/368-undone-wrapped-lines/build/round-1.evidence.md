# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: eaa9b4b2-4d62-44aa-ac12-bbb077d73fd4
Task: build

### Call 1

Command:
    ls .sdlc/work/368-undone-wrapped-lines && cat .sdlc/work/368-undone-wrapped-lines/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      continuation walk into one helper the two readers share, rather than a second copy.
    - Keep `UNDONE_RE` as it is. The item's text the landing matches against `notes.md` is the joined
      text, so a wrapped item finds its note as a one-line one does; check how `land_parts()` matches
      a proposal to a note (exact text, or normalized) and make the joined text match the same way.
    - `read_recover()` today stops at a line `UNDONE_RE` matches; with a wrapped `- UNDONE:` first
      line that no longer matches alone, make it stop at any line starting `- UNDONE:`.
    - Look for any other reader of `- UNDONE:` lines (`factory_records.py`, `uncarried()`, the
      approver's checks in `factory.py`) and give it the same join, or say in the report why it needs
      none.
    - Tests in `tests/` beside the existing `read_proposals()` and `read_recover()` tests: a wrapped
      seed, a wrapped dropped and a wrapped bug item (disposition on the second line, and the item's
      text itself split across lines), each read as its one-line twin; an item followed directly by
      another `- UNDONE:` and by a `- RECOVER:`; and `land-check` on a change whose `decision.md`
      wraps an item shows the approver's disposition, not the seed fallback.
    - Say in the approver's agent doc (`plugins/factory/agents/approver.md`) that an item may wrap
      onto indented lines, so the format it is asked for matches what is read.
    ?? .sdlc/work/368-undone-wrapped-lines/
    5202a6f3 Close 367-base-from-main-checkout
    b1ae4f62 Read the base branch's name from the main checkout, never the change's
    c7387072 Close 363-agent-command-slots

### Call 2

Command:
    grep -n "UNDONE\|def read_recover\|def read_proposals\|RECOVER" plugins/factory/scripts/*.py scripts/*.py | head -80
Exit: 0
Output:
    plugins/factory/scripts/landing.py:360:def read_recover(folder: Path) -> tuple[list[tuple[str, str]], list[str]]:
    plugins/factory/scripts/landing.py:361:    """`decision.md`'s `- RECOVER:` items, each as (its subject, its way back), and the lines
    plugins/factory/scripts/landing.py:362:    starting `- RECOVER:` that don't read as one, verbatim. An item is its line and every line
    plugins/factory/scripts/landing.py:364:    another `- RECOVER:` or `- UNDONE:` line never one of them): those lines follow the first
    plugins/factory/scripts/landing.py:376:        if not RECOVER_START.match(bare):
    plugins/factory/scripts/landing.py:384:            if len(nxt) - len(nxt.lstrip()) <= indent or RECOVER_START.match(
    plugins/factory/scripts/landing.py:388:            if factory.UNDONE_RE.match(nxt):
    plugins/factory/scripts/landing.py:392:        m = factory.RECOVER_RE.match(bare)
    plugins/factory/scripts/landing.py:403:    """The `- RECOVER:` lines in `decision.md` that don't read as an item (`read_recover()`)."""
    plugins/factory/scripts/landing.py:408:    """A `- RECOVER:` item as the landing shows and commits it: `<subject>: <way back>`, its
    plugins/factory/scripts/landing.py:442:# The most paths one `- RECOVER:` subject's brace lists may name (298 R9, nit 2026-12-04-7):
    plugins/factory/scripts/landing.py:444:RECOVER_PATHS_MAX = 256
    plugins/factory/scripts/landing.py:448:    """The paths and patterns a `- RECOVER:` item's subject names: split on the commas outside
    plugins/factory/scripts/landing.py:451:    the brace lists would name more than `RECOVER_PATHS_MAX` paths, so the subject covers nothing
    plugins/factory/scripts/landing.py:480:            if len(out) + len(todo) > RECOVER_PATHS_MAX:
    plugins/factory/scripts/landing.py:490:    """The irreversible `paths` no `- RECOVER:` item covers: one names it, or a pattern of it (a
    plugins/factory/scripts/landing.py:499:    """The subjects of the `- RECOVER:` items that cover none of `paths`, as the approver wrote
    plugins/factory/scripts/landing.py:1022:            f"decision.md's `{line}` doesn't read as `- RECOVER: <path or glob>: <the way back>`, "
    plugins/factory/scripts/landing.py:1030:                + ", ".join(f"`- RECOVER: {s}:`" for s in quoted)
    plugins/factory/scripts/landing.py:1726:    and `decision.md`'s `- RECOVER:` lines, so a rerun's message is the same), as `/sdlc:ship`

### Call 3

Command:
    grep -rn "read_proposals\|read_recover\|UNDONE" tests/*.py | head -40; grep -n "UNDONE" plugins/factory/agents/approver.md
Exit: 0
Output:
    tests/test_land.py:818:        "- UNDONE: Rename the flag → dropped: the flag went away in round 2\n"
    tests/test_land.py:2941:        "- UNDONE: Rename the flag → dropped: the flag went away in round 2\n",
    tests/test_land.py:3002:        "- UNDONE: Rename the flag → dropped: the docs moved on\n",
    tests/test_land.py:3040:        f"DECISION: READY\n\n- UNDONE: {CARRIED} → seed: Page the drafts\n", encoding="utf-8"
    tests/test_land.py:3048:    branch's list, and asked for the RECOVER and UNDONE lines; an item it proposed nothing for is
    tests/test_land.py:3059:    assert "deploy/run.sh" in prompt and "- RECOVER:" in prompt and "- UNDONE:" in prompt
    tests/test_land.py:3061:    assert "- UNDONE: <item text> → seed: <title>" in approver and "- RECOVER: <path" in approver
    tests/test_land.py:3200:        assert factory.landing.read_recover(folder) == (
    tests/test_land.py:3224:    items, unread = factory.landing.read_recover(folder)
    tests/test_land.py:3246:BUG = f"- UNDONE: {PRE} → bug: med: README.md, docs/a.md: The second line is never read\n"
    tests/test_land.py:3256:    undone, _ = factory.landing.read_proposals(folder)
    tests/test_land.py:3272:    assert "- UNDONE: <item text> → bug: <severity>: <path>[, <path>…]: <title>" in approver
    tests/test_land.py:3289:        ("- UNDONE: Page the list → bug: med: README.md: Paging\n", "isn't a pre-existing: item"),
    129:  exactly as written there: `- UNDONE: <item text> → seed: <title>` to carry it forward as a new
    130:  seed in the register, or `- UNDONE: <item text> → dropped: <reason>` when it is done after all,
    133:  `- UNDONE: <item text> → bug: <severity>: <path>[, <path>…]: <title>`, its severity one of the

### Call 4

Command:
    sed -n 320,420p plugins/factory/scripts/landing.py; sed -n 8560,8580p plugins/factory/scripts/factory.py; grep -n "def unwrapped" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    # An unticked note, as `sdlc.py`'s `OPEN_ITEM_RE` reads one.
    OPEN_NOTE_RE = re.compile(r"^\s*[-*] \[ \] (.+?)\s*$")
    TICKED_RE = re.compile(r"^\s*[-*] \[x\] (.+?) → (seed|dropped|bug): (.+?)\s*$")
    # findings.md's note lines ship reads, and the cost ceiling of a change's run of the skills'
    2965:def unwrapped(line: str) -> str:
    2966-    """`line` with the one pair of backticks `WRAPPED_RE` finds taken off, the backticks inside it
    2967-    kept; else `line` as it is. `factory_records.py` holds a copy, pinned by a test."""
    2968-    m = WRAPPED_RE.match(line)
    2969-    if not m:
    2970-        return line
    2971-    return m.group(1) + (m.group(2) if m.group(2) is not None else m.group(3) + m.group(4))
    2972-
    2973-
    2974-def approver_weighing(
    2975-    folder: Path,
    2976-) -> tuple[list[tuple[str, str]], dict[str, dict], dict[str, str]]:
    2977-    """What the current `decision.md` says of the open defaults, never an archived one: each
    2978-    `- SETTLED: D<n>: <reason>` as (id, reason) in its order, each `- ESCALATED: D<n>: <why>`
    2979-    by id, the first of each, with the `sub_lines()` under it, as {"why", "options", "chose"}, and
    2980-    each `- CONFIRM: D<n>: <reason>`, a default carried to the landing's yes, by id, the first of

### Call 5

Command:
    grep -n "read_proposals\|UNDONE_RE\|RECOVER_START" plugins/factory/scripts/*.py scripts/*.py plugins/factory/scripts/*/*.py 2>/dev/null; grep -n "def land_parts" -A60 plugins/factory/scripts/landing.py | grep -n "undone\|proposal\|note" 
Exit: 0
Output:
    (eval):1: no matches found: plugins/factory/scripts/*/*.py

### Call 6

Command:
    grep -rn "read_proposals\|UNDONE_RE\|RECOVER_START\|UNDONE" plugins/factory/scripts scripts | grep -v "^.*#" ; grep -n "def land_parts" plugins/factory/scripts/landing.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:338:def read_proposals(folder: Path) -> tuple[dict[str, tuple], list[tuple[str, str]]]:
    plugins/factory/scripts/landing.py:346:        if (m := factory.UNDONE_RE.match(line)) and m.group(2) == "bug":
    plugins/factory/scripts/landing.py:357:RECOVER_START = re.compile(r"^\s*- RECOVER:")
    plugins/factory/scripts/landing.py:364:    another `- RECOVER:` or `- UNDONE:` line never one of them): those lines follow the first
    plugins/factory/scripts/landing.py:376:        if not RECOVER_START.match(bare):
    plugins/factory/scripts/landing.py:384:            if len(nxt) - len(nxt.lstrip()) <= indent or RECOVER_START.match(
    plugins/factory/scripts/landing.py:388:            if factory.UNDONE_RE.match(nxt):
    plugins/factory/scripts/landing.py:547:    proposed, recover = read_proposals(folder)
    plugins/factory/scripts/landing.py:1018:        recover = read_proposals(folder)[1]
    plugins/factory/scripts/landing.py:1746:    recover = [f"- {recover_item(subject, way)}" for subject, way in read_proposals(folder)[1]]
    plugins/factory/scripts/factory.py:8571:UNDONE_RE = re.compile(r"^\s*- UNDONE:\s*(.+?)\s+→\s+(seed|dropped|bug):\s*(.+?)\s*$")
    533:def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:

### Call 7

Command:
    sed -n 533,600p plugins/factory/scripts/landing.py; grep -rn "UNDONE" scripts/factory_records.py plugins/factory/scripts/factory.py | grep -v "UNDONE_RE =" | head
Exit: 0
Output:
            and factory.vouched(where, folder, factory.accept_path(folder))
            and _accept_state(where, folder) == "PASS"
        )
        return {
            "checks": [{"name": c["name"], "command": c["command"], "passed": passed}
                       for c in checks],
            "person": factory.person_steps(folder),
            "cases": _cases_part(root or folder.parents[2], folder, pre["cases"])
            if _cases_due(pre) else {},
            "undone": undone,
            "assumed": [{"id": d["id"], "text": d["text"],
                         "default": d["options"][0]["option"] if d["options"] else None,
                         "reason": confirms.get(d["id"])} for d in ledger
                        if d["open"] and d["kind"] == "default"],
            "settled": [{"id": d["id"], "text": d["text"], "reason": d["settled"]} for d in ledger
                        if d["settled"]],
            "recover": [recover_item(subject, way) for subject, way in recover],
            "nits": nits,
            "escalations": escalation_lines(root or folder.parents[2], folder, ledger),
        }  # fmt: skip

### Call 8

Command:
    grep -n "def note_items" -A30 plugins/factory/scripts/landing.py; sed -n 3180,3300p tests/test_land.py
Exit: 0
Output:
        tree = _ready(root, "noted", "noted's one")
        folder = _folder(tree)
        (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {PRE}\n- [ ] Page the list\n")
        decision = folder / "decision.md"
        head = "DECISION: READY\n\nFine.\n\n- IMPACT: minor — a test change\n"
        for bad, why in (
            (BUG.replace("bug: med:", "bug: urgent:"), "urgent, not one of high, med, low"),
            (BUG.replace("med: README.md, docs/a.md:", "med: :"), "names no paths"),
            ("- UNDONE: Page the list → bug: med: README.md: Paging\n", "isn't a pre-existing: item"),
        ):  # fmt: skip
            decision.write_text(head + bad)
            code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
            assert batch["batch"] == [], batch
            said = " ".join(batch["excluded"][0]["excluded"])
            assert why in said and "ship it by hand" in said, said
        decision.write_text(head + BUG)
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = batch["batch"]
        assert entry["undone"][0]["shown"].startswith("filed as a bug, med: The second line")
        assert "filed as bugs" in batch["question"]

### Call 9

Command:
    grep -rn "UNDONE" plugins/factory/scripts scripts plugins/factory/skills skills | grep -v "landing.py:3[3-9]" ; sed -n 120,145p plugins/factory/agents/approver.md
Exit: 0
Output:
      nothing anyone receives changed. `/sdlc-factory:land` sets it on the change; a missing line, or
      `major`, keeps its approval the person's.
    - **Each undone item's disposition**, one line per unticked `- [ ]` item in `notes.md`, its text
      exactly as written there: `- UNDONE: <item text> → seed: <title>` to carry it forward as a new
      seed in the register, or `- UNDONE: <item text> → dropped: <reason>` when it is done after all,
      superseded or not worth doing. An item starting `pre-existing:` (a fault a reviewer found in
      code the change didn't touch) may instead be filed as a bug:
      `- UNDONE: <item text> → bug: <severity>: <path>[, <path>…]: <title>`, its severity one of the
      words in the Bugs section of the repo's process doc (`docs.process` in `.sdlc/config.toml`, else
      the plugin's process guide), judged as `/sdlc:bug` would, and the paths the fault is in. Never
      guess a word: with none that fits, carry it as a seed. A word that isn't the doc's, no paths, or
      a bug on any other item keeps the change out of the landing, for `/sdlc:ship`.
      `/sdlc-factory:land` shows them in its question and writes them on the person's yes; an item
      with no line is carried as a seed titled by its own text, never dropped or filed as a bug.
    - **How to recover**, when the prompt names irreversible paths the diff touches: one line per path
      or group, `- RECOVER: <path or glob>: <the way back>`, the command that reverses it or
      `fix forward:` and what the follow-up change would do. The subject is a path, a directory ending
      in `/`, a glob, a comma-separated list of them, or a brace list (`skills/{intent,spec}/SKILL.md`);
      a `(…)` note after one is ignored. A way back that takes steps ends its line with a colon and
      gives them as a list indented under it, each step on its own line; every indented line is shown

### Call 10

Command:
    sed -n 1,60p tests/test_land.py | grep -n "import\|^def \|needs_uv\|ROOT" ; grep -n "^def _ready\|^def _folder\|^def _run\b\|^def _run(" tests/test_land.py; sed -n 3020,3046p tests/test_land.py
Exit: 0
Output:
        folder.mkdir()
        (folder / "notes.md").write_text(NOTES, encoding="utf-8")
        pre = {"undone": {"items": [
            {"line": 3, "text": "Page the drafts list. Fifty a page would match the"},
            {"line": 8, "text": "Rename the flag"},
        ]}}  # fmt: skip
        parts = factory.landing.land_parts(folder, pre)["undone"]
        assert [p.get("seed") for p in parts] == [
            "Page the drafts list.",
            "Rename the flag to what the docs call it",
        ]
        assert [p["line"] for p in parts] == [3, 8], "ticked on its `- [ ]` line"
        (folder / "decision.md").write_text(
            f"DECISION: READY\n\n- UNDONE: {CARRIED} → seed: Page the drafts\n", encoding="utf-8"
        )
        assert factory.landing.land_parts(folder, pre)["undone"][0]["seed"] == "Page the drafts"


    @needs_uv
    def test_the_approver_proposes_dispositions_and_recovery(tmp_path, capsys) -> None:

### Call 11

Command:
    sed -n 3300,3330p tests/test_land.py; sed -n 438,470p tests/test_land.py
Exit: 0
Output:
        )
        (folder / "decision.md").write_text(
            f"DECISION: READY\n\nIt does what it says.\n\n- IMPACT: {impact} — a test change\n",
            encoding="utf-8",
        )
        (tree / "README.md").write_text(f"{first_line}\ntwo\nthree\n", encoding="utf-8")
        if reviewed:
            (folder / "build").mkdir()
            (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
            hashes = factory._tree_hashes(tree, "main")
            factory.snapshot_path(folder, 1).write_text(
                "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
            )
            (folder / "reviews" / "round-1").mkdir(parents=True)
            for role in REVIEWED:
                (folder / "reviews" / "round-1" / f"{role}.md").write_text(
                    _verdict(role), encoding="utf-8"
                )
                _recorded(folder / "reviews" / "round-1" / f"{role}.md")
        return tree

### Call 12

Command:
    uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or wrapped_undone_items_disposition" 2>&1 | tail -25
Exit: 0
Output:
                "  once the docs settle on a name\n"
                "  → dropped: the flag went away in round 2\n",
                encoding="utf-8",
            )
            code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
            [entry] = batch["batch"]
    >       assert entry["undone"][0].get("dropped") == "the flag went away in round 2", entry["undone"]
    E       AssertionError: [{'line': 3, 'text': 'Rename the flag to what the docs call it, once the docs settle on a name', 'seed': 'Rename the flag to what the docs call it, once the docs settle on a name'}]
    E       assert None == 'the flag went away in round 2'
    E        +  where None = <built-in method get of dict object at 0x104b43f40>('dropped')
    E        +    where <built-in method get of dict object at 0x104b43f40> = {'line': 3, 'text': 'Rename the flag to what the docs call it, once the docs settle on a name', 'seed': 'Rename the flag to what the docs call it, once the docs settl

    tests/test_land.py:3363: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_wrapped_undone_item_reads_as_its_one_line_twin[- UNDONE: Rename the flag to what the docs call it, once the docs settle on a name \u2192 seed: Rename the flag-- UNDONE: Rename the flag to what the docs call
    FAILED tests/test_land.py::test_a_wrapped_undone_item_reads_as_its_one_line_twin[- UNDONE: Rename the flag to what the docs call it, once the docs settle on a name \u2192 dropped: the flag went away in round 2-- UNDONE: Rename the flag to w
    FAILED tests/test_land.py::test_a_wrapped_undone_item_reads_as_its_one_line_twin[- UNDONE: pre-existing: README.md:2: the second line says two, and nothing reads it \u2192 bug: med: README.md, docs/a.md: The second line is never read-- UNDO
    FAILED tests/test_land.py::test_a_wrapped_undone_item_stops_at_the_next_item
    FAILED tests/test_land.py::test_land_check_shows_a_wrapped_undone_items_disposition
    5 failed, 237 deselected in 2.47s

### Call 13

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    old='''            f"- UNDONE: {PRE}\\n  → bug: med: README.md,\\n\\n  docs/a.md: The second line is never read",
            ),
        ],
    )'''
    assert old in s
    s=s.replace(old, old[:-2]+''',
        ids=["seed", "dropped", "bug"],
    )''')
    open(p,'w').write(s)
    EOF
    grep -n 'ids=\["seed"' tests/test_land.py
Exit: 0
Output:
    3296:    ids=["seed", "dropped", "bug"],

### Call 14

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    path or group it covers, the way back with the lines under it, `read_recover()`)."""
        path = folder / "decision.md"
        lines ='''
    new='''    path or group it covers, the way back with the lines under it, `read_recover()`). An item
        wrapped onto the lines indented under it (`item_lines()`) reads as written on one line, and a
        line in one pair of backticks as the bare one (`factory.unwrapped()`), as a `- RECOVER:` does
        (368)."""
        path = folder / "decision.md"
        lines ='''
    assert old in s; s=s.replace(old,new)
    old='''    under it indented deeper, up to the first that isn't (blank lines between them skipped, and
        another `- RECOVER:` or `- UNDONE:` line never one of them): those lines follow the first'''
    new='''    under it indented deeper, up to the first that isn't (`item_lines()`: blank lines between
        them skipped, and another `- RECOVER:` or `- UNDONE:` line never one of them, wrapped or not,
        368): those lines follow the first'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py
Exit: 2
Output:
    error: Failed to parse tests/test_land.py:3295:7: Expected an expression or a ')'
    1 file reformatted

### Call 15

Command:
    sed -n 3288,3298p tests/test_land.py; git diff --stat
Exit: 0
Output:
                "    once the docs settle on a name → dropped: the flag went\n"
                "    away in round 2",
            ),
            (
                BUG.rstrip("\n"),
                f"- UNDONE: {PRE}\n  → bug: med: README.md,\n\n  docs/a.md: The second line is never read",
            ),
        ],,
        ids=["seed", "dropped", "bug"],
    )
    def test_a_wrapped_undone_item_reads_as_its_one_line_twin(tmp_path, item, wrapped) -> None:
     plugins/factory/scripts/landing.py | 66 +++++++++++++++++++--------
     tests/test_land.py                 | 93 ++++++++++++++++++++++++++++++++++++++
     2 files changed, 140 insertions(+), 19 deletions(-)

### Call 16

Command:
    uv run --group dev ruff format plugins/factory/scripts/landing.py tests/test_land.py && git diff plugins/factory/scripts/landing.py
Exit: 0
Output:
             if not RECOVER_START.match(bare):
                 continue
    -        indent, under, j = len(line) - len(line.lstrip()), [], i
    -        while j < len(lines):
    -            nxt = lines[j]
    -            if not nxt.strip():
    -                j += 1
    -                continue
    -            if len(nxt) - len(nxt.lstrip()) <= indent or RECOVER_START.match(
    -                factory.unwrapped(nxt)
    -            ):
    -                break
    -            if factory.UNDONE_RE.match(nxt):
    -                break
    -            under.append(nxt.rstrip())
    -            i = j = j + 1
    +        under, i = item_lines(lines, i, len(line) - len(line.lstrip()))
             m = factory.RECOVER_RE.match(bare)
             first = (m.group(2) or "") if m else ""
             if not m or not (first or under):

### Call 17

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    pairs=[('''        bare = factory.unwrapped(nxt)
            if (
                len(nxt) - len(nxt.lstrip()) <= indent
                or RECOVER_START.match(bare)
                or (UNDONE_START.match(bare))
            ):
                break''','''        bare = factory.unwrapped(nxt)
            if len(nxt) - len(nxt.lstrip()) <= indent or ITEM_START.match(bare):
                break'''),
    ('''UNDONE_START = re.compile(r"^\\s*- UNDONE:")
    ''','''UNDONE_START = re.compile(r"^\\s*- UNDONE:")
    ITEM_START = re.compile(r"^\\s*- (?:RECOVER|UNDONE):")
    '''),
    ('''        if under:
                line = " ".join(" ".join([bare, *under]).split())
            else:
                line = bare
    ''','''        line = " ".join(" ".join([bare, *under]).split()) if under else bare
    '''),
    ('''    them skipped, and another `- RECOVER:` or `- UNDONE:` line never one of them, wrapped or not,
        368): those lines follow the first
        line's way back, each on its own line, dedented and indented two spaces, so a numbered list of
        steps is shown and committed whole.''','''    them skipped, and another `- RECOVER:` or `- UNDONE:` line never one of them, wrapped or not,
        368): those lines follow the first line's way back, each on its own line, dedented and
        indented two spaces, so a numbered list of steps is shown and committed whole.'''),
    ]
    for a,b in pairs:
        assert a in s, a; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py
Exit: 1
Output:
    2 files left unchanged
    E501 Line too long (139 > 100)
       --> plugins/factory/scripts/landing.py:400:101
        |
    398 | …E:` line never one of them, wrapped or not,
    399 | …, each on its own line, dedented and
    400 | …s shown and committed whole. An item with no way back on its line or under it doesn't
        |                                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    401 | … bare one, as an `- ESCALATED:` line does
    402 | …when it doesn't read (298 R1, R2). Read by
        |

    Found 1 error.

### Call 18

Command:
    uv run --group dev ruff format plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or wrapped_undone_items_disposition" 2>&1 | tail -15
Exit: 0
Output:
    2 files left unchanged
    All checks passed!
    .....                                                                    [100%]
    5 passed, 237 deselected in 2.32s

### Call 19

Command:
    grep -rln "approver.md" tests/ | head; grep -rn "a bug on any other item" tests/ plugins/ | head
Exit: 0
Output:
    tests/test_archive.py
    tests/test_skills.py
    tests/test_land.py
    plugins/factory/agents/approver.md:137:  a bug on any other item keeps the change out of the landing, for `/sdlc:ship`. A long line may

### Call 20

Command:
    tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A long line may wrap onto lines indented under it'
Exit: 0
Output:
    (Bash completed with no output)

### Call 21

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_land.py -k "undone or recover or proposal or approver or bug or seed"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....................                                                    [100%]
    21 passed in 21.30s

### Call 22

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_land.py tests/test_skills.py tests/test_archive.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  7%]
    ........................................................................ [ 15%]
    ........................................................................ [ 22%]
    ........................................................................ [ 30%]
    ........................................................................ [ 37%]
    ........................................................................ [ 45%]
    ........................................................................ [ 52%]
    ........................................................................ [ 60%]
    ........................................................................ [ 67%]
    ........................................................................ [ 75%]
    ........................................................................ [ 83%]
    ........................................................................ [ 90%]
    ........................................................................ [ 98%]
    .
    Command did not complete within its 600s timeout and was moved to the background (ID: bgo29eafn). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-368-undone-wrapped-lines/eaa9b4b

### Call 23

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-368-undone-wrapped-lines/eaa9b4b2-4d62-44aa-ac12-bbb077d73fd4/tasks/bgo29eafn.output; for i in $(seq 100); do grep -q "passed\|failed\|error" $f && break; sleep 5; done; tail -5 $f; ps aux | grep -c "pytest" 
Exit: 0
Output:
    ........................................................................ [ 98%]
    .................                                                        [100%]
    953 passed in 640.81s (0:10:40)

    [exited with code 0]
    4

## Run 2

Session: eaa9b4b2-4d62-44aa-ac12-bbb077d73fd4
Task: mend
Replaced: fee3605dfda9ae29

### Call 1

Command:
    uv run --group dev ruff format plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or wrapped_undone_items_disposition"
Exit: 0
Output:
    2 files left unchanged
    All checks passed!
    .....                                                                    [100%]
    5 passed, 237 deselected in 7.38s

