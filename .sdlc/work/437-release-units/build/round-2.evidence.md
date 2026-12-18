# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 10ad6288-c9e6-4a00-9cbb-aa45d4afb259
Task: rework

### Call 1

Command:
    grep -n "^def test\|^@pytest\|^def _\|after_bump\|publish = " tests/test_release_units.py; sed -n 60,80p docs/REFERENCE.md
Exit: 0
Output:
    changelog = "CHANGELOG.md"                  # optional: the notes are added after its <!-- sdlc:releases --> line, else to the top
    after_bump = "uv lock"                      # optional: run by /sdlc:release after the bump; the tracked files it changes are committed too; {version}, {tag}
    prepare = "npm pack"                        # optional: run by /sdlc:release after after_bump; builds into untracked or ignored paths only; what it prints is shown at /sdlc:publish; {version}, {tag}
    remote = "origin"                           # the default: where publish, and close and release by `[git] push`, push main and the tag
    publish = "npm publish"                     # optional: run by /sdlc:publish after the push, with no terminal and stdin closed; {version}, {tag}
    deprecations = ".sdlc/deprecations.toml"    # the default: each shim and the version that removes it; off while absent

    [[release.unit]]                            # optional, in place of version_files: a part of the repo released on its own version
    name = "reader"                             # [A-Za-z0-9._-]+, unique
    paths = ["reader/"]                         # a change belongs to the unit when its landed diff touches these: `dir/` prefixes or globs
    version_files = ["reader/package.json"]     # its own, shared with no other unit
    tag = "{name}/v{version}"                   # optional: else [release]'s; changelog, after_bump, prepare and publish too, each with {name}
    due_after_changes = 5                       # the default: minor-or-higher changes before status says Release due; 0 = off
    due_after_days = 14                         # the default: days since the oldest unreleased close before it's due; 0 = off

    [retro]
    after_releases = 2                          # the default: releases before status says Retro due; 0 = only a major one
    evidence = ["./scripts/usage-summary.sh"]   # optional: what users did, printed for the product pass; only with a product doc
    indicators = ["./scripts/complexity.sh"]    # optional: measures only a language can tell, as JSON rows; a table in the report
    test_times = ["cat build/junit.xml"]        # optional: each prints a JUnit XML report on stdout, read for the pruning pass

### Call 2

Command:
    python3 - <<'EOF'
    p="docs/REFERENCE.md"
    s=open(p).read()
    unit='''
    [[release.unit]]                            # optional, in place of version_files: a part of the repo released on its own version
    name = "reader"                             # [A-Za-z0-9._-]+, unique
    paths = ["reader/"]                         # a change belongs to the unit when its landed diff touches these: `dir/` prefixes or globs
    version_files = ["reader/package.json"]     # its own, shared with no other unit
    tag = "{name}/v{version}"                   # optional: else [release]'s; changelog, after_bump, prepare and publish too, each with {name}
    '''
    dues='''due_after_changes = 5                       # the default: minor-or-higher changes before status says Release due; 0 = off
    due_after_days = 14                         # the default: days since the oldest unreleased close before it's due; 0 = off
    '''
    assert unit+dues in s
    s=s.replace(unit+dues, dues+unit,1)
    open(p,"w").write(s)
    EOF
    sed -n 64,76p docs/REFERENCE.md
Exit: 0
Output:
    remote = "origin"                           # the default: where publish, and close and release by `[git] push`, push main and the tag
    publish = "npm publish"                     # optional: run by /sdlc:publish after the push, with no terminal and stdin closed; {version}, {tag}
    deprecations = ".sdlc/deprecations.toml"    # the default: each shim and the version that removes it; off while absent
    due_after_changes = 5                       # the default: minor-or-higher changes before status says Release due; 0 = off
    due_after_days = 14                         # the default: days since the oldest unreleased close before it's due; 0 = off

    [[release.unit]]                            # optional, in place of version_files: a part of the repo released on its own version
    name = "reader"                             # [A-Za-z0-9._-]+, unique
    paths = ["reader/"]                         # a change belongs to the unit when its landed diff touches these: `dir/` prefixes or globs
    version_files = ["reader/package.json"]     # its own, shared with no other unit
    tag = "{name}/v{version}"                   # optional: else [release]'s; changelog, after_bump, prepare and publish too, each with {name}

    [retro]

### Call 3

