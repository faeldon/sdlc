# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3cf23fa0-8c4e-4c94-89f9-29f34b6d3069
Task: rework

### Call 1

Command:
    grep -n "nowhere\|def test_probe_paths" -A8 tests/test_folder_ignores.py | head -30; grep -n "def test_ship_ignores_a_hidden" -A12 tests/test_folder_ignores.py
Exit: 0
Output:
    105-    for part in ("runs", "build", "reviews"):
    106-        assert any(p.split("/")[0] == part and "/" in p for p in probes), part
    107-    assert set(sdlc.TIER_ARTIFACTS[2]) <= set(probes)
    108-    assert all("\\" not in p for p in probes)
    109-
    110-
    111-# R4.
    227:def test_ship_ignores_a_hidden_ignored_file(tmp_path: Path, capsys) -> None:
    228-    root = _repo(tmp_path)
    229-    tree, folder = _opened(root)
    230-    _ignore(tree, ".DS_Store\n*.swp\n")
    231-    (folder / "runs").mkdir(exist_ok=True)
    232-    for rel in (".DS_Store", "runs/.DS_Store", ".intent.md.swp"):
    233-        (folder / rel).write_text("x\n", encoding="utf-8")
    234-    assert sdlc.cmd_ship(tree, "001") == 0, capsys.readouterr().err
    235-    staged = _git(tree, "diff", "--cached", "--name-only").splitlines()
    236-    assert f".sdlc/work/{folder.name}/intent.md" in staged
    237-    assert not any("DS_Store" in p or p.endswith(".swp") for p in staged)
    238-
    239-

### Call 2

Command:
    python3 - <<'EOF'
    p='tests/test_folder_ignores.py'
    s=open(p).read()
    def rep(old,new):
        global s; assert s.count(old)==1,old; s=s.replace(old,new)
    rep('''    assert sdlc.folder_ignores(tmp_path / "nowhere") is None
    ''','''    errors: list[str] = []
        assert sdlc.folder_ignores(tmp_path / "nowhere", errors=errors) is None
        assert errors and errors[0], "git's words, for ship's refusal (R11)"
    ''')
    rep('''    assert set(sdlc.TIER_ARTIFACTS[2]) <= set(probes)
    ''','''    assert set(sdlc.TIER_ARTIFACTS[2]) <= set(probes)
        core = {"notes.md", sdlc.FINDINGS, sdlc.ENTRIES, sdlc.CHECKS}
        assert core | set(sdlc.factory_records.RECORD_PROBES) <= set(probes)
    ''')
    rep('''    _ignore(tree, ".DS_Store\\n*.swp\\n")
        (folder / "runs").mkdir(exist_ok=True)
        for rel in (".DS_Store", "runs/.DS_Store", ".intent.md.swp"):''','''    _ignore(tree, ".DS_Store\\n*.swp\\nThumbs.db\\n")
        (folder / "runs").mkdir(exist_ok=True)
        for rel in (".DS_Store", "runs/.DS_Store", ".intent.md.swp", "Thumbs.db"):''')
    rep('''    assert not any("DS_Store" in p or p.endswith(".swp") for p in staged)
    ''','''    assert not any("DS_Store" in p or p.endswith((".swp", "Thumbs.db")) for p in staged)
    ''')
    rep('''# R10.
    ''','''def test_ship_refuses_an_ignored_plugin_file_no_probe_names(tmp_path: Path, capsys) -> None:
        """R9: the files in the folder are asked about too, so a later round's record, which no
        probe names, is caught."""
        root = _repo(tmp_path)
        tree, folder = _opened(root)
        _ignore(tree, "round-2.md\\n")
        (folder / "build").mkdir(exist_ok=True)
        (folder / "build" / "round-2.md").write_text("Built.\\n", encoding="utf-8")
        assert sdlc.cmd_ship(tree, "001") == 1
        err = capsys.readouterr().err
        rel = f".sdlc/work/{folder.name}/build/round-2.md"
        assert rel in err and ".gitignore:1 `round-2.md`" in err and "Not stamping." in err, err
        assert _git(tree, "diff", "--cached", "--name-only") == ""


    # R10.
    ''')
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    uv run --group dev pytest -q tests/test_folder_ignores.py::test_ship_refuses_an_ignored_plugin_file_no_probe_names 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_folder_ignores.py::test_ship_refuses_an_ignored_plugin_file_no_probe_names
    1 failed in 0.55s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_folder_ignores.py::test_ship_ignores_a_hidden_ignored_file 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_folder_ignores.py::test_ship_ignores_a_hidden_ignored_file
    1 failed in 0.49s

### Call 5

Command:
    grep -n "def _ours" -A12 scripts/sdlc.py
Exit: 0
Output:
    952:def _ours(rel: str) -> bool:
    953-    """Whether `rel`, a path in a change's folder relative to it, is a file the plugin writes
    954-    there: a top-level name `PROBE_PATHS` holds, or anything under one of its folders, never a
    955-    path with a dotted part (a host's `.DS_Store`, an editor's swap file). Ship asks git about
    956-    these alone, so a host's own ignored file never refuses it (335 R10)."""
    957-    parts = rel.split("/")
    958-    if any(p.startswith(".") for p in parts):
    959-        return False
    960-    probes = [p.split("/") for p in PROBE_PATHS]
    961-    if len(parts) == 1:
    962-        return any(p == parts for p in probes)
    963-    return any(len(p) > 1 and p[0] == parts[0] for p in probes)
    964-

### Call 6

Command:
    uv run --group dev pytest -q tests/test_folder_ignores.py
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 3.18s

### Call 7

Command:
    uv run --group dev ruff check tests/test_folder_ignores.py scripts && uv run --group dev ruff format --check tests/test_folder_ignores.py scripts
Exit: 0
Output:
    All checks passed!
    13 files already formatted

### Call 8

Command:
    python3 - <<'EOF'
    p='.sdlc/work/335-change-folder-paths-ignored/plan.md'
    s=open(p).read()
    old="  `test_ship_refuses_a_rule_on_a_record_not_yet_written`."
    assert s.count(old)==1
    s=s.replace(old,"  `test_ship_refuses_a_rule_on_a_record_not_yet_written` (the probes),\n  `test_ship_refuses_an_ignored_plugin_file_no_probe_names` (the files on disk).")
    open(p,'w').write(s)
    EOF
    grep -n "R9\|R10" .sdlc/work/335-change-folder-paths-ignored/plan.md
Exit: 0
Output:
    56:4. **Ship.** The refusal over the folder's own files and the probes; tests R9–R11.
    73:- R9: `test_ship_refuses_a_folder_with_an_ignored_file`,
    76:- R10: `test_ship_ignores_a_hidden_ignored_file`.

