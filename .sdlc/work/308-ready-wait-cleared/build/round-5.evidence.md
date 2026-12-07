# Evidence: build/round-5.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6a2225f2-8c53-4790-b8f0-1b47fe560641
Task: rework

### Call 1

Command:
    grep -n "^def cmd_accept" plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_land.py -k test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    7761:def cmd_accept(root: Path, ident: str) -> int:
    ________ test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed _________
        def test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed(tmp_path, capsys) -> None:
            now fails: the latest attempt is `FAIL`, so the checks show unpassed and `auto` is refused."""
            tree, folder = _at_build(root, "refailed")
    >       assert parts["checks"] and not any(c["passed"] for c in parts["checks"]), parts["checks"]
    E       AssertionError: [{'name': 'It runs', 'command': 'false', 'passed': True}]
    E       assert ([{'name': 'It runs', 'command': 'false', 'passed': True}] and not True)
    E        +  where True = any(<generator object test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed.<locals>.<genexpr> at 0x10958f510>)
    FAILED tests/test_land.py::test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed
    1 failed, 163 deselected in 19.25s

### Call 2

Command:
    grep -n "though the build's digest has since given way" -B3 -A1 plugins/factory/scripts/landing.py; grep -n "def _shipped_uncommitted" -A3 plugins/factory/scripts/landing.py
Exit: 0
Output:
    552-    # Passed when its accept record is a vouched, current `PASS` (308 R11): `precheck`'s during
    553-    # the build, or `accept`'s since, on the build and `checks.md` as they stand. A change shipped
    554-    # whose commit failed passed them before ship stamped it (`cmd_land()` refuses it otherwise),
    555:    # though the build's digest has since given way to `HEAD` (308 D3).
    556-    where = root or folder.parents[2]
    1801:def _shipped_uncommitted(root: Path, folder: Path) -> bool:
    1802-    """Whether change `folder` says `stage: shipped` and its landing commit failed
    1803-    (`_commit_failed()`): ship stamped it, so its checks passed before (308 D3)."""
    1804-    meta = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))

### Call 3

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_factory_docs.py tests/test_modules.py tests/test_autopilot.py::test_every_signal_has_a_kind
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 24%]
    ........................................................................ [ 49%]
    ........................................................................ [ 73%]
    ........................................................................ [ 98%]
    ....                                                                     [100%]
    292 passed in 101.76s (0:01:41)

