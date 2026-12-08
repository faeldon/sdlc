# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0660e36b-7c94-4e44-b989-d5a3701c3d13
Task: rework

### Call 1

Command:
    grep -n "def test_an_unencoded_helper_of_a_portable_test_is_caught" -A40 tests/test_windows.py; grep -n "^def _helper_findings" -A30 tests/test_windows.py
Exit: 0
Output:
    336-        **{name: ("", fn) for name, fn in _module_functions(tree).items()},
    337-    }
    338-    todo = [name for test in _portable_tests(tree) for name in _names_used(test)]
    339-    reached: set[str] = set()
    340-    while todo:
    341-        name = todo.pop()
    342-        if name in helpers and name not in reached and not name.startswith("test_"):
    343-            reached.add(name)
    344-            todo.extend(_names_used(helpers[name][1]))
    345-    bad = []
    346-    for name in reached:
    347-        where, fn = helpers[name]
    348-        lines = set(_unencoded_in(fn)) | set(_unlf_writes(fn))
    349-        lines |= {
    350-            c.lineno
    351-            for call in ("run", "check_output", "Popen")
    352-            for c in _calls(fn, call)
    353-            if {"text", "universal_newlines"} & _keywords(c) and "encoding" not in _keywords(c)
    354-        }
    355-        bad += [f"{where}{name}:{line}" for line in lines]

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_windows.py")
    s = p.read_text(encoding="utf-8")
    old_doc = '''    """315: the check follows a portable test into the helpers it calls, in its own file and in
        `conftest.py`, and through them into theirs; a helper no portable test reaches is left alone."""'''
    new_doc = '''    """315: the check follows a portable test into the helpers it calls and the fixtures it
        requests, named in its body or not, in its own file and in `conftest.py`, and through them into
        theirs, autouse fixtures included; a helper or fixture no portable test reaches is left
        alone."""'''
    old_src = '''        "def _unreached(p):\\n"
            "    p.read_text()\\n"
            "@pytest.mark.portable\\n"
            "def test_a(p):\\n"'''
    new_src = '''        "def _unreached(p):\\n"
            "    p.read_text()\\n"
            "@pytest.fixture\\n"
            "def plugin(base):\\n"
            '    base.write_text("x", encoding="utf-8")\\n'
            "@pytest.fixture\\n"
            "def base(tmp_path):\\n"
            "    return tmp_path.read_text()\\n"
            "@pytest.fixture\\n"
            "def unrequested(p):\\n"
            "    p.read_text()\\n"
            "@pytest.mark.portable\\n"
            "def test_a(p, plugin):\\n"'''
    old_shared = '''    shared = 'def _shared(p):\\n    open(p, "w", encoding="utf-8")\\n'
        assert _helper_findings(source, shared) == [
            "_git:2",
            "_read:7",
            "_write:4",
            "conftest.py:_shared:2",
        ]'''
    new_shared = '''    shared = (
            "def _shared(p):\\n"
            '    open(p, "w", encoding="utf-8")\\n'
            "@pytest.fixture(autouse=True)\\n"
            "def env(p):\\n"
            "    p.read_text()\\n"
        )
        assert _helper_findings(source, shared) == [
            "_git:2",
            "_read:7",
            "_write:4",
            "base:19",
            "conftest.py:_shared:2",
            "conftest.py:env:5",
            "plugin:16",
        ]
        assert _helper_findings(source.replace("@pytest.mark.portable\\n", ""), shared) == []'''
    for a, b in ((old_doc, new_doc), (old_src, new_src), (old_shared, new_shared)):
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_windows.py::test_an_unencoded_helper_of_a_portable_test_is_caught 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: assert ['_git:2', '_...py:_shared:2'] == ['_git:2', '_...y:env:5', ...]
    E
    E         At index 3 diff: 'conftest.py:_shared:2' != 'base:19'
    E         Right contains 3 more items, first extra item: 'conftest.py:_shared:2'
    E         Use -v to get more diff
    1 failed in 0.24s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_windows.py -k helper 2>&1 | grep -E "^E  +AssertionError|passed|failed"
Exit: 0
Output:
    E       AssertionError: test_setup_lifecycle.py: a portable test's helper names no encoding at ['plugin:69', 'plugin:70', 'plugin:73']
    1 failed, 76 passed, 139 deselected in 6.81s

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_setup_lifecycle.py")
    s = p.read_text(encoding="utf-8")
    for a in ('write_text(REVIEW, encoding="utf-8")\n    (where / "defaults"', 'HEALTH.md").write_text(REVIEW, encoding="utf-8")', 'name).write_text(text, encoding="utf-8")'):
        assert s.count(a) == 1, a
        s = s.replace(a, a.replace('encoding="utf-8")', 'encoding="utf-8", newline="\\n")'))
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    sed -n 69,73p tests/test_setup_lifecycle.py && uv run --group dev ruff format tests/test_windows.py tests/test_setup_lifecycle.py && uv run --group dev ruff check tests/test_windows.py tests/test_setup_lifecycle.py
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 5, in <module>
    AssertionError: HEALTH.md").write_text(REVIEW, encoding="utf-8")
        (where / "guide" / "review.md").write_text(REVIEW, encoding="utf-8")
        (where / "defaults" / "HEALTH.md").write_text(REVIEW, encoding="utf-8")
        for name in ("intent.md", "issue.md"):
            text = (ROOT / "templates" / name).read_text(encoding="utf-8")
            (where / "templates" / name).write_text(text, encoding="utf-8")
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 5

Command:
    uv run --group dev ruff format tests/test_windows.py tests/test_setup_lifecycle.py && uv run --group dev ruff check tests/test_windows.py tests/test_setup_lifecycle.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 6

Command:
    uv run --group dev pytest -q -n 4 tests/test_windows.py tests/test_setup_lifecycle.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 25%]
    ........................................................................ [ 51%]
    ........................................................................ [ 77%]
    .............................................................            [100%]
    277 passed in 17.26s