Command:
    grep -n "portable" -A3 tests/*.py | grep -i "status\|_repo\|git" | head -15; grep -n "portable" tests/test_windows.py | head; grep -rn "def test.*status" tests/test_windows.py | head
Exit: 0
Output:
    tests/test_board.py-686-def test_a_second_board_reports_the_first_and_anything_else_is_refused(served, capsys) -> None:
    tests/test_board.py-714-def test_the_board_names_its_repo_by_id_not_by_path(repo, tmp_path) -> None:
    tests/test_board.py-731-def test_another_repos_board_is_a_refusal(served, capsys, tmp_path) -> None:
    tests/test_board.py-748-def test_a_board_that_names_no_repo_is_a_refusal(repo, capsys) -> None:
    tests/test_board.py-2108-def test_status_ends_with_needs_you(repo, monkeypatch, capsys) -> None:
    tests/test_board.py-2139-def test_status_says_nothing_needs_me_when_nothing_does(tmp_path, monkeypatch, capsys) -> None:
    tests/test_board.py-2152-def test_status_records_only_gain_keys(repo, monkeypatch, capsys) -> None:
    tests/test_board.py-2167-def test_status_reads_a_malformed_open_line_as_a_problem(repo, monkeypatch, capsys) -> None:
    3:commands, and LF in every file written. The Windows CI job runs every test marked `portable`, these
    20:pytestmark = pytest.mark.portable
    314:def _portable_tests(tree: ast.Module) -> list[ast.FunctionDef]:
    315:    """The test functions in `tree` that CI's Windows job runs: each marked `portable` itself, or
    320:        and "portable" in ast.unparse(node.value)
    328:        and (marked or any("portable" in ast.unparse(d) for d in node.decorator_list))
    343:    """The lines where a portable test reads or writes text with no encoding named: a `read_text`
    346:    return sorted(line for fn in _portable_tests(ast.parse(source)) for line in _unencoded_in(fn))
    392:    tests' `conftest.py`), where a module-level helper a portable test in `source` reaches, by
    396:    parameter of a portable test or of a fixture reached, or by `autouse=True` once the file has a
    tests/test_windows.py:163:def test_the_lock_is_a_file_in_the_git_dir_that_git_status_never_shows(tmp_path: Path) -> None:
    tests/test_windows.py:193:def test_status_prints_utf8_under_a_code_page_without_its_marks(tmp_path: Path) -> None:

### Call 4

Command:
    python3 - <<'EOF'
    import re
    p="tests/test_release_units.py"
    s=open(p).read()
    mark=["test_no_units_is_todays_release","test_bad_units_are_refused","test_a_change_belongs_to_the_units_its_diff_touches",
    "test_each_unit_bumps_from_its_own_changes","test_a_unit_without_its_tag_gets_its_own_hint","test_a_bad_impact_blocks_only_its_units",
    "test_a_change_touching_no_unit_is_listed","test_status_names_each_unit","test_release_one_unit","test_unit_flags_are_refused",
    "test_publish_refuses_a_unit_tag_left_behind","test_retro_reads_unit_tags"]
    for name in mark:
        i=s.index(f"def {name}(")
        # place mark above any decorators directly preceding
        j=i
        while True:
            prev=s.rfind("\n",0,j-1)+1
            line=s[prev:j]
            if line.startswith("@") or (line.startswith("    ") or line.startswith(")")) and "@pytest.mark.parametrize" in s[s.rfind("@pytest",0,j):j] and s.rfind("\n\n",0,j) < s.rfind("@pytest",0,j):
                j=prev
            else:
                break
        s=s[:j]+"@pytest.mark.portable\n"+s[j:]
    # docstrings for the shell ones
    s=s.replace('''def test_release_makes_every_unit_in_one_commit(tmp_path: Path, capsys) -> None:
    ''','''def test_release_makes_every_unit_in_one_commit(tmp_path: Path, capsys) -> None:
        """R8. Not `portable`: its `after_bump` is an `echo >>` the host's `sh` runs."""
    ''')
    s=s.replace('''    """R10: the second unit's `after_bump` fails, so every unit's files are put back and no tag
        is made."""''','''    """R10: the second unit's `after_bump` fails, so every unit's files are put back and no tag
        is made. Not `portable`: that `after_bump` is an `exit 1` the host's `sh` runs."""''')
    s=s.replace('''def test_publish_pushes_each_unit(tmp_path: Path, capsys) -> None:
    ''','''def test_publish_pushes_each_unit(tmp_path: Path, capsys) -> None:
        """R11. Not `portable`: each unit's `publish` is an `echo >>` the host's `sh` runs."""
    ''')
    s=re.sub(r'\.read_text\(\)', '.read_text(encoding="utf-8")', s)
    open(p,"w").write(s)
    EOF
    grep -n "portable" -A2 tests/test_release_units.py | grep -v "^--" | head -60
Exit: 0
Output:
    381-    config = UNITS.replace(
    382-        "[release]\n", '[release]\nafter_bump = "echo {name}={version} >> bumped.log"\n'
    414:@pytest.mark.portable
    415-def test_release_one_unit(tmp_path: Path, capsys) -> None:
    416-    root = _repo(tmp_path)
    427:@pytest.mark.portable
    428-@pytest.mark.parametrize(
    429-    ("units", "kw", "why"),
    450:    is made. Not `portable`: that `after_bump` is an `exit 1` the host's `sh` runs."""
    451-    config = UNITS.replace(
    452-        'version_files = ["writer/pkg.json"]\n',
    477:    """R11. Not `portable`: each unit's `publish` is an `echo >>` the host's `sh` runs."""
    478-    config = UNITS.replace("[release]\n", '[release]\npublish = "echo {name} {tag} >> out.log"\n')
    479-    root = _repo(tmp_path, config=config)
    503:@pytest.mark.portable
    504-def test_publish_refuses_a_unit_tag_left_behind(tmp_path: Path, capsys) -> None:
    505-    root = _repo(tmp_path)
    528:@pytest.mark.portable
    529-def test_retro_reads_unit_tags(tmp_path: Path) -> None:
    530-    """R13: every unit's tags count as releases, a lookalike of none doesn't, and the major rule

### Call 5

Command:
    python3 - <<'EOF'
    p="tests/test_release_units.py"
    s=open(p).read()
    anchor='''@pytest.mark.portable
    def test_publish_refuses_a_unit_tag_left_behind('''
    new='''@pytest.mark.portable
    @pytest.mark.parametrize("push", [True, False])
    def test_release_pushes_the_base_branch_then_each_tag(tmp_path: Path, capsys, push: bool) -> None:
        """R11: with `git.push` naming `release`, the release pushes the base branch and then each
        unit's new tag, through `closing._push()`; without it, nothing leaves the machine."""
        config = UNITS + ('\\n[git]\\npush = ["release"]\\n' if push else "")
        root = _repo(tmp_path, config=config)
        remote = _remote(tmp_path, root)
        _close(root, "002-both", ["reader/a.txt", "writer/a.txt"], "patch")
        before = _git(remote, "rev-parse", "main"), _git(remote, "tag")
        code, out = _run(capsys, sdlc.cmd_release, root)
        assert code == 0, out["refusals"]
        if push:
            assert "push" in out["done"] and "push_failed" not in out
            assert _git(remote, "rev-parse", "main") == _git(root, "rev-parse", "main")
            assert _git(remote, "tag").split() == [
                "reader/v1.0.0", "reader/v1.0.1", "writer/v2.3.0", "writer/v2.3.1",
            ]  # fmt: skip
        else:
            assert "push" not in out["done"]
            assert (_git(remote, "rev-parse", "main"), _git(remote, "tag")) == before


    '''
    assert anchor in s
    s=s.replace(anchor,new+anchor,1)
    open(p,"w").write(s)
    EOF
    uv run --group dev ruff format tests/test_release_units.py && uv run --group dev ruff check tests/test_release_units.py && uv run --group dev pytest -q tests/test_release_units.py -k pushes_the_base 2>&1 | tail -3
Exit: 0
Output:
    1 file reformatted
    All checks passed!
    ..                                                                       [100%]
    2 passed, 28 deselected in 36.06s
    [This command modified 1 file you've previously read: tests/test_release_units.py. Call Read before editing.]

### Call 6

Command:
    cp scripts/sdlc.py /tmp/437_sdlc_backup.py && python3 -c "
    p='scripts/sdlc.py';s=open(p).read();a='    if report[\"push\"][\"on\"]:\n        # The release is made either way';assert s.count(a)==1;open(p,'w').write(s.replace(a,'    if False:\n        # The release is made either way'))" && (uv run --group dev pytest -q tests/test_release_units.py -k pushes_the_base 2>&1 | tail -2); cp /tmp/437_sdlc_backup.py scripts/sdlc.py && git diff --stat scripts/sdlc.py
Exit: 0
Output:
    FAILED tests/test_release_units.py::test_release_pushes_the_base_branch_then_each_tag[True]
    1 failed, 1 passed, 28 deselected in 1.21s
     scripts/sdlc.py | 1082 ++++++++++++++++++++++++++++++++++++++++++-------------
     1 file changed, 832 insertions(+), 250 deletions(-)

### Call 7

Command:
    uv run --group dev pytest -q -n 4 tests/test_release_units.py tests/test_windows.py tests/test_feature_map.py
Exit: 1
Output:
        @pytest.mark.parametrize("test_file", TESTS, ids=lambda p: p.name)
        def test_every_portable_test_s_helpers_name_their_encoding(test_file: Path) -> None:
            """315: a helper a portable test calls runs on Windows too, so `_unencoded()`'s check, a
            text-mode subprocess's `encoding=` and a write's `newline=` hold in its body as well: an
            unencoded `_git()` is how a portable test's `—` came back from git as cp1252."""
            bad = _helper_findings(
                test_file.read_text(encoding="utf-8"), CONFTEST.read_text(encoding="utf-8")
            )
    >       assert bad == [], f"{test_file.name}: a portable test's helper names no encoding at {bad}"
    E       AssertionError: test_release_units.py: a portable test's helper names no encoding at ['_close:102', '_close:108', '_close:113', '_git:70', '_repo:81', '_repo:82', '_repo:84']
    E       assert ['_close:102'...repo:82', ...] == []
    E
    E         Left contains 7 more items, first extra item: '_close:102'
    E         Use -v to get more diff

    tests/test_windows.py:474: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_release_units.py]
    1 failed, 312 passed in 9.04s

### Call 8

Command:
    python3 - <<'EOF'
    import re
    p="tests/test_release_units.py"
    s=open(p).read()
    # every write_text(..., encoding="utf-8") gains newline="\n"
    s=re.sub(r'(\.write_text\((?:[^()]|\([^()]*\))*?encoding="utf-8")\)', r'\1, newline="\\n")', s)
    s=s.replace('["git", "-C", str(root), *args], capture_output=True, text=True, check=True',
                '["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True')
    open(p,"w").write(s)
    EOF
    grep -n "write_text\|subprocess.run" tests/test_release_units.py | grep -v 'newline="\\n"' ; uv run --group dev ruff format tests/test_release_units.py && uv run --group dev ruff check tests/test_release_units.py
Exit: 0
Output:
    70:    out = subprocess.run(
    108:    (folder / "intent.md").write_text(
    174:    (root / ".sdlc" / "config.toml").write_text(
    195:    (root / ".sdlc" / "config.toml").write_text(
    550:    subprocess.run(["git", "-C", str(root), "tag", "-a", tag, "-m", tag], check=True, env=env)
    1 file reformatted
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_release_units.py. Call Read before editing.]

### Call 9

Command:
    sed -n 106,112p tests/test_release_units.py; sed -n 172,178p tests/test_release_units.py; sed -n 193,198p tests/test_release_units.py
Exit: 0
Output:
        _git(root, "commit", "-q", "-m", f"start {name}")
        nid, slug = name.split("-", 1)
        folder = root / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(
            INTENT.format(id=nid, slug=slug, impact=impact), encoding="utf-8"
        )
    @pytest.mark.portable
    def test_no_units_resolve_to_one_implicit_unit(tmp_path: Path) -> None:
        root = tmp_path / "repo"
        (root / ".sdlc").mkdir(parents=True)
        (root / ".sdlc" / "config.toml").write_text(
            '[release]\nversion_files = ["pkg.json"]\n', encoding="utf-8"
        )
        root = tmp_path / "repo"
        root.mkdir()
        (root / "pkg.json").write_text(PKG.replace("{v}", "0.4.2"), encoding="utf-8", newline="\n")
        (root / ".sdlc").mkdir()
        (root / ".sdlc" / "config.toml").write_text(
            '[release]\nversion_files = ["pkg.json"]\n', encoding="utf-8"

### Call 10

Command:
    python3 - <<'EOF'
    p="tests/test_release_units.py"
    s=open(p).read()
    s=s.replace('INTENT.format(id=nid, slug=slug, impact=impact), encoding="utf-8"\n','INTENT.format(id=nid, slug=slug, impact=impact), encoding="utf-8", newline="\\n"\n')
    s=s.replace(''''[release]\\nversion_files = ["pkg.json"]\\n', encoding="utf-8"\n''',''''[release]\\nversion_files = ["pkg.json"]\\n', encoding="utf-8", newline="\\n"\n''')
    s=s.replace('subprocess.run(["git", "-C", str(root), "tag", "-a", tag, "-m", tag], check=True, env=env)',
     'subprocess.run(\n        ["git", "-C", str(root), "tag", "-a", tag, "-m", tag],\n        check=True, env=env, capture_output=True, encoding="utf-8",\n    )  # fmt: skip')
    open(p,"w").write(s)
    EOF
    grep -n "write_text" -A1 tests/test_release_units.py | grep -c newline; uv run --group dev ruff format tests/test_release_units.py && uv run --group dev ruff check tests/test_release_units.py
Exit: 0
Output:
    15
    1 file left unchanged
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_release_units.py. Call Read before editing.]

### Call 11

Command:
    uv run --group dev pytest -q -n 4 tests/test_release_units.py tests/test_windows.py tests/test_feature_map.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 69%]
    ........................................................................ [ 92%]
    .........................                                                [100%]
    313 passed in 8.93s

### Call 12

Command:
    uv run --group dev pytest -q -m portable tests/test_release_units.py
Exit: 0
Output:
    ...........................                                              [100%]
    27 passed, 3 deselected in 8.43s

### Call 13

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 437
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/437-release-units/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

