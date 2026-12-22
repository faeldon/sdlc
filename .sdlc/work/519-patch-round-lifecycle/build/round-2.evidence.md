# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ac21afbf-7168-4282-b0c9-e52f6e4a1640
Task: rework

### Call 1

Command:
    cat .sdlc/work/519-patch-round-lifecycle/reviews/round-1/verified.md; ls .sdlc/work/519-patch-round-lifecycle/reviews/round-1 .sdlc/work/519-patch-round-lifecycle/build; cat .sdlc/work/519-patch-round-lifecycle/decisions.md 2>/dev/null; git status --short; grep -n "_base_ignored\|_patch_item\|untracked_outside" plugins/factory/scripts/*.py; grep -n "^def _base_ignored" -A22 plugins/factory/scripts/landing.py; grep -n "^def untracked_outside" -A16 plugins/factory/scripts/landing.py
Exit: 0
Output:
    3446-        with tempfile.TemporaryDirectory() as scratch:
    3447-            where = Path(scratch)
    3448-            for rel in rules:
    3411:def untracked_outside(entries: list[tuple[str, str]], root: Path, own: Path) -> list[str]:
    3412-    """Every untracked path in `_status_entries()`'s `entries` for checkout `root` outside folder
    3413-    `own` and `STATE_FILES`, those the base branch ignores included (515 R1): the one reader of
    3414-    both. The folder is named by its resolved path, so a worktree reached through a symlink still
    3415-    leaves it out. Each caller names its exemption, and the two differ on purpose. The landing
    3416-    (`_ship_args()`, `_amend_record()`, `_amend_patch()`) passes the change's own folder, since it
    3417-    decides what this change's commit may take: a file in another change's folder is a stray,
    3418-    refused by name. The build gate passes `.sdlc/work` whole, since its `Untracked:` count says
    3419-    whether a check reading git's index ran blind to a code path, and leaves out every change
    3420-    folder as `SDLC_CHANGED` does (`_changed_with_fork()`)."""
    3421-    rel = own.resolve().relative_to(root.resolve()).as_posix() + "/"
    3422-    state = {f".sdlc/{name}" for name in STATE_FILES}
    3423-    return [p for xy, p in entries if xy == "??" and not p.startswith(rel) and p not in state]
    3424-
    3425-
    3426-def _base_ignored(root: Path, paths: list[str]) -> set[str]:
    3427-    """Which of `paths` (root-relative, POSIX) the base branch's committed ignore rules ignore

### Call 2

Command:
    grep -n "def test_a_put_back_changes_unreviewed_patch" -A62 tests/test_land.py; grep -n "def test_a_stopped_rounds_changes_outlive" -A28 tests/test_patch_round.py
Exit: 0
Output:
    485-    where = factory.patch_path(folder, 1, "reviews")
    486-    where.mkdir(parents=True)
    487-    (where / "code.md").write_text("VERDICT: CHANGES\n- CHANGE: a.py:1: say more\n", "utf-8")
    488-    ended = {"round": 1, "next": "stop", "why": "the review asked for 1 change(s)"}
    489-    assert factory.patch_round._record_patch_end(root, folder, ended) is None
    490-    line = "patch-1: code: a.py:1: say more"
    491-    assert _patch(root, capsys)[1]["kept"] == [line]
    492-    _stop_on_a_red_gate(root, capsys, 2)
    493-    assert _start(root, capsys)[1]["patch"]["kept"] == [line]
    494-    assert _patch(root, capsys)[1]["kept"] == [line]
    495-    _to_done(root, capsys, 3)
    496-    assert _start(root, capsys)[1]["patch"]["kept"] == []
    497-
    498-
    499-@pytest.mark.portable
    500-def test_every_patch_step_has_a_readme_row() -> None:
    501-    """R14: the factory README's patch table has one row for each of `PATCH_STEPS`, and no other."""
    502-    text = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    503-    table = text.split("<!-- patch steps -->", 2)
    504-    assert len(table) == 3, "the README marks its patch table"

### Call 3

Command:
    cat > /tmp/r2.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p=Path(path); s=p.read_text()
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s)
    sub("tests/test_land.py",
    ('''    never one that can't land, until `land` amends it in. A reviewed round gives none, nor does an
        unreviewed one before it; a round whose ask record won't read gives `no snapshot`."""
    ''','''    until `land` amends it in. A file the base ignores and the branch's older rules don't is in
        neither the signal nor the commit: it stays in the worktree, and is no stray to a later round
        it was there before. A reviewed round gives no signal, nor does an unreviewed one before it; a
        round whose ask record won't read gives `no snapshot`."""
    '''),
    ('''        ask = f"DIRECTION: R1\\nBASE-TREE: {factory.worktree_tree(tree)}\\n"
            factory._vouch(tree, folder, factory.patch_path(folder, k, "ask"), ask)
    ''','''        ask = f"DIRECTION: R1\\nBASE-TREE: {factory.worktree_tree(tree)}\\n"
            ask += "UNTRACKED: out/gate.log\\n" if (tree / "out" / "gate.log").exists() else ""
            factory._vouch(tree, folder, factory.patch_path(folder, k, "ask"), ask)
    '''),
    ('''    (tree / "out" / "gate.log").unlink()
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert "patched.txt" in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
        assert unreviewed() == [], "amended in"
    ''','''    def amended(k: int, text: str) -> None:
            code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
            assert (code, out["state"]) == (0, "committed"), out
            assert _git(tree, "show", "HEAD:patched.txt") == text
            assert "out/gate.log" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
            assert (tree / "out" / "gate.log").is_file(), "left where it is"
            record = factory.patch_path(folder, k, "amended")
            assert record.read_text(encoding="utf-8") == "patched.txt\\n"

        amended(1, "said more")
        assert unreviewed() == [], "amended in"
    '''),
    ('''    assert unreviewed() == [], "a reviewed round, and what came before it"
    ''','''    assert unreviewed() == [], "a reviewed round, and what came before it"
        amended(3, "said it better")


    @needs_uv
    def test_a_patch_amends_in_a_tracked_file_the_base_ignores(tmp_path, capsys) -> None:
        """519 R5: a file the landing commit holds always lands, the base ignoring it or not: a patch
        round that deletes one names it in the signal, and `land` takes the deletion in."""
        root = _repo(tmp_path)
        tree = _ready(root, "patched", "patched's one")
        folder = _folder(tree)
        (tree / "out").mkdir()
        (tree / "out" / "kept.txt").write_text("kept\\n", encoding="utf-8")
        _git(tree, "add", "--", "out/kept.txt")
        assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
        (root / ".gitignore").write_text(".claude/worktrees/\\nout/\\n", encoding="utf-8", newline="\\n")
        _git(root, "commit", "-q", "-am", "main ignores out/")
        ask, text = factory.patch_path(folder, 1, "ask"), "DIRECTION: R1\\nBASE-TREE: "
        text += f"{factory.worktree_tree(tree)}\\n"
        factory._vouch(tree, folder, ask, text)
        ask.write_text(text, encoding="utf-8", newline="\\n")
        (tree / "out" / "kept.txt").unlink()
        ended = {"round": 1, "next": "done", "review": {"due": False}}
        assert factory.patch_round._record_patch_end(tree, folder, ended) is None
        assert factory.landing.patch_unreviewed(tree, folder) == ["out/kept.txt"]
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert "out/kept.txt" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
        assert _git(tree, "status", "--porcelain") == ""
    '''),
    ('''@needs_uv
    def test_a_patched_landing_whose_commit_failed_keeps_its_paragraph_on_rerun(
    ''','''@needs_uv
    def test_a_first_landing_names_no_patched_path_the_base_ignores(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """519 R5: a file a patch round left that the base ignores, which `ship --leave` keeps out of a
        first landing's commit, isn't in the round's `.amended` record either."""
        root = _repo(tmp_path)
        tree = _patched_at_test(root, capsys, monkeypatch, "patched")
        (tree / "out").mkdir()
        (tree / "out" / "gate.log").write_text("passed\\n", encoding="utf-8")
        (root / ".gitignore").write_text(".claude/worktrees/\\nout/\\n", encoding="utf-8", newline="\\n")
        _git(root, "commit", "-q", "-am", "main ignores out/")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert "out/gate.log" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
        amended = factory.patch_path(_folder(tree), 1, "amended")
        assert amended.read_text(encoding="utf-8") == "patched.txt\\n"


    @needs_uv
    def test_a_patched_landing_whose_commit_failed_keeps_its_paragraph_on_rerun(
    '''),
    )
    sub("tests/test_patch_round.py",
    ('''    """519 R4: the changes a stopped patch round's review asked for are offered again when the
        round sent to build them stopped too, on a red gate that leaves no review of its own; once a
        round that names them is done, no more."""
    ''','''    """519 R4: the changes a stopped patch round's review asked for are offered again when the
        round sent to build them stopped too, on a red gate that leaves no review of its own or on its
        own review's changes, offered beside them; once a round that names them is done, no more."""
    '''),
    ('''    assert _patch(root, capsys)[0] == 0
        where = factory.patch_path(folder, 1, "reviews")
        where.mkdir(parents=True)
        (where / "code.md").write_text("VERDICT: CHANGES\\n- CHANGE: a.py:1: say more\\n", "utf-8")
        ended = {"round": 1, "next": "stop", "why": "the review asked for 1 change(s)"}
        assert factory.patch_round._record_patch_end(root, folder, ended) is None
        line = "patch-1: code: a.py:1: say more"
        assert _patch(root, capsys)[1]["kept"] == [line]
        _stop_on_a_red_gate(root, capsys, 2)
        assert _start(root, capsys)[1]["patch"]["kept"] == [line]
        assert _patch(root, capsys)[1]["kept"] == [line]
        _to_done(root, capsys, 3)
        assert _start(root, capsys)[1]["patch"]["kept"] == []
    ''','''
        def asked_for(k: int, change: str) -> None:
            where = factory.patch_path(folder, k, "reviews")
            where.mkdir(parents=True)
            (where / "code.md").write_text(f"VERDICT: CHANGES\\n- CHANGE: {change}\\n", "utf-8")
            ended = {"round": k, "next": "stop", "why": "the review asked for 1 change(s)"}
            assert factory.patch_round._record_patch_end(root, folder, ended) is None

        assert _patch(root, capsys)[0] == 0
        asked_for(1, "a.py:1: say more")
        line, other = "patch-1: code: a.py:1: say more", "patch-3: code: b.py:2: say why"
        assert _patch(root, capsys)[1]["kept"] == [line]
        _stop_on_a_red_gate(root, capsys, 2)
        assert _start(root, capsys)[1]["patch"]["kept"] == [line]
        assert _patch(root, capsys)[1]["kept"] == [line]
        asked_for(3, "b.py:2: say why")
        assert _patch(root, capsys)[1]["kept"] == [other, line], "both rounds' own review changes"
        ask = factory.patch_path(folder, 4, "ask").read_text(encoding="utf-8")
        assert f"KEPT: {other}\\nKEPT: {line}\\n" in ask, ask
        _to_done(root, capsys, 4)
        assert _start(root, capsys)[1]["patch"]["kept"] == []
    '''),
    )
    EOF
    python3 /tmp/r2.py; uv run --group dev pytest -q tests/test_land.py tests/test_patch_round.py -k "put_back_changes_unreviewed or amends_in_a_tracked or first_landing_names or outlive" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-240
Exit: 0
Output:
            (tree / "out" / "gate.log").write_text("passed\n", encoding="utf-8")
    E       AssertionError: assert 'out/gate.log\npatched.txt\n' == 'patched.txt\n'
    E
    E         + out/gate.log
    E           patched.txt
    E       AssertionError: assert 'out/gate.log' not in ['.gitignore', '.sdlc/last-id', '.sdlc/work/001-patched/build/patch-1.amended', '.sdlc/work/001-patched/build/patch-1.ask.md', '.sdlc/work/001-patched/build/patch-1.done.md', '.sdlc/work/
    E        +  where ['.gitignore', '.sdlc/last-id', '.sdlc/work/001-patched/build/patch-1.amended', '.sdlc/work/001-patched/build/patch-1.ask.md', '.sdlc/work/001-patched/build/patch-1.done.md', '.sdlc/work/001-patched/build/patch-1.snapshot'
    E        +    where <built-in method splitlines of str object at 0xc19140a80> = '.gitignore\n.sdlc/last-id\n.sdlc/work/001-patched/build/patch-1.amended\n.sdlc/work/001-patched/build/patch-1.ask.md\...rk/001-patched/reviews/round-1/test.md\
    E        +      where '.gitignore\n.sdlc/last-id\n.sdlc/work/001-patched/build/patch-1.amended\n.sdlc/work/001-patched/build/patch-1.ask.md\...rk/001-patched/reviews/round-1/test.md\n.sdlc/work/001-patched/runs/land-step.md\nREADME.md\nout/
    E       AssertionError: assert [] == ['out/kept.txt']
    E
    E         Right contains one more item: 'out/kept.txt'
    E         Use -v to get more diff
    FAILED tests/test_land.py::test_a_first_landing_names_no_patched_path_the_base_ignores
    FAILED tests/test_land.py::test_a_put_back_changes_unreviewed_patch_is_a_signal
    FAILED tests/test_land.py::test_a_patch_amends_in_a_tracked_file_the_base_ignores
    3 failed, 1 passed, 326 deselected in 7.26s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_patch_round.py -k "put_back_changes_unreviewed or amends_in_a_tracked or first_landing_names or outlive" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-240
Exit: 0
Output:
    4 passed, 326 deselected in 7.63s

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/landing.py"); s=p.read_text()
    a='''    listed = factory._git_z(root, "ls-files", "-z", "--", *paths) if paths else None
        tracked = set(listed or [])
    '''
    b='''    listed = factory._git_z(root, "ls-files", "-z", "--", *paths) if paths else []
        if listed is None:
            return {}, f"git couldn't read which of patch round {k}'s paths it tracks"
        tracked = set(listed)
    '''
    assert s.count(a)==1; p.write_text(s.replace(a,b))
    EOF
    sed -n 3022,3042p plugins/factory/scripts/landing.py
Exit: 0
Output:
        (`patch_unreviewed()`) take. Or why it can't."""
        if ask is None:
            return {}, f"patch round {k}'s ask record won't read"
        _, paths = factory.patch_round._patch_diff(root, ask["base"])
        if paths is None:
            return {}, f"git couldn't read patch round {k}'s diff or the worktree's status"
        # A path git never tracked and now gone (an untracked file there as the round opened,
        # removed since) differs from the round's tree but has nothing to stage.
        listed = factory._git_z(root, "ls-files", "-z", "--", *paths) if paths else []
        if listed is None:
            return {}, f"git couldn't read which of patch round {k}'s paths it tracks"
        tracked = set(listed)
        left = _base_ignored(root, [p for p in paths if p not in tracked])
        paths = [p for p in paths if p in tracked or p not in left and (root / p).exists()]
        return {
            "k": k, "ask": ask, "paths": paths, "line": _patched_line(folder, k, ask),
            "record": factory.patch_path(folder, k, "amended"),
            "text": "".join(f"{p}\n" for p in paths) or "none\n",
        }, None  # fmt: skip

### Call 6

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_patch_round.py -k "put_back_changes_unreviewed or amends_in_a_tracked or first_landing_names or outlive" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260
Exit: 0
Output:
    E       AssertionError: {'change': '001-patched', 'state': 'refused', 'refusals': ["untracked outside the change's folder, there before patch round 2 opened: out/gate.log"], 'filed_nits': []}
    E       assert (1, 'refused') == (0, 'committed')
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff
    E       AssertionError: both rounds' own review changes
    E       assert ['patch-3: co...y:2: say why'] == ['patch-3: co...:1: say more']
    E
    E         Right contains one more item: 'patch-1: code: a.py:1: say more'
    E         Use -v to get more diff
    FAILED tests/test_land.py::test_a_put_back_changes_unreviewed_patch_is_a_signal
    FAILED tests/test_patch_round.py::test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them
    2 failed, 2 passed, 326 deselected in 7.61s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_land.py -k "amends_in_a_tracked" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: assert [] == ['out/kept.txt']
    E
    E         Right contains one more item: 'out/kept.txt'
    E         Use -v to get more diff
    FAILED tests/test_land.py::test_a_patch_amends_in_a_tracked_file_the_base_ignores
    1 failed, 314 deselected in 1.04s

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path(".sdlc/work/519-patch-round-lifecycle/plan.md"); s=p.read_text()
    a='''  `patch_unreviewed()`, which reuses `patch_unamended()`, `_patch_item()` and `_unlanded()`; the
      `REVIEWED:`'''
    b='''  `patch_unreviewed()`, which reuses `patch_unamended()` and `_patch_item()`; `_patch_item()`
      itself leaves out an untracked file the base ignores, so the signal, the `.amended` record and
      what is staged are one list, at the first landing commit too, and `_amend_patch()` no longer
      calls such a file, left by an earlier round's amend, a stray; the `REVIEWED:`'''
    assert a in s; s=s.replace(a,b)
    a='''- R5: `test_land.py::test_a_put_back_changes_unreviewed_patch_is_a_signal`.
    '''
    b='''- R5: `test_land.py::test_a_put_back_changes_unreviewed_patch_is_a_signal`,
      `::test_a_patch_amends_in_a_tracked_file_the_base_ignores` and
      `::test_a_first_landing_names_no_patched_path_the_base_ignores`.
    '''
    assert a in s; p.write_text(s.replace(a,b))
    EOF
    git diff plugins/factory/scripts/patch_round.py | tail -25; git grep -n "there before the round\|takes the round's paths\|commit$" -- plugins/factory/README.md plugins/factory/skills docs | head; grep -n "amended" plugins/factory/README.md docs/REFERENCE.md | cut -c1-200
Exit: 0
Output:
             reviews = patch_reviews(folder, k, list(factory.run_records.REVIEWERS))
    -        asked = [f"patch-{k}: {role}: {c}" for role, r in reviews.items() for c in r["changes"]]
    -        if asked:
    -            out += asked
    -            break
    +        out += [f"patch-{k}: {role}: {c}" for role, r in reviews.items() for c in r["changes"]]
         return out


    docs/REFERENCE.md:896:  or commit that did it), `wontfix`, `not-a-bug` or `duplicate`. `inbox-commit
    docs/REFERENCE.md:912:`Issue:` line removed by hand) goes back to triage, with a comment saying so, unless a commit
    docs/REFERENCE.md:2652:(`auto` asks no one, so its zero says nothing about a skill's rules). An older `Close` commit
    docs/REFERENCE.md:2661:never the text itself) as `words=` on each `Sdlc-Stage` and on `Sdlc-Totals`. A `Close` commit
    plugins/factory/skills/build/SKILL.md:171:build is gated). `start` also gives `head`, the commit
    plugins/factory/skills/build/patch-round.md:78:`unreviewed` signal at the landing, and a change a train put back takes the round's paths into its
    plugins/factory/README.md:218:  only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same
    plugins/factory/README.md:257:  folder; a done patch round on it is amended into that commit (`Patched (patch-<k>): …`) when
    plugins/factory/README.md:811:(patch-<k>): …` paragraph and its `build/patch-<k>.amended` record, so one `land` takes it and
    plugins/factory/README.md:1228:  build/patch-<k>.amended       the paths a landing took into the change's commit: its first
    docs/REFERENCE.md:545:build when a patch round's paths, amended in, are all that changed since and touch no

### Call 9

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_patch_round.py tests/test_patch_lifecycle.py tests/test_modules.py -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ........................................................................ [ 27%]
    ........................................................................ [ 41%]
    ........................................................................ [ 55%]
    ........................................................................ [ 68%]
    ........................................................................ [ 82%]
    ........................................................................ [ 96%]
    ...................                                                      [100%]
    523 passed in 74.37s (0:01:14)

### Call 10

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ...............................s........................................ [ 56%]
    ........................................................................ [ 70%]
    ........................................................................ [ 85%]
    ........................................................................ [ 99%]
    ....                                                                     [100%]
    507 passed, 1 skipped in 184.54s (0:03:04)

### Call 11

Command:
    uv run ruff check . && uv run ruff format --check .
Exit: 1
Output:
    E501 Line too long (101 > 100)
        --> plugins/factory/scripts/landing.py:3074:101
         |
    3072 |     `Patched (patch-<k>): …` paragraph (`_patched_line()`) put just before the message's last
    3073 |     paragraph, its trailers, once. Refused, naming them, while an untracked path outside the folder
    3074 |     that the ask record listed as there before the round is still there, but for one the base ignores
         |                                                                                                     ^
    3075 |     (`_base_ignored()`), which an earlier round's amend may have left. `build/patch-<k>.amended`,
    3076 |     vouched, names the paths, so a rerun amends nothing twice. A round done before the first
         |

    Found 1 error.

### Call 12

Command:
    rm -f /tmp/r2.py; git status --short; git rev-parse --short HEAD
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_land.py
     M tests/test_patch_round.py
    ?? .sdlc/work/519-patch-round-lifecycle/
    ?? tests/test_patch_lifecycle.py
    59484b03

### Call 13

Command:
    uv run ruff check . && uv run ruff format --check .
Exit: 0
Output:
    All checks passed!
    459 files already formatted

