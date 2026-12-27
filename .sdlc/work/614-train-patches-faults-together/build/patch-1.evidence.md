# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 99905acd-7f45-4aba-9940-701210a840a5
Task: patch

### Call 1

Command:
    grep -n "literal-pathspecs" plugins/factory/scripts/landing.py scripts/closing.py | head -5; sed -n "$(grep -n '^def _set_aside' plugins/factory/scripts/train.py | cut -d: -f1),+50p" plugins/factory/scripts/train.py | grep -n "_git"
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3122:    """Stage `paths` in `root`, each a literal pathspec (`--literal-pathspecs`), never a glob or
    plugins/factory/scripts/landing.py:3124:    return factory._git(root, "--literal-pathspecs", "add", "--", *paths)
    scripts/closing.py:3992:        listed = ("--literal-pathspecs", "ls-tree", "-r", "--name-only", "-z", "HEAD", "--")
    scripts/closing.py:4090:            made = _git_bytes(r.main, "--literal-pathspecs", *args, env=env)
    scripts/closing.py:4809:            made = _git_bytes(r.main, "--literal-pathspecs", *args, env=env)
    27:        return set(factory._git_z(tree, "ls-tree", "-r", "-z", "--name-only", at, "--", *paths)
    33:    if back and factory._git_call(tree, ["checkout", ask["base"], "--", *back], "text")[0]:
    36:        factory._git_call(tree, ["rm", "-q", "--cached", "--", *untracked], "text")
    39:        factory._git_call(tree, ["rm", "-q", "-f", "--cached", "--ignore-unmatch", "--", *added],

### Call 2

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''@needs_uv
    def test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop('''
    new='''@needs_uv
    def test_setting_aside_reads_each_path_literally(tmp_path, capsys) -> None:
        """614 D2: `_set_aside()` puts back and removes each path the round changed as itself, never
        as a pathspec: a round's edit of `app/[id]/page.tsx` is put back though `[id]` would glob to
        `app/i/page.tsx`, which is left as it was, and a path it added holding `*` is removed."""
        cc = {"cc.txt": "cc\\n", "bad-b.txt": "bad\\n", "app/[id]/page.tsx": "id\\n",
              "app/i/page.tsx": "i\\n", "app/d/page.tsx": "d\\n"}  # fmt: skip
        root, trees = _two_faults(tmp_path, cc=cc)
        _paired_at(root, capsys)
        drive_train(factory, root, capsys, builder=_own_fix,
                    until=lambda r: r["next"] == "patch-check")  # fmt: skip
        tree = trees[2]
        folder = _folder(tree)
        (tree / "app" / "[id]" / "page.tsx").write_text("the round's\\n", encoding="utf-8")
        (tree / "app" / "*.tsx").write_text("added\\n", encoding="utf-8")
        (tree / "app" / "i" / "page.tsx").write_text("i, held by hand\\n", encoding="utf-8")
        _git(tree, "add", "--", "app/i/page.tsx")
        did, why = factory.train._set_aside(tree, folder, ["app/[id]/page.tsx"])
        assert did is not None and did["problems"] == [], (did, why)
        assert (tree / "app" / "[id]" / "page.tsx").read_text(encoding="utf-8") == "id\\n"
        assert not (tree / "app" / "*.tsx").exists(), "the added path was removed"
        assert (tree / "app" / "d" / "page.tsx").read_text(encoding="utf-8") == "d\\n"
        assert (tree / "bad-b.txt").is_file(), "its own fix was put back too"


    @needs_uv
    def test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop('''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py -k "reads_each_path_literally" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -6 | cut -c1-300
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed, 465 deselected in 4.86s

### Call 3

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    """614 D2: `_set_aside()` puts back and removes each path the round changed as itself, never
        as a pathspec: a round's edit of `app/[id]/page.tsx` is put back though `[id]` would glob to
        `app/i/page.tsx`, which is left as it was, and a path it added holding `*` is removed."""'''
    new='''    """614 D2: `_set_aside()` puts back and removes each path the round changed as itself, never
        as a pathspec: a round's edit of `app/[id]/page.tsx` is put back, and the path it added,
        `app/*.tsx`, is removed alone, though as a glob it names every `.tsx` under `app/`: the
        index and the worktree hold the base's `app/` after, nothing staged."""'''
    assert old in s
    s=s.replace(old,new,1)
    old='''    (tree / "app" / "*.tsx").write_text("added\\n", encoding="utf-8")
        (tree / "app" / "i" / "page.tsx").write_text("i, held by hand\\n", encoding="utf-8")
        _git(tree, "add", "--", "app/i/page.tsx")
        did, why'''
    new='''    (tree / "app" / "*.tsx").write_text("added\\n", encoding="utf-8")
        did, why'''
    assert old in s
    s=s.replace(old,new,1)
    old='''    assert (tree / "app" / "d" / "page.tsx").read_text(encoding="utf-8") == "d\\n"
        assert (tree / "bad-b.txt").is_file(), "its own fix was put back too"'''
    new='''    assert (tree / "app" / "d" / "page.tsx").read_text(encoding="utf-8") == "d\\n"
        assert _git(tree, "status", "--porcelain", "--", "app") == "", "nothing in app/ moved"
        assert (tree / "bad-b.txt").is_file(), "its own fix was put back too"'''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py -k "reads_each_path_literally" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -6 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: nothing in app/ moved
    E       assert 'D  app/[id]/....tsx\n?? app/' == ''
    E
    E         + D  app/[id]/page.tsx
    E         + D  app/d/page.tsx
    E         + D  app/i/page.tsx

