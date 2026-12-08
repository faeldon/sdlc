# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 20d8ff3a-9501-43bc-b006-7702675dddd7
Task: review

### Call 1

Command:
    ls -R .sdlc/work/315-encoding-on-windows && git log --oneline -6 && git status --short
Exit: 0
Output:
     M tests/test_adoption.py
     M tests/test_autopilot.py
     M tests/test_bugs.py
     M tests/test_evals.py
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py
     M tests/test_factory_gate.py
     M tests/test_factory_loop.py
     M tests/test_gate_queue.py
     M tests/test_modules.py
     M tests/test_next_up.py
     M tests/test_readiness.py
     M tests/test_register_lands.py
     M tests/test_sdlc.py
     M tests/test_setup_lifecycle.py
     M tests/test_train.py
     M tests/test_update.py
     M tests/test_upstream.py
     M tests/test_windows.py
    ?? .sdlc/work/315-encoding-on-windows/

### Call 2

Command:
    git diff tests/test_windows.py tests/test_setup_lifecycle.py scripts/factory_records.py tests/conftest.py
Exit: 0
Output:
    +        '    open(p, "w", encoding="utf-8")\n'
    +        "@pytest.fixture(autouse=True)\n"
    +        "def env(p):\n"
    +        "    p.read_text()\n"
    +    )
    +    assert _helper_findings(source, shared) == [
    +        "_git:2",
    +        "_read:7",
    +        "_write:4",
    +        "base:19",
    +        "conftest.py:_shared:2",
    +        "conftest.py:env:5",
    +        "plugin:16",
    +    ]
    +    assert _helper_findings(source.replace("@pytest.mark.portable\n", ""), shared) == []
    +
    +
     def test_every_script_is_a_windows_script() -> None:
         """299: every Python script the plugin runs, core's and the factory's, is held to the Windows
         rules, so a module split out later fails here until it is listed."""

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_windows.py -k "helper"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 93%]
    .....                                                                    [100%]
    77 passed, 139 deselected in 2.48s

### Call 4

Command:
    env LC_ALL=en_US.ISO8859-1 PYTHONUTF8=0 uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_mark_spec_records_the_blob_of_spec_md tests/test_setup_lifecycle.py::test_uninstall_leaves_the_pre_setup_tree
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 48.98s

### Call 5

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_a_stray_byte_in_the_ledger_reads_past_it tests/test_modules.py::test_factory_records_reads_file_or_empty_through_one_helper
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 0.06s

### Call 6

Command:
    uv run --group dev python -B -c "
    import subprocess, sys
    sys.path.insert(0, 'tests')
    import test_windows as w
    show = lambda p: subprocess.run(['git', 'show', 'HEAD:' + p], capture_output=True, encoding='utf-8', check=True).stdout
    for f in ('tests/test_setup_lifecycle.py', 'tests/test_sdlc.py'):
        found = w._helper_findings(show(f), show('tests/conftest.py'))
        print(f, len(found), found)
    "
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    tests/test_setup_lifecycle.py 13 ['_git:51', '_set_up:436', '_set_up:437', '_set_up:438', '_set_up:439', '_set_up:440', '_setup:413', 'bare:424', 'bare:425', 'bare:427', 'plugin:68', 'plugin:69', 'plugin:72']
    tests/test_sdlc.py 9 ['_change:194', '_change:196', '_first_build:268', '_first_build:272', '_git:738', '_repo:752', '_repo:753', '_repo:756', '_upgraded_build:334']

### Call 7

Command:
    grep -rnE "usefixtures|getfixturevalue|pytestmark|fixture\(.*name=|^class Test" tests/*.py; grep -n -A14 "^def _portable_tests" tests/test_windows.py
Exit: 0
Output:
    tests/test_modules.py:17:pytestmark = pytest.mark.portable
    tests/test_windows.py:20:pytestmark = pytest.mark.portable
    tests/test_windows.py:264:    every one when the module's `pytestmark` names it."""
    tests/test_windows.py:267:        and any(isinstance(t, ast.Name) and t.id == "pytestmark" for t in node.targets)
    tests/test_windows.py:406:    assert _unencoded("pytestmark = pytest.mark.portable\ndef test_c(p):\n    p.read_text()\n") == [
    262:def _portable_tests(tree: ast.Module) -> list[ast.FunctionDef]:
    263-    """The test functions in `tree` that CI's Windows job runs: each marked `portable` itself, or
    264-    every one when the module's `pytestmark` names it."""
    265-    marked = any(
    266-        isinstance(node, ast.Assign)
    267-        and any(isinstance(t, ast.Name) and t.id == "pytestmark" for t in node.targets)
    268-        and "portable" in ast.unparse(node.value)
    269-        for node in tree.body
    270-    )
    271-    return [
    272-        node
    273-        for node in ast.walk(tree)
    274-        if isinstance(node, ast.FunctionDef)
    275-        and node.name.startswith("test_")
    276-        and (marked or any("portable" in ast.unparse(d) for d in node.decorator_list))

