# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: eaa9b4b2-4d62-44aa-ac12-bbb077d73fd4
Task: rework

### Call 1

Command:
    sed -n 3274,3345p tests/test_land.py
Exit: 0
Output:
            "- UNDONE: Trim the docs\n"
            "  → dropped: done\n"
            "Fine.\n"
            "- RECOVER: db/: as the admin:\n"
            "  1. Open the console.\n"
            "  - UNDONE: Sort the list\n"
            "    → seed: Sorting\n",
            encoding="utf-8",
        )
        undone, recover = factory.landing.read_proposals(folder)
        assert undone == {
            "Page the list": ("seed", "Paging"),
            "Rename the flag": ("dropped", "gone"),
            "Trim the docs": ("dropped", "done"),
            "Sort the list": ("seed", "Sorting"),
        }, undone
        assert recover == [
            ("deploy/", "fix forward: redeploy"),
            ("db/", "as the admin:\n  1. Open the console."),
        ], recover

### Call 2

Command:
    grep -n "^WRAPPED_RE" -B3 -A3 plugins/factory/scripts/factory.py
Exit: 0
Output:
    466-# A line in one pair of backticks, round all of it past its indent or round what follows its
    467-# bullet: an approver that wraps its `- ESCALATED:` line still gives it (246). Nothing else
    468-# before the bullet is read, so a quoted example in prose is never a reason.
    469:WRAPPED_RE = re.compile(r"^(\s*)(?:`(- .*)`|(- )`(.*)`)\s*$")
    470-LOOK_SOURCE_RE = re.compile(r"^approver round (\d+)$")
    471-SETTLED = " → settled by the approver: "
    472-# The answer `/sdlc-factory:decide` writes when the person keeps the default the build assumed.

### Call 3

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    pairs=[('''            "  docs/a.md: The second line is never read",
            ),
        ],
        ids=["seed", "dropped", "bug"],
    )''','''            "  docs/a.md: The second line is never read",
            ),
            (
                f"- UNDONE: {WRAP_NOTE} → seed: Rename the flag",
                f"`- UNDONE: {WRAP_NOTE} → seed: Rename the flag`",
            ),
        ],
        ids=["seed", "dropped", "bug", "backticked"],
    )'''),
    ('''    disposition, a bug's severity, paths and title included."""
        folder = tmp_path / "001-wrapped"''','''    disposition, a bug's severity, paths and title included; and a line in one pair of backticks
        reads as the bare one (`factory.unwrapped()`)."""
        folder = tmp_path / "001-wrapped"'''),
    ('''    `- UNDONE:` line, whose first line alone doesn't read."""''','''    `- UNDONE:` line, whose first line alone doesn't read; a backticked next item stops it too,
        and reads as the bare one."""'''),
    ('''        "  → dropped: done\\n"
            "Fine.\\n"''','''        "  → dropped: done\\n"
            "  `- UNDONE: Ship the docs → seed: Shipping`\\n"
            "  - `RECOVER: secrets/: fix forward: rotate`\\n"
            "Fine.\\n"'''),
    ('''        "Trim the docs": ("dropped", "done"),
            "Sort''','''        "Trim the docs": ("dropped", "done"),
            "Ship the docs": ("seed", "Shipping"),
            "Sort'''),
    ('''        ("deploy/", "fix forward: redeploy"),
            ("db/"''','''        ("deploy/", "fix forward: redeploy"),
            ("secrets/", "fix forward: rotate"),
            ("db/"'''),
    ]
    for a,b in pairs:
        assert s.count(a)==1, a; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    uv run --group dev ruff format --check tests/test_land.py && uv run --group dev ruff check tests/test_land.py && uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or wrapped_undone_items_disposition"
Exit: 0
Output:
    1 file already formatted
    All checks passed!
    ......                                                                   [100%]
    6 passed, 237 deselected in 2.14s

### Call 5

Command:
    cp plugins/factory/scripts/landing.py /tmp/landing368.bak && python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    a='''        bare = factory.unwrapped(line)
            if not UNDONE_START.match(bare):'''
    b='''        bare = line
            if not UNDONE_START.match(bare):'''
    assert a in s; s=s.replace(a,b)
    a='''        bare = factory.unwrapped(nxt)
            if len(nxt)'''
    assert a in s; s=s.replace(a,'''        bare = nxt
            if len(nxt)''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone_item" 2>&1 | grep -E "FAILED|passed|failed"; cp /tmp/landing368.bak plugins/factory/scripts/landing.py && git diff --stat
Exit: 0
Output:
    FAILED tests/test_land.py::test_a_wrapped_undone_item_reads_as_its_one_line_twin[backticked]
    FAILED tests/test_land.py::test_a_wrapped_undone_item_stops_at_the_next_item
    2 failed, 4 passed, 237 deselected in 1.51s
     plugins/factory/agents/approver.md |   6 ++-
     plugins/factory/scripts/landing.py |  70 ++++++++++++++++---------
     tests/test_land.py                 | 104 +++++++++++++++++++++++++++++++++++++
     3 files changed, 154 insertions(+), 26 deletions(-)

### Call 6

Command:
    uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or wrapped_undone_items_disposition"
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 237 deselected in 1.37s