### Call 4

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    reps=[
    ('''factory._git_z(tree, "ls-tree", "-r", "-z", "--name-only", at, "--", *paths)''',
     '''factory._git_z(tree, LITERAL, "ls-tree", "-r", "-z", "--name-only", at, "--", *paths)'''),
    ('''factory._git_call(tree, ["checkout", ask["base"], "--", *back], "text")''',
     '''factory._git_call(tree, [LITERAL, "checkout", ask["base"], "--", *back], "text")'''),
    ('''factory._git_call(tree, ["rm", "-q", "--cached", "--", *untracked], "text")''',
     '''factory._git_call(tree, [LITERAL, "rm", "-q", "--cached", "--", *untracked], "text")'''),
    ('''factory._git_call(tree, ["rm", "-q", "-f", "--cached", "--ignore-unmatch", "--", *added],''',
     '''factory._git_call(tree, [LITERAL, "rm", "-q", "-f", "--cached", "--ignore-unmatch", "--",
                                     *added],'''),
    ('''def _set_aside(tree: Path, folder: Path, shared: list[str]) -> tuple[dict | None, str]:''',
     '''# Each path a git call names read as itself, never as a pathspec, a glob or a `:(` magic (614 D2).
    LITERAL = "--literal-pathspecs"


    def _set_aside(tree: Path, folder: Path, shared: list[str]) -> tuple[dict | None, str]:'''),
    ]
    for a,b in reps:
        assert s.count(a)==1, a
        s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --quiet --group dev ruff format plugins/factory/scripts/train.py; uv run --quiet --group dev ruff check plugins/factory/scripts/train.py; sed -n "$(grep -n '^def _set_aside' plugins/factory/scripts/train.py | cut -d: -f1),+45p" plugins/factory/scripts/train.py | grep -n "LITERAL" -A2
