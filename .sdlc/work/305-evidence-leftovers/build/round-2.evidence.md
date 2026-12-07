# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5572f82f-0089-42d4-b46a-8672e4ebe818
Task: rework

### Call 1

Command:
    grep -n "CD_MOVES_RE\|LEADING_CD_RE = \|own = \|_own_checkout\|_stayed(calls" plugins/factory/scripts/evidence.py; sed -n 330,365p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        """Citation `key` without its leading `cd <dir> && ` (a `! ` kept before the rest), when
        `<dir>` is one of the session's own checkout forms `own` (305); else None."""
        negated = key.startswith(NEGATED)
        body = key.removeprefix(NEGATED) if negated else key
        m = LEADING_CD_RE.match(body)
        if not m or not _home(m.group(1), own):
            return None
        return (NEGATED if negated else "") + body[m.end() :]


    def _stayed(calls: list[dict], own: set[str]) -> bool:
        """Whether the session's commands all ran from its own checkout (305): no call it ran moved
        elsewhere with a `cd`, `pushd` or `popd` (`CD_MOVES_RE`). Conservative: a `cd` in a subshell, or
        one back home after it, counts as a move too."""
        return not any(
            not _home(m.group(1), own) for call in calls for m in CD_MOVES_RE.finditer(call["command"])
        )


    HEREDOC_RE = re.compile(r"<<(-?)\s*(['\"]?)([A-Za-z_][\w.-]*)\2")

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text()
    pairs = [
    ('''CD_MOVES_RE = re.compile(r"(?:^|[;&|(\\n])\\s*(?:cd|pushd|popd)\\b([^;&|)\\n]*)")''',
    '''CD_MOVES_RE = re.compile(
        r"(?:^|[;&|({\\n]|\\b(?:then|do|else)\\b)\\s*(?:cd|pushd|popd)\\b([^;&|)}\\n]*)"
    )'''),
    ('''def _own_checkout(root: Path) -> set[str]:
        """The forms a citation or a record writes the session's own checkout, `root`, in once read
        through `_placeholders()` (305): its marked path, and the bare `<path-to-clone>`, which may
        stand for this change's own worktree too (`_cloned()`, 300)."""
        return {factory._placeholders(root.as_posix(), root), BARE_CLONE}''',
    '''def _own_checkout(root: Path) -> str:
        """The session's own checkout, `root`, as a record writes it once read through
        `_placeholders()` (305): `<path-to-clone>` for the main checkout, `<path-to-clone>/.claude/
        worktrees/<name>` for a worktree. A citation may also write it as the bare `<path-to-clone>`
        (`_cloned()`, 300), a record never: there the bare mark is the main checkout alone."""
        return factory._placeholders(root.as_posix(), root)'''),
    ('''def _stayed(calls: list[dict], own: set[str]) -> bool:
        """Whether the session's commands all ran from its own checkout (305): no call it ran moved
        elsewhere with a `cd`, `pushd` or `popd` (`CD_MOVES_RE`). Conservative: a `cd` in a subshell, or
        one back home after it, counts as a move too."""
        return not any(
            not _home(m.group(1), own) for call in calls for m in CD_MOVES_RE.finditer(call["command"])
        )''',
    '''def _stayed(calls: list[dict], own: str) -> bool:
        """Whether the session's commands all ran from its own checkout `own`, as the record writes
        it (305): no call it ran moved elsewhere with a `cd`, `pushd` or `popd` (`CD_MOVES_RE`), one
        into the main checkout included when the session ran in a worktree. Conservative: a `cd`
        elsewhere in a subshell or a brace group counts as a move too."""
        return not any(
            not _home(m.group(1), {own})
            for call in calls
            for m in CD_MOVES_RE.finditer(call["command"])
        )'''),
    ('''    problems, citing, own = [], 0, _own_checkout(root)''',
    '''    own = _own_checkout(root)
        problems, citing, cited_home = [], 0, {own, BARE_CLONE}'''),
    ('''        rest = _home_cd(key, own) if call is None and part is None else None''',
    '''        rest = _home_cd(key, cited_home) if call is None and part is None else None'''),
    ('''session's own checkout (`_own_checkout()`: its path as the record writes it, or a bare
    `<path-to-clone>`), is judged as the rest of its chain (`_home_cd()`), since the session already
    ran there: but only while no call it ran moved elsewhere (`_stayed()`).''',
    '''session's own checkout (`_own_checkout()`: its path as the record writes it, or a bare
    `<path-to-clone>`), is judged as the rest of its chain (`_home_cd()`), since the session already
    ran there: but only while no call it ran moved elsewhere (`_stayed()`), where a recorded bare
    `<path-to-clone>` is the main checkout alone, so a worktree's session that ran there left home.'''),
    ]
    for a, b in pairs:
        assert s.count(a) == 1, a; s = s.replace(a, b)
    p.write_text(s, newline="\n")
    EOF
    sed -n 676,690p plugins/factory/scripts/evidence.py
