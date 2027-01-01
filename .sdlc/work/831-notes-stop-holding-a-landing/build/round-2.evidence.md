# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b0cc346f-e2a4-4bfb-8c63-99277f067907
Task: rework

### Call 1

Command:
    grep -n '_landing_commit' plugins/factory/scripts/*.py | head; sed -n 1515,1560p plugins/factory/scripts/train.py
Exit: 0
Output:
                or factory.round_edits.unmade_edits(tree, folder) != []
            ):
                # A change put back with a done patch round: `land` amends it into the landing commit
                # before `pre` is set, so a later put-back keeps it (456 R18). With an edit no round
                # made, `land` refuses it by name before anything stacks (780).
                return done("commit", name, before=[], by=mine.get("by") or state["by"])
            if mine.get("pre") is None:
                mine["pre"] = head
                mine["on"] = factory._git(tree, "merge-base", f"refs/heads/{base}", head)
        live = train_live(state)  # less any change that left at its commit
        out.update(order=state["order"], live=live)
        if not live:
            return done("done")
        # 2. Each stacked on the one before it. A fix a state from before 456 stored is never made: the
        # reading stops on it once its change sits there, before any gate (R21).
        for name in live:
            mine, tree = state["changes"][name], trees[name]
            if factory._rebasing(tree):
                n = factory.land_round(tree / factory.work_rel(tree) / name)
                # A conflict the resolver must resolve is a failure (596 R9), never a replayed or a

### Call 2

Command:
    grep -n 'def test_the_loops_end_reports_the_notes_of_a_landing_nobody_saw' -A24 tests/test_train.py | tail -6; grep -n '"relanded"' -B3 -A3 plugins/factory/scripts/train.py | head -12
Exit: 0
Stages: 0 0
Output:
    330-
    331-
    332-@needs_uv
    333-def test_a_rerun_resumes_the_train_and_a_second_refuses(tmp_path, capsys) -> None:
    334-    """R19: the train's state lives in the git common dir, never in a tree; a second `--begin`
    335-    refuses while one is under way, and a later reading carries on where it was.
    1115-        "worktree": r["worktree"], "pre": None, "on": None, "stacked": None, "stacking": None,
    1116-        "landed": None, "ejected": None, "failed": None, "fault": None,
    1117-        "rounds_before": factory.land_round(folder),
    1118:        "relanded": _landing_commit(tree, r["change"]) is not None,
    1119-        "depends_on": r["depends_on"], "checks_sha": sha,
    1120-        "checks": factory.landing._checks_now(folder, tree)[0] if sha else [],
    1121-        "findings": findings, "settled": list(settled), "signals": None, "signals_unread": None,
    --
    1219-    undone with the rest; else its pre-train commit, `pre`. A change committed only after its
    1220-    move has no commit before the move to go back to that holds its work."""
    1221-    moved = mine.get("moved") or {}
    1222:    if moved.get("from") and moved.get("state") != "refused" and mine.get("relanded"):

### Call 3

Command:
    uv run --group dev pytest -q tests/test_train.py -k 'commit_made_before_it' 2>&1 | grep -e '^E  ' -e passed -e failed | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: []
    E       assert [] == [{'change': '...checked': []}]
    E
    E         Right contains one more item: {'change': '001-aa', 'shown': ['the copy — it reads flat', 'a test may flake — it leans on a clock'], 'unchecked': []}
    E         Use -v to get more diff
    1 failed, 81 deselected in 1.63s

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); s = p.read_text(); assert s.count(old) == 1, (path, old); p.write_text(s.replace(old, new))
    L = "plugins/factory/scripts/landing.py"
    # drop _train_notes and its call
    rep(L, '''    _train_notes(root, folder)
    ''', '')
    p = Path(L); s = p.read_text()
    start = s.index("def _train_notes(root: Path, folder: Path) -> None:")
    end = s.index("def _train_cleared(root: Path, folder: Path) -> None:")
    s = s[:start] + '''def commit_notes(tree: Path, commit: str) -> dict:
        """The approver's notes landing commit `commit` carries, as `land_message()` wrote them
        (831 R8): `{shown, unchecked}`, each its paragraph's items in order, [] for a paragraph it
        hasn't. Read from the message, so a `decision.md` changed since, or an amend, never differs
        from what the commit says; a message git won't give reads as none."""
        message = factory._git(tree, "log", "-1", "--format=%B", commit) or ""
        found: dict[str, list[str]] = {"shown": [], "unchecked": []}
        for paragraph in message.split("\\n\\n"):
            head, *items = paragraph.strip().splitlines() or [""]
            if key := NOTES_HEADS.get(head):
                found[key] = [i.removeprefix("- ") for i in items]
        return found


    ''' + s[end:]
    p.write_text(s)
    rep(L, '''    for head, lines in (("Retired nits:", retired), ("Carried forward:", carried),
                            ("Dropped:", dropped), ("How to recover:", recover),
                            ("Approver's notes on what went unchecked:", unchecked),
                            ("Approver's notes:", shown), ("Findings seen:", seen)):  # fmt: skip''',
    '''    for head, lines in (("Retired nits:", retired), ("Carried forward:", carried),
                            ("Dropped:", dropped), ("How to recover:", recover),
                            (UNCHECKED_HEAD, unchecked), (SHOWN_HEAD, shown),
                            ("Findings seen:", seen)):  # fmt: skip''')
    rep(L, '''def landed_signals_field(by: str, entry: dict | None) -> tuple[str, str | None]:''',
    '''# The commit's two paragraphs of the approver's notes (831 R7), which `commit_notes()` reads back.
    UNCHECKED_HEAD = "Approver's notes on what went unchecked:"
    SHOWN_HEAD = "Approver's notes:"
    NOTES_HEADS = {UNCHECKED_HEAD: "unchecked", SHOWN_HEAD: "shown"}


    def landed_signals_field(by: str, entry: dict | None) -> tuple[str, str | None]:''')
    T = "plugins/factory/scripts/train.py"
    rep(T, '''        if mine.get("pre") is None:
                mine["pre"] = head
                mine["on"] = factory._git(tree, "merge-base", f"refs/heads/{base}", head)''',
    '''        if mine.get("pre") is None:
                mine["pre"] = head
                mine["on"] = factory._git(tree, "merge-base", f"refs/heads/{base}", head)
                # Its notes as its landing commit carries them, made in this train or before it, past
                # any amend (831 R8): what the loop's end reports of a landing no person saw.
                mine["notes"] = factory.landing.commit_notes(tree, head)''')
    rep(T, '''    `{change, shown, unchecked}` as its landing recorded them (`landing._train_notes()`), in the
        train's order; a change with no notes is left out."""''',
    '''    `{change, shown, unchecked}` as its landing commit carries them, read when the reading first
        met that commit (`landing.commit_notes()`), in the train's order; a change with no notes is
        left out."""''')
    rep("tests/test_train_lifecycle.py",
    '''    "landing._train_notes": "records a live change's notes on its entry, for the loop's end (831)",
    ''', '')
    EOF
    grep -n 'UNCHECKED_HEAD\|SHOWN_HEAD' plugins/factory/scripts/landing.py | head; uv run --group dev pytest -q tests/test_train.py tests/test_train_marshal.py -k 'loops_end_reports or marshal_adds_a_change_that_became' 2>&1 | grep -e '^E  ' -e passed -e failed | head
Exit: 0
Stages: 0 0 0
Output:
    3131:UNCHECKED_HEAD = "Approver's notes on what went unchecked:"
    3132:SHOWN_HEAD = "Approver's notes:"
    3133:NOTES_HEADS = {UNCHECKED_HEAD: "unchecked", SHOWN_HEAD: "shown"}
    3215:                        (UNCHECKED_HEAD, unchecked), (SHOWN_HEAD, shown),
    4 passed, 136 deselected in 18.61s

### Call 5

Command:
    uv run --group dev pytest -q tests/test_train.py -k 'commit_made_before_it' 2>&1 | grep -e '^E  ' -e passed -e failed | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [{'change': '001-aa', 'shown': ['the copy — it reads flat', 'a test may flake — it leans on a clock', 'a later note — the commit never carried it'], 'unchecked': []}]
    E       assert [{'change': '...checked': []}] == [{'change': '...checked': []}]
    E
    E         At index 0 diff: {'change': '001-aa', 'shown': ['the copy — it reads flat', 'a test may flake — it leans on a clock', 'a later note — the commit never carried it'], 'unchecked': []} != {'change': '001-aa', 'shown': ['the copy — it

### Call 6

Command:
    uv run --group dev pytest -q tests/test_land_question.py -k 'shown_notes_are_asked' 2>&1 | grep -e '^E  .*assert' -e passed -e failed | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert {'shown': ['t...nchecked': []} == {'shown': ['t...ewer ran it']}
    1 failed, 96 deselected in 1.10s

### Call 7

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/831-notes-stop-holding-a-landing/plan.md"); s = p.read_text()
    old = "  clause, and `_train_notes()`, which records the notes on the train entry (R3, R4, R6–R8)."
    assert old in s
    s = s.replace(old, "  clause, and `commit_notes()`, which reads the notes back from a landing commit (R3, R4,\n  R6–R8).")
    old = "- `plugins/factory/scripts/train.py`: `unseen_notes()`, and `notes` on the reading and the loop's\n  exit JSON (R8)."
    assert old in s
    s = s.replace(old, "- `plugins/factory/scripts/train.py`: each entry's `notes`, read from its landing commit when the\n  reading first meets it, `unseen_notes()`, and `notes` on the reading and the loop's exit JSON\n  (R8).")
    p.write_text(s)
    EOF
    git grep -n '_train_notes' -- plugins scripts tests docs; uv run --group dev ruff format --check . | tail -1; uv run --group dev ruff check . | tail -1; uv run --group dev pytest -q tests/test_train_lifecycle.py -k left_out tests/test_land_question.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    577 files already formatted
    All checks passed!
    2 passed, 139 deselected in 1.33s
    [This command modified 1 file you've previously read: .sdlc/work/831-notes-stop-holding-a-landing/plan.md. Call Read before editing.]

### Call 8

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 831 > /tmp/p831/check3.out 2>&1; echo "exit $?"; grep -n 'FAILED\|Remote gate\|Validation passed\| passed in\|failed' /tmp/p831/check3.out | tail -10
Exit: 0
Stages: 0 0
Output:
    exit 1
    5:Remote gate run 53173845848 dispatched
    100:FAILED tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[train] - AssertionError: only train.py calls these; they should move: ['commit_notes']
    102:1 failed, 2497 passed, 32 skipped in 528.96s (0:08:48)
    134:FAILED tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[train] - AssertionError: only train.py calls these; they should move: ['commit_notes']
    135:Remote gate red (red at gate (1): pytest): run 53173845848

### Call 9

Command:
    python3 - <<'EOF'
    from pathlib import Path
    L = Path("plugins/factory/scripts/landing.py"); s = L.read_text()
    start = s.index("def commit_notes(tree: Path, commit: str) -> dict:")
    end = s.index("def _train_cleared(root: Path, folder: Path) -> None:")
    fn = s[start:end]
    L.write_text(s[:start] + s[end:])
    fn = fn.replace("if key := NOTES_HEADS.get(head):", "if key := factory.landing.NOTES_HEADS.get(head):")
    fn = fn.replace("as `land_message()` wrote them", "as `landing.land_message()` wrote them")
    T = Path("plugins/factory/scripts/train.py"); t = T.read_text()
    anchor = "def unseen_notes(state: dict) -> list[dict]:"
    assert t.count(anchor) == 1
    t = t.replace(anchor, fn + anchor)
    t = t.replace("mine[\"notes\"] = factory.landing.commit_notes(tree, head)", "mine[\"notes\"] = commit_notes(tree, head)")
    t = t.replace("read when the reading first\n    met that commit (`landing.commit_notes()`)", "read when the reading first\n    met that commit (`commit_notes()`)")
    T.write_text(t)
    Q = Path("tests/test_land_question.py"); q = Q.read_text()
    q = q.replace("factory.landing.commit_notes(tree, \"HEAD\")", "factory.train.commit_notes(tree, \"HEAD\")")
    Q.write_text(q)
    L2 = Path("plugins/factory/scripts/landing.py"); s = L2.read_text()
    s = s.replace("which `commit_notes()` reads back.", "which `train.commit_notes()` reads back.")
    L2.write_text(s)
    EOF
    git grep -n 'commit_notes' -- plugins tests; uv run --group dev ruff format --check . | tail -1; uv run --group dev ruff check . | tail -1; uv run --group dev pytest -q tests/test_modules.py -k 'line_between_landing' 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:3130:# The commit's two paragraphs of the approver's notes (831 R7), which `train.commit_notes()` reads back.
    plugins/factory/scripts/train.py:1552:            mine["notes"] = commit_notes(tree, head)
    plugins/factory/scripts/train.py:4194:def commit_notes(tree: Path, commit: str) -> dict:
    plugins/factory/scripts/train.py:4212:    met that commit (`commit_notes()`), in the train's order; a change with no notes is
    tests/test_bugs.py:1494:def _commit_notes(root: Path, capsys, *notes: str, source=None) -> tuple[int, dict]:
    tests/test_bugs.py:1518:    code, out = _commit_notes(checkout, capsys, TWO, THREE, source=edits)
    tests/test_bugs.py:1539:    code, out = _commit_notes(root, capsys, TWO, THREE, source=edits)
    tests/test_bugs.py:1577:    code, out = _commit_notes(root, capsys, TWO)
    tests/test_bugs.py:1638:    code, out = _commit_notes(root, capsys, TWO)
    tests/test_land_question.py:132:    read = factory.train.commit_notes(tree, "HEAD")
    577 files already formatted
    Found 1 error.
    3 passed, 253 deselected in 10.48s
    [This command modified 3 files you've previously read: tests/test_land_question.py, plugins/factory/scripts/train.py, plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 10

Command:
    uv run --group dev ruff check . | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 831 > /tmp/p831/check4.out 2>&1; echo "exit $?"; grep -n 'FAILED\|Remote gate\|Validation passed\| passed in' /tmp/p831/check4.out | tail -8
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    exit 0
    5:Remote gate run 53175094527 dispatched
    7:Remote gate passed: run 53175094527
    57:✔ Validation passed
    102:✔ Validation passed

### Call 11

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/831-notes-stop-holding-a-landing/plan.md"); s = p.read_text()
    for old, new in [("  clause, and `commit_notes()`, which reads the notes back from a landing commit (R3, R4,\n  R6–R8).",
                      "  clause, and the heads' names, which the train reads back (R3, R4, R6–R8)."),
                     ("- `plugins/factory/scripts/train.py`: each entry's `notes`, read from its landing commit when the\n  reading first meets it,",
                      "- `plugins/factory/scripts/train.py`: `commit_notes()`, and each entry's `notes`, read from its\n  landing commit when the reading first meets it,")]:
        assert old in s, old
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 18,25p .sdlc/work/831-notes-stop-holding-a-landing/plan.md; git status --short | grep -v '^ M'
Exit: 0
Stages: 0 0
Output:
    - `plugins/factory/scripts/landing.py`: `decision_unchecked()`, `land_parts()`'s `unchecked`, the
      `shown` signal read from it alone, the dialog's and the commit's two heads, the question's
      clause, and the heads' names, which the train reads back (R3, R4, R6–R8).
    - `plugins/factory/scripts/train.py`: `commit_notes()`, and each entry's `notes`, read from its
      landing commit when the reading first meets it, `unseen_notes()`, and `notes` on the reading and the loop's exit JSON
      (R8).
    - `plugins/factory/scripts/run_state.py`: `unreasoned()`'s docstring (R5).
    - `plugins/factory/agents/approver.md`: the `- UNCHECKED:` line (R1).
    ?? .sdlc/work/