Exit: 0
Output:
    1460 |         return set(factory._git_z(tree, LITERAL, "ls-tree", "-r", "-z", "--name-only", at, "--", *paths)
         |                                                                                                     ^^^^
    1461 |                    or []) if paths else set()  # fmt: skip
         |

    Found 1 error.
    27:        return set(factory._git_z(tree, LITERAL, "ls-tree", "-r", "-z", "--name-only", at, "--", *paths)
    28-                   or []) if paths else set()  # fmt: skip
    29-
    --
    33:    if back and factory._git_call(tree, [LITERAL, "checkout", ask["base"], "--", *back], "text")[0]:
    34-        problems.append(f"git couldn't put {', '.join(back)} back")
    35-    if untracked := [p for p in back if p in ask["untracked"]]:
    36:        factory._git_call(tree, [LITERAL, "rm", "-q", "--cached", "--", *untracked], "text")
    37-    added = [p for p in paths if p not in had]
    38-    if added:
    39:        factory._git_call(tree, [LITERAL, "rm", "-q", "-f", "--cached", "--ignore-unmatch", "--",
    40-                                 *added],
    41-                          "text")  # fmt: skip
    [This command modified 1 file you've previously read: plugins/factory/scripts/train.py. Call Read before editing.]

### Call 5

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    reps=[('''        return set(factory._git_z(tree, LITERAL, "ls-tree", "-r", "-z", "--name-only", at, "--", *paths)
                       or []) if paths else set()  # fmt: skip''',
    '''        if not paths:
                return set()
            said = factory._git_z(tree, LITERAL, "ls-tree", "-r", "-z", "--name-only", at, "--", *paths)
            return set(said or [])'''),
    ('''        factory._git_call(tree, [LITERAL, "rm", "-q", "-f", "--cached", "--ignore-unmatch", "--",
                                     *added],
                              "text")  # fmt: skip''',
    '''        gone = [LITERAL, "rm", "-q", "-f", "--cached", "--ignore-unmatch", "--", *added]
            factory._git_call(tree, gone, "text")''')]
    for a,b in reps:
        assert s.count(a)==1, a
        s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --quiet --group dev ruff format plugins/factory/scripts/train.py tests/test_train.py && uv run --quiet --group dev ruff check plugins tests && timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py -k "reads_each_path_literally or aside" -p no:cacheprovider 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    2 files left unchanged
    All checks passed!
    4 passed, 462 deselected in 23.24s
    [This command modified 1 file you've previously read: plugins/factory/scripts/train.py. Call Read before editing.]

### Call 6

Command:
    grep -n "gone" plugins/factory/scripts/train.py | sed -n 1,200p | awk -F: '$1>1440 && $1<1490'
Exit: 0
Stages: 0 0 0
Output:
    1474:        gone = [LITERAL, "rm", "-q", "-f", "--cached", "--ignore-unmatch", "--", *added]
    1475:        factory._git_call(tree, gone, "text")
    1479:    if gone := sorted(set(back) - kept):
    1480:        undo.append(f"rm -f -- {' '.join(shlex.quote(p) for p in gone)}")

### Call 7

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py -k "reads_each_path_literally" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -3 | cut -c1-200
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: nothing in app/ moved
    E       assert 'D  app/[id]/....tsx\n?? app/' == ''
    E

### Call 8

Command:
    mkdir -p .sdlc/work/614-train-patches-faults-together/build && ls .sdlc/work/614-train-patches-faults-together/build/ | grep patch; timeout 1800 uv run --quiet --group dev pytest -q tests/test_train.py tests/test_train_lifecycle.py tests/test_patch_lifecycle.py tests/test_modules.py -k "aside or pair or literally or reader or modules or lifecycle" -p no:cacheprovider 2>&1 | tail -1; uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    patch-1.ask.md
    281 passed, 447 deselected in 182.68s (0:03:02)
    All checks passed!
    546 files already formatted

### Call 9

Command:
    grep -n "folder put back as its \`BASE-TREE\` holds it, each it added removed, and the undo said" plugins/factory/scripts/train.py
Exit: 0
Output:
    1438:    folder put back as its `BASE-TREE` holds it, each it added removed, and the undo said. The tree

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 614 2>&1 | grep -E "^FAILED|passed|failed|Remote gate|Validation passed|SDLC-REMOTE-CHECK" | head -20
Exit: 0
Stages: 0 0 0
Output:
    Remote gate run 52062667479 dispatched
    SDLC-REMOTE-CHECK: 549.0
    Remote gate passed: run 52062667479
    ✔ Validation passed
    ✔ Validation passed

### Call 11

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider "tests/test_train.py::test_setting_aside_reads_each_path_literally"
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 4.82s