Exit: 0
Output:
            ]
        calls = read_evidence_record(record.read_text(encoding="utf-8"))
        cited = cited_commands(factory._placeholders(text, root))
        if cited is None:
            return [f"{where} {EVIDENCE_NO_SECTION}: each command your claims rest on, as "
                    "`$ <command>`"]  # fmt: skip
        printed = {_command_key(line) for call in calls for line in call["output"].splitlines()}
        last = {_command_key(call["command"]): call for call in calls}
        own = _own_checkout(root)
        problems, citing, cited_home = [], 0, {own, BARE_CLONE}
        for command in cited:
            key = _command_key(command)
            call, part, flip = _expected_run(calls, key, folder.name)
            rest = _home_cd(key, cited_home) if call is None and part is None else None
            if rest is not None and _stayed(calls, own):

### Call 3

Command:
    uv run --group dev ruff format tests/test_evidence_record.py plugins/factory/scripts/evidence.py >/dev/null; uv run --group dev pytest -q tests/test_evidence_record.py -k "cd_" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 39 deselected in 4.70s
    [This command modified 1 file you've previously read: plugins/factory/scripts/evidence.py. Call Read before editing.]

### Call 4

Command:
    mkdir -p /tmp/305-keep && cp plugins/factory/scripts/evidence.py /tmp/305-keep/evidence.py && python3 - <<'EOF'
    from pathlib import Path
    import re
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text()
    s = s.replace("_stayed(calls, own)", "_stayed(calls, cited_home)")
    s = s.replace("not _home(m.group(1), {own})", "not _home(m.group(1), own if isinstance(own, set) else {own})")
    s = re.sub(r"CD_MOVES_RE = re\.compile\(\n.*\n\)", 'CD_MOVES_RE = re.compile(r"(?:^|[;&|(\\n])\\s*(?:cd|pushd|popd)\\b([^;&|)\\n]*)")', s)
    p.write_text(s)
    EOF
    grep -n "CD_MOVES_RE = " plugins/factory/scripts/evidence.py; uv run --group dev pytest -q tests/test_evidence_record.py -k "cd_" 2>&1 | grep -E "^E  .*Assert|passed|failed"; cp /tmp/305-keep/evidence.py plugins/factory/scripts/evidence.py && rm -r /tmp/305-keep && uv run --group dev pytest -q tests/test_evidence_record.py -k "cd_" 2>&1 | tail -1
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 7, in <module>
      File "<home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/re/__init__.py", line 186, in sub
        return _compile(pattern, flags).sub(repl, string, count)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/re/__init__.py", line 334, in _compile_template
        return _sre.template(pattern, _parser.parse_template(repl, pattern))
                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/re/_parser.py", line 1075, in parse_template
        raise s.error('bad escape %s' % this, len(this)) from None
    re.error: bad escape \s at position 41
    326:CD_MOVES_RE = re.compile(r"(?:^|[;&|({\n]|\b(?:then|do|else)\b)\s*(?:cd|pushd|popd)\b([^;&|)}\n]*)")
    3 passed, 39 deselected in 5.27s
    3 passed, 39 deselected in 4.92s

### Call 5

Command:
    mkdir -p /tmp/305-keep && cp plugins/factory/scripts/evidence.py /tmp/305-keep/evidence.py && python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text()
    new = r'''CD_MOVES_RE = re.compile(r"(?:^|[;&|({\n]|\b(?:then|do|else)\b)\s*(?:cd|pushd|popd)\b([^;&|)}\n]*)")'''
    old = r'''CD_MOVES_RE = re.compile(r"(?:^|[;&|(\n])\s*(?:cd|pushd|popd)\b([^;&|)\n]*)")'''
    assert new in s
    s = s.replace(new, old).replace("_stayed(calls, own)", "_stayed(calls, cited_home)")
    s = s.replace("not _home(m.group(1), {own})", "not _home(m.group(1), own if isinstance(own, set) else {own})")
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "cd_" 2>&1 | grep -E "^E  .*Assert|passed|failed"; cp /tmp/305-keep/evidence.py plugins/factory/scripts/evidence.py && rm -r /tmp/305-keep && uv run --group dev pytest -q tests/test_evidence_record.py -k "cd_" 2>&1 | tail -1
Exit: 0
Output:
    E           AssertionError: [{'command': 'cd <tmp>/pytest-of-<user>/pytest-3174/test_a_cd_into_the_worktree_th0/repo && uv run --group dev pytest -q tests/test_a.py', 'exit': 0, 'why': N
    E           AssertionError: { cd /opt/x; }
    2 failed, 1 passed, 39 deselected in 4.26s
    3 passed, 39 deselected in 4.92s

### Call 6

Command:
    grep -n "def test_a_main_checkout_through_a_symlink_is_marked" -A24 tests/test_hand_gate.py; grep -n "def repo_root" -A10 plugins/factory/scripts/factory.py
Exit: 0
Output:
    299-    ours = factory._placeholders(text, via)
    300-    assert ours.startswith(want) and ours.endswith(f"/link/{repo.name}-other/w\n"), ours
    301-    assert sdlc.factory_records.placeholders(text, via, sdlc._hand_main(via)) == ours
    302-
    303-
    304-def test_the_placeholders_are_the_factorys(repo, monkeypatch) -> None:
    305-    """R5: the main checkout, then the change's checkout, then home, then the temp directory and
    306-    the login name inside a marked path, from inside a worktree; then the scan's shapes, and the
    307-    terms in the main checkout's `.sdlc/terms.local` (nit 2026-11-18-72)."""
    552:def repo_root() -> Path:
    553-    out = _git(Path.cwd(), "rev-parse", "--show-toplevel")
    554-    return Path(out) if out else Path.cwd()
    555-
    556-
    557-def names_change(name: str, ident: str) -> bool:
    558-    """Whether `ident`, as a person types it (`8`, `008`, `008-slug`), names `name`. Copied from
    559-    `sdlc.py`: never a string prefix, since ids run past three digits."""
    560-    m = DIR_RE.match(name)
    561-    if not m:
    562-        return False

### Call 7

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py")
    s = p.read_text()
    old = '''    """305: given a worktree reached through a symlink, the main checkout's path through that
        link is `<path-to-clone>` too, as is its resolved path, in both copies; a path beside it
        isn't."""'''
    new = '''    """305: from a worktree reached through a symlink, the main checkout's path through that
        link is `<path-to-clone>` too, as is its resolved path, in both copies, whether the root is
        the resolved one a real run has (`repo_root()`, from git) or the path through the link; a
        path beside it isn't."""'''
    assert old in s; s = s.replace(old, new)
    old = '''    ours = factory._placeholders(text, via)
        assert ours.startswith(want) and ours.endswith(f"/link/{repo.name}-other/w\\n"), ours
        assert sdlc.factory_records.placeholders(text, via, sdlc._hand_main(via)) == ours
    '''
    new = '''    monkeypatch.chdir(via)
        assert factory.repo_root() == tree.resolve(), "git gives the resolved root"
        for root in (factory.repo_root(), via):
            ours = factory._placeholders(text, root)
            assert ours.startswith(want) and ours.endswith(f"/link/{repo.name}-other/w\\n"), ours
            assert sdlc.factory_records.placeholders(text, root, sdlc._hand_main(root)) == ours
    '''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_hand_gate.py -k symlink 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: <tmp>/pytest-of-<user>/pytest-3176/test_a_main_checkout_through_a0/link/repo/x and <path-to-clone>/y and <tmp>/pytest-of-<user>/pytest-3176/test_a_main_checkout_through_a0/link/repo/.claude/worktrees/009-elsewher
    E
    E           assert (False)
    E            +  where False = <built-in method startswith of str object at 0x10704a970>('<path-to-clone>/x and <path-to-clone>/y and <path-to-clone>/.claude/worktrees/009-elsewhere/z, not ')

### Call 8

Command:
    grep -n "_linked_main" plugins/factory/scripts/factory.py scripts/factory_records.py tests/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4344:    (`_linked_main()`): through a symlink, as given (305)."""
    plugins/factory/scripts/factory.py:4349:        (_linked_main(root, main), CLONE_MARK),
    plugins/factory/scripts/factory.py:4364:def _linked_main(root: Path, main: Path) -> Path:
    scripts/factory_records.py:1377:    term `TERM_MARK`. `main` is also matched as `root`'s own path reaches it (`_linked_main()`):
    scripts/factory_records.py:1383:        (_linked_main(root, main), CLONE_MARK),
    scripts/factory_records.py:1402:def _linked_main(root: Path, main: Path) -> Path:

### Call 9

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old_doc = '''    the repo's scan refuses, its local terms included, is its placeholder (`_defused()`). Git
        names the main checkout resolved, so it is also matched as `root`'s own path reaches it
        (`_linked_main()`): through a symlink, as given (305)."""
        checkouts = _all_checkouts(root)
        main = checkouts[0] if checkouts else root
        for path, mark in (
            (main, CLONE_MARK),
            (_linked_main(root, main), CLONE_MARK),
            (root, CLONE_MARK),
            (Path.home(), HOME_MARK),
            (Path(tempfile.gettempdir()), TMP_MARK),
        ):
            forms = {str(path), path.as_posix(), str(path.resolve()), path.resolve().as_posix()}
            for form in sorted(forms - {"", "/", "."}, key=len, reverse=True):
                text = re.sub(rf"(?<![\\w.-]){re.escape(form)}(?![\\w-])", mark, text)
        if login'''
    new_doc = '''    the repo's scan refuses, its local terms included, is its placeholder (`_defused()`). Git
        names the main checkout resolved, so before home and the temp directory, each other absolute
        path that resolves under it, through a symlink, is marked too (`_through_links()`, 305)."""
        checkouts = _all_checkouts(root)
        main = checkouts[0] if checkouts else root
        for path in (main, root):
            text = _marked(text, path, CLONE_MARK)
        text = _through_links(text, main)
        for path, mark in ((Path.home(), HOME_MARK), (Path(tempfile.gettempdir()), TMP_MARK)):
            text = _marked(text, path, mark)
        if login'''
    assert old_doc in s; s = s.replace(old_doc, new_doc)
    a = s.index("def _linked_main(root: Path, main: Path) -> Path:")
    b = s.index("# The shapes `tests/test_nothing_local.py` refuses")
    s = s[:a] + '''def _marked(text: str, path: Path, mark: str) -> str:
        """`text` with `path` written as `mark`, as given and resolved, in its POSIX form too, only as
        a whole path: never inside a longer one."""
        forms = {str(path), path.as_posix(), str(path.resolve()), path.resolve().as_posix()}
        for form in sorted(forms - {"", "/", "."}, key=len, reverse=True):
            text = re.sub(rf"(?<![\\w.-]){re.escape(form)}(?![\\w-])", mark, text)
        return text


    # An absolute path in a text, not one a mark already begins: what `_through_links()` resolves.
    PATH_TOKEN_RE = <redacted>,;:()<>|&*]+")


    def _through_links(text: str, main: Path) -> str:
        """`text` with each absolute path that resolves under the main checkout `main` written as
        `CLONE_MARK` and its place there (305): a path through a symlink, which git never names,
        reads as the checkout it reaches. One that resolves elsewhere, or can't be resolved, is left."""
        try:
            home = main.resolve()
        except (OSError, RuntimeError):
            return text

        def mark(m: re.Match) -> str:
            try:
                rel = Path(m[0]).resolve().relative_to(home)
            except (OSError, RuntimeError, ValueError):
                return m[0]
            return CLONE_MARK + "".join(f"/{part}" for part in rel.parts)

        return PATH_TOKEN_RE.sub(mark, text)


    ''' + s[b:]
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_hand_gate.py -k symlink 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: assert '<tmp>/pytest...epo-other/w\n' == '<path-to-clo...epo-other/w\n'
    E
    E             - <path-to-clone>/x and <path-to-clone>/y and <path-to-clone>/.claude/worktrees/009-elsewhere/z, not <tmp>/pytest-of-<user>/pytest-3177/test_a_main_checkout_through_a0/link/repo-other/w
    E             + <tmp>/pytest-of-<user>/pytest-3177/test_a_main_checkout_through_a0/link/repo/x and <path-to-clone>/y and <tmp>/pytest-of-<user>/pytest-3177/test_a_main_checkout_through_a0/link/repo/.claude/worktrees/009-elsewhere/z, not <tm

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    s = p.read_text()
    old = s[s.index("    term `TERM_MARK`. `main` is also matched as `root`'s own path reaches it"):s.index("    if login := _login():\n        name = re.compile(rf\"(?<![A-Za-z0-9])", s.index("def placeholders("))]
    new = '''    term `TERM_MARK`. Git names `main` resolved, so before home and the temp directory, each other
        absolute path that resolves under it, through a symlink, is marked too (`_through_links()`,
        305). A copy of `factory.py`'s `_placeholders()`, pinned to it by a test: the record is
        committed with the change, and a machine's layout never reaches its history."""
        for path in (main, root):
            text = _marked(text, path, CLONE_MARK)
        text = _through_links(text, main)
        for path, mark in ((Path.home(), HOME_MARK), (Path(tempfile.gettempdir()), TMP_MARK)):
            text = _marked(text, path, mark)
    '''
    s = s.replace(old, new)
    a = s.index("def _linked_main(root: Path, main: Path) -> Path:")
    b = s.index("def _terms(home: Path) -> list[str]:")
    s = s[:a] + '''def _marked(text: str, path: Path, mark: str) -> str:
        """`text` with `path` written as `mark`, as given and resolved, in its POSIX form too, only as
        a whole path: never inside a longer one. A copy of `factory.py`'s."""
        forms = {str(path), path.as_posix(), str(path.resolve()), path.resolve().as_posix()}
        for form in sorted(forms - {"", "/", "."}, key=len, reverse=True):
            text = re.sub(rf"(?<![\\w.-]){re.escape(form)}(?![\\w-])", mark, text)
        return text


    # An absolute path in a text, not one a mark already begins: what `_through_links()` resolves.
    # A copy of `factory.py`'s, pinned by `tests/test_hand_gate.py`.
    PATH_TOKEN_RE = <redacted>,;:()<>|&*]+")


    def _through_links(text: str, main: Path) -> str:
        """`text` with each absolute path that resolves under the main checkout `main` written as
        `CLONE_MARK` and its place there (305): a path through a symlink, which git never names,
        reads as the checkout it reaches. One that resolves elsewhere, or can't be resolved, is left.
        A copy of `factory.py`'s."""
        try:
            home = main.resolve()
        except (OSError, RuntimeError):
            return text

        def mark(m: re.Match) -> str:
            try:
                rel = Path(m[0]).resolve().relative_to(home)
            except (OSError, RuntimeError, ValueError):
                return m[0]
            return CLONE_MARK + "".join(f"/{part}" for part in rel.parts)

        return PATH_TOKEN_RE.sub(mark, text)


    ''' + s[b:]
    p.write_text(s, newline="\n")
    EOF
    sed -n 1376,1392p scripts/factory_records.py; uv run --group dev pytest -q tests/test_hand_gate.py -k "symlink or placeholders" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
        term `TERM_MARK`. Git names `main` resolved, so before home and the temp directory, each other
        absolute path that resolves under it, through a symlink, is marked too (`_through_links()`,
        305). A copy of `factory.py`'s `_placeholders()`, pinned to it by a test: the record is
        committed with the change, and a machine's layout never reaches its history."""
        for path in (main, root):
            text = _marked(text, path, CLONE_MARK)
        text = _through_links(text, main)
        for path, mark in ((Path.home(), HOME_MARK), (Path(tempfile.gettempdir()), TMP_MARK)):
            text = _marked(text, path, mark)
        if login := _login():
            name = re.compile(rf"(?<![A-Za-z0-9]){re.escape(login)}(?![A-Za-z0-9])")
            marked = "|".join(re.escape(m) for m in (CLONE_MARK, HOME_MARK, TMP_MARK))
            text = re.sub(rf"(?:{marked})[^\s'\"]*", lambda m: name.sub(USER_MARK, m[0]), text)
        for shape, mark in DEFUSE:
            text = re.sub(shape, mark, text, flags=re.IGNORECASE)
        for term in _terms(main):
    E           AssertionError: <path-to-clone>/x and <path-to-clone>/y and <path-to-clone>/z, not <tmp>/pytest-of-<user>/pytest-3179/test_a_main_checkout_through_a0/link/repo-other/w
    E
    E           assert (False)
    E            +  where False = <built-in method startswith of str object at 0x10963e9a0>('<path-to-clone>/x and <path-to-clone>/y and <path-to-clone>/.claude/worktrees/009-elsewhere/z, not ')

### Call 11

Command:
    python3 - <<'EOF'
    from pathlib import Path
    old = '''    for path in (main, root):
            text = _marked(text, path, CLONE_MARK)
        text = _through_links(text, main)
    '''
    new = '''    text = _through_links(_marked(text, main, CLONE_MARK), main)
        text = _marked(text, root, CLONE_MARK)
    '''
    for f in ("scripts/factory_records.py", "plugins/factory/scripts/factory.py"):
        p = Path(f); s = p.read_text(); assert s.count(old) == 1; p.write_text(s.replace(old, new), newline="\n")
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    a = '''names the main checkout resolved, so before home and the temp directory, each other absolute
        path that resolves under it, through a symlink, is marked too (`_through_links()`, 305)."""'''
    b = '''names the main checkout resolved, so right after it, before `root`, each other absolute path
        that resolves under it, through a symlink, is marked too (`_through_links()`, 305)."""'''
    assert a in s; p.write_text(s.replace(a, b), newline="\n")
    p = Path("scripts/factory_records.py"); s = p.read_text()
    a = '''Git names `main` resolved, so before home and the temp directory, each other
        absolute path that resolves under it, through a symlink, is marked too (`_through_links()`,
        305).'''
    b = '''Git names `main` resolved, so right after it, before `root`, each other absolute
        path that resolves under it, through a symlink, is marked too (`_through_links()`, 305).'''
    assert a in s; p.write_text(s.replace(a, b), newline="\n")
    EOF
    uv run --group dev ruff format scripts/factory_records.py plugins/factory/scripts/factory.py tests/test_hand_gate.py >/dev/null 2>&1; uv run --group dev pytest -q tests/test_hand_gate.py -k "symlink or placeholders" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    2 passed, 69 deselected in 1.47s
    [This command modified 2 files you've previously read: scripts/factory_records.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 12

Command:
    grep -n '"ATTEMPT_VERDICT_RE", "BUILD_RE", "SECONDS_RE"' tests/test_hand_gate.py
Exit: 0
Output:
    275:    for name in ("ATTEMPT_VERDICT_RE", "BUILD_RE", "SECONDS_RE"):

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py"); s = p.read_text()
    a = '    for name in ("ATTEMPT_VERDICT_RE", "BUILD_RE", "SECONDS_RE"):'
    b = '    for name in ("ATTEMPT_VERDICT_RE", "BUILD_RE", "SECONDS_RE", "PATH_TOKEN_RE"):'
    assert s.count(a) == 1; p.write_text(s.replace(a, b), newline="\n")
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q -n 6 tests/test_hand_gate.py tests/test_factory_gate.py tests/test_evidence_record.py tests/test_modules.py tests/test_windows.py tests/test_land.py tests/test_prompts.py tests/test_factory_agent.py
Exit: 1
Output:
    1376 | …`DEFUSE`), and each local
    1377 | …re `root`, each other absolute
    1378 | …ough_links()`, 305). A copy of `factory.py`'s `_placeholders()`, pinned to it by a test: the record is
         |                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    1379 | …history."""
    1380 | …
         |

    E501 Line too long (109 > 100)
        --> tests/test_evidence_record.py:1076:101
         |
    1074 |     assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], "it moved away"
    1075 |     for moving in (f"cd /opt/elsewhere && {ABSENT}", "{ cd /opt/x; }",
    1076 |                    "for d in /opt/x; do cd $d; done", "if true; then cd /opt/x; else cd /; fi"):  # fmt: skip
         |                                                                                                     ^^^^^^^^^
    1077 |         found = _parted(tmp_path, f"cd <path-to-clone> && {PYTEST}",
    1078 |                         [_call(moving, 0), _call(PYTEST, 0)])  # fmt: skip
         |

    Found 4 errors.

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    fixes = {
    "plugins/factory/scripts/evidence.py": [(
    """ran there: but only while no call it ran moved elsewhere (`_stayed()`), where a recorded bare
    `<path-to-clone>` is the main checkout alone, so a worktree's session that ran there left home. A `cd` into any other
    directory still has to have run.""",
    """ran there: but only while no call it ran moved elsewhere (`_stayed()`), where a recorded bare
    `<path-to-clone>` is the main checkout alone, so a worktree's session that ran there left home.
    A `cd` into any other directory still has to have run.""")],
    "scripts/factory_records.py": [(
    """    term `TERM_MARK`. Git names `main` resolved, so right after it, before `root`, each other absolute
        path that resolves under it, through a symlink, is marked too (`_through_links()`, 305). A copy of `factory.py`'s `_placeholders()`, pinned to it by a test: the record is
        committed with the change, and a machine's layout never reaches its history.\"\"\"""",
    """    term `TERM_MARK`. Git names `main` resolved, so right after it, before `root`, each other
        absolute path that resolves under it, through a symlink, is marked too (`_through_links()`,
        305). A copy of `factory.py`'s `_placeholders()`, pinned to it by a test: the record is
        committed with the change, and a machine's layout never reaches its history.\"\"\"""")],
    "tests/test_evidence_record.py": [(
    """    for moving in (f"cd /opt/elsewhere && {ABSENT}", "{ cd /opt/x; }",
                       "for d in /opt/x; do cd $d; done", "if true; then cd /opt/x; else cd /; fi"):  # fmt: skip""",
    """    for moving in (f"cd /opt/elsewhere && {ABSENT}", "{ cd /opt/x; }",
                       "for d in /opt/x; do cd $d; done",
                       "if true; then cd /opt/x; else cd /; fi"):  # fmt: skip""")],
    }
    for f, pairs in fixes.items():
        p = Path(f); s = p.read_text()
        for a, b in pairs:
            assert s.count(a) == 1, (f, a[:60]); s = s.replace(a, b)
        p.write_text(s, newline="\n")
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    390 files already formatted
    [This command modified 3 files you've previously read: scripts/factory_records.py, tests/test_evidence_record.py, plugins/factory/scripts/evidence.py. Call Read before editing.]

### Call 15

Command:
    grep -l "_placeholders\|placeholders(\|<path-to-clone>" tests/*.py | tr '\n' ' '
Exit: 0
Output:
    tests/test_evidence_record.py tests/test_factory_gate.py tests/test_hand_gate.py tests/test_land.py tests/test_modules.py tests/test_sdlc.py

### Call 16

Command:
    uv run --group dev pytest -q -n 6 tests/test_evidence_record.py tests/test_factory_gate.py tests/test_hand_gate.py tests/test_land.py tests/test_modules.py tests/test_sdlc.py tests/test_windows.py tests/test_prompts.py tests/test_factory_agent.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 19%]
    ........................................................................ [ 25%]
    ........................................................................ [ 32%]
    ........................................................................ [ 38%]
    ........................................................................ [ 44%]
    ........................................................................ [ 51%]
    ........................................................................ [ 57%]
    ........................................................................ [ 64%]
    ........................................................................ [ 70%]
    ........................................................................ [ 76%]
    ........................................................................ [ 83%]
    ........................................................................ [ 89%]
    ........................................................................ [ 96%]
    .............................................                            [100%]
    1125 passed in 261.19s (0:04:21)

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/305-evidence-leftovers/plan.md"); s = p.read_text()
    pairs = [(
    """  `pushd` or `popd` elsewhere, `CD_MOVES_RE`), used in `evidence_problems()` only when""",
    """  `pushd` or `popd` elsewhere, `CD_MOVES_RE`, after a separator, `(`, `{`, `then`, `do` or
      `else`). `_stayed()` reads a record's `cd` against the checkout's marked path alone, never the
      bare `<path-to-clone>`, which in a record is the main checkout (round 1). Used in
      `evidence_problems()` only when"""),
    ("""- `plugins/factory/scripts/factory.py` `_placeholders()` and its pinned copy
      `scripts/factory_records.py` `placeholders()`: besides the main checkout as git lists it
      (resolved), the main checkout as reached through `root`'s own path (`root` minus its place under
      the main checkout), so a path through a symlink is marked too. One helper each
      (`_linked_main()`), same shape.""",
    """- `plugins/factory/scripts/factory.py` `_placeholders()` and its pinned copy
      `scripts/factory_records.py` `placeholders()`: right after the main checkout as git lists it
      (resolved), each other absolute path in the text (`PATH_TOKEN_RE`) that resolves under it is
      written `<path-to-clone>/<its place>` (`_through_links()`), before `root` is marked; a path
      marking split out as `_marked()`. Round 1's `_linked_main()`, which read the link from `root`,
      is gone: a real run's root comes from git, resolved, and holds no link (round 1, behaviour)."""),
    ("""- `test_a_main_checkout_through_a_symlink_is_marked` (test_hand_gate, both copies): outcome 2.""",
    """- `test_a_main_checkout_through_a_symlink_is_marked` (test_hand_gate, both copies, with the
      resolved root `repo_root()` gives and with a linked one): outcome 2. `PATH_TOKEN_RE`'s copy is
      pinned in `test_the_records_are_the_factorys`' pattern loop."""),
    ]
    for a, b in pairs:
        assert s.count(a) == 1, a[:50]; s = s.replace(a, b)
    p.write_text(s, newline="\n")
    EOF
    grep -n "def test.*" tests/test_hand_gate.py | awk -F: '$1>255 && $1<283'
Exit: 0
Output:
    273:def test_the_copies_are_the_factorys() -> None:

## Run 2

Session: 5572f82f-0089-42d4-b46a-8672e4ebe818
Task: mend

### Call 1

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    393 files already formatted

### Call 2

Command:
    git status --short && git diff --stat
Exit: 0
Output:
     M tests/test_findings.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
    ?? .sdlc/work/305-evidence-leftovers/
     .sdlc/setup.json                                   |  2 +-
     docs/REFERENCE.md                                  |  7 +-
     plugins/factory/scripts/evidence.py                | 71 ++++++++++++++++--
     plugins/factory/scripts/factory.py                 | 52 +++++++++++---
     plugins/factory/scripts/landing.py                 |  2 +-
     scripts/factory_records.py                         | 53 +++++++++++---
     scripts/sdlc.py                                    | 43 +++--------
     skills/ship/behaviour.md                           |  4 +-
     templates/findings.md                              |  2 +-
     .../board/changes/011-draft-preview/findings.md    |  4 +-
     tests/test_board_browser.py                        |  4 +-
     tests/test_evidence_record.py                      | 84 ++++++++++++++++++++++
     tests/test_findings.py                             | 29 +++-----
     tests/test_hand_gate.py                            | 27 ++++++-
     tests/test_modules.py                              | 25 ++-----
     15 files changed, 300 insertions(+), 109 deletions(-)

