# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5572f82f-0089-42d4-b46a-8672e4ebe818
Task: rework

### Call 1

Command:
    grep -n "def test_a_main_checkout_through_a_symlink_is_marked" -A26 tests/test_hand_gate.py
Exit: 0
Output:
    290-    _git(repo, "worktree", "add", "-q", "-b", "009-elsewhere", str(tree), "main")
    291-    link = repo.parent / "link"
    292-    link.symlink_to(repo.parent, target_is_directory=True)
    293-    main, linked = repo.resolve(), link / repo.name
    294-    via = linked / ".claude" / "worktrees" / "009-elsewhere"
    295-    text = f"{linked}/x and {main}/y and {via}/z, not {link}/{repo.name}-other/w\n"
    296-    want = (
    297-        "<path-to-clone>/x and <path-to-clone>/y and <path-to-clone>/.claude/worktrees/"
    298-        "009-elsewhere/z, not "
    299-    )
    300-    monkeypatch.chdir(via)
    301-    assert factory.repo_root() == tree.resolve(), "git gives the resolved root"
    302-    for root in (factory.repo_root(), via):
    303-        ours = factory._placeholders(text, root)
    304-        assert ours.startswith(want) and ours.endswith(f"/link/{repo.name}-other/w\n"), ours
    305-        assert sdlc.factory_records.placeholders(text, root, sdlc._hand_main(root)) == ours
    306-
    307-
    308-def test_the_placeholders_are_the_factorys(repo, monkeypatch) -> None:
    309-    """R5: the main checkout, then the change's checkout, then home, then the temp directory and

### Call 2

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked
Exit: 1
Output:
            for root in (factory.repo_root(), via):
                ours = factory._placeholders(text, root)
                assert ours.startswith(want) and ours.endswith(f"/link/{repo.name}-other/w\n"), ours
                assert sdlc.factory_records.placeholders(text, root, sdlc._hand_main(root)) == ours
            # A linked path reads as the direct one does, a `/` before a glob or at its end kept.
            shapes = "ls {}/*.py && ls {}/src/ && cd {}/ && cd {}"
            direct = factory._placeholders(shapes.format(main, main, main, main), tree)
            assert direct == "ls <path-to-clone>/*.py && ls <path-to-clone>/src/ && cd <path-to-clone>/ && cd <path-to-clone>"
            linked_text = shapes.format(linked, linked, linked, linked)
    >       assert factory._placeholders(linked_text, tree) == direct
    E       AssertionError: assert 'ls <path-to-...ath-to-clone>' == 'ls <path-to-...ath-to-clone>'
    E
    E         - ls <path-to-clone>/*.py && ls <path-to-clone>/src/ && cd <path-to-clone>/ && cd <path-to-clone>
    E         ?                   -                              -                      -
    E         + ls <path-to-clone>*.py && ls <path-to-clone>/src && cd <path-to-clone> && cd <path-to-clone>

    <path-to-clone>/.claude/worktrees/305-evidence-leftovers/tests/test_hand_gate.py:311: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked
    1 failed in 0.60s

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    old = '''        return CLONE_MARK + "".join(f"/{part}" for part in rel.parts)
    '''
    new = '''        slash = "/" if m[0].endswith("/") else ""
            return CLONE_MARK + "".join(f"/{part}" for part in rel.parts) + slash
    '''
    for f in ("plugins/factory/scripts/factory.py", "scripts/factory_records.py"):
        p = Path(f); s = p.read_text(); assert s.count(old) == 1, f
        s = s.replace(old, new)
        a = "reads as the checkout it reaches. One that resolves elsewhere"
        assert s.count(a) == 1, f
        s = s.replace(a, "reads as the checkout it reaches, a trailing `/` kept. One that resolves elsewhere")
        p.write_text(s, newline="\n")
    EOF
    uv run --group dev ruff format tests/test_hand_gate.py plugins/factory/scripts/factory.py scripts/factory_records.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted, 2 files left unchanged
    [This command modified 3 files you've previously read: tests/test_hand_gate.py, scripts/factory_records.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 4

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 1.56s

### Call 5

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    1411 |     """`text` with each absolute path that resolves under the main checkout `main` written as
    1412 |     `CLONE_MARK` and its place there (305): a path through a symlink, which git never names,
    1413 |     reads as the checkout it reaches, a trailing `/` kept. One that resolves elsewhere, or can't be resolved, is left.
         |                                                                                                     ^^^^^^^^^^^^^^^^^^
    1414 |     A copy of `factory.py`'s."""
    1415 |     try:
         |

    E501 Line too long (108 > 100)
       --> tests/test_hand_gate.py:311:101
        |
    309 |     assert (
    310 |         direct
    311 |         == "ls <path-to-clone>/*.py && ls <path-to-clone>/src/ && cd <path-to-clone>/ && cd <path-to-clone>"
        |                                                                                                     ^^^^^^^^
    312 |     )
    313 |     linked_text = shapes.format(linked, linked, linked, linked)
        |

    Found 3 errors.

### Call 6

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for f in ("plugins/factory/scripts/factory.py", "scripts/factory_records.py"):
        p = Path(f); s = p.read_text()
        a = "    reads as the checkout it reaches, a trailing `/` kept. One that resolves elsewhere, or can't be resolved, is left."
        b = "    reads as the checkout it reaches, a trailing `/` kept. One that resolves elsewhere, or can't\n    be resolved, is left."
        assert s.count(a) == 1, f; p.write_text(s.replace(a, b), newline="\n")
    p = Path("tests/test_hand_gate.py"); s = p.read_text()
    a = '''    assert (
            direct
            == "ls <path-to-clone>/*.py && ls <path-to-clone>/src/ && cd <path-to-clone>/ && cd <path-to-clone>"
        )'''
    b = '''    clone = "<path-to-clone>"
        assert direct == shapes.format(clone, clone, clone, clone).replace(f"{clone}/ ", f"{clone}/ ")'''
    assert s.count(a) == 1; s = s.replace(a, b); p.write_text(s, newline="\n")
    EOF
    grep -n "shapes.format(clone" tests/test_hand_gate.py
Exit: 0
Output:
    310:    assert direct == shapes.format(clone, clone, clone, clone).replace(f"{clone}/ ", f"{clone}/ ")

### Call 7

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    402 files already formatted

### Call 8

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
    1125 passed in 229.67s (0:03:49)

