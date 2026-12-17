# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2586cbdf-bb98-42cd-8093-1d7636838061
Task: build

### Call 1

Command:
    cd .sdlc/work/420-scratch-repos-never-gc-and-git-failures-say-why && ls && cat intent.md spec.md plan.md 2>/dev/null; cat decisions.md 2>/dev/null
Exit: 1
Output:
      session-scoped on its own `MonkeyPatch`; the suite stays portable (the Windows job).

    ## Constraints

    - Tests only; no change to `scripts/` or `plugins/`.
    - The stderr hook only adds to a failure's report; it never changes a test's outcome.

    ## Open questions

    - None. If the flake persists with gc off, the stderr now in the report says what to look at next.

    ## Approach

    In `git_identity()`, add `[gc]\n\tauto = 0\n[maintenance]\n\tauto = false\n` to the config it
    writes, and a test that a child `git config --get gc.auto` and `maintenance.auto` read them. Add a
    `pytest_runtest_makereport` hook (or `pytest_exception_interact`) in `tests/conftest.py` that, for
    a call-phase failure whose exception is a `CalledProcessError`, appends its `stderr` (else
    `stdout`) as a report section, and a test (via `pytester` or a direct call to the hook) that a
    failing git call's report includes git's message. Leave the individual `_git` helpers as they are.
    Nits taken in: 2026-12-17-6.

### Call 2

Command:
    cat tests/conftest.py; ls tests | head -80; grep -n "pytester\|-p no" pyproject.toml tests/*.py | head
Exit: 0
Output:
    test_records_ledger.py
    test_register_lands.py
    test_registry.py
    test_release.py
    test_resolve.py
    test_retro_hosts.py
    test_retro.py
    test_risk.py
    test_sdlc.py
    test_setup_lifecycle.py
    test_ship_ledger.py
    test_ship_marker.py
    test_ship_rounds.py
    test_skills.py
    test_spawn_git.py
    test_suite_shape.py
    test_surface.py
    test_train.py
    test_unrun.py
    test_update.py

### Call 3

Command:
    head -40 tests/test_spawn_git.py; grep -n "git_identity\|GIT_CONFIG\|conftest" tests/*.py | grep -v "^tests/conftest" | head -20; head -30 tests/test_suite_shape.py
Exit: 0
Output:
    import pytest

    TESTS = Path(__file__).resolve().parent
    # pytest's own fixtures, which a test asks for only to use: never for a side effect. Kept by hand,
    # since a list taken from pytest would sweep in those asked for their effect (`recwarn`, `request`).
    BUILT_IN = {"tmp_path", "tmp_path_factory", "capsys", "capfd", "caplog", "monkeypatch"}


    def unused_fixtures(source: str) -> list[str]:
        """Each test function in `source` (a `test_` def, at any depth) with a `BUILT_IN` parameter
        its body, nested functions included, never names: `<name>: <fixture>`."""
        found = []
        for node in ast.walk(ast.parse(source)):
            if not isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
                continue
            if not node.name.startswith("test_"):
                continue
            named = {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}
            found += [

### Call 4

Command:
    uv run --group dev python -c "import pytest; print(pytest.__version__)"; grep -n "markers\|portable" pyproject.toml
Exit: 0
Output:
    Using CPython 3.12.10
    Creating virtual environment at: .venv
    Installed 12 packages in 29ms
    9.1.1
    38:markers = [
    39:  "portable: must pass on Windows too; the Windows CI job runs only these",

### Call 5

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_git_harness.py 2>&1 | tail -15
Exit: 0
Output:
                outcome="failed" if call.excinfo else "passed",
                longrepr=None,
                when=call.when,
            )
    >       hook = conftest.pytest_runtest_makereport(None, call)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'conftest' has no attribute 'pytest_runtest_makereport'

    tests/test_git_harness.py:44: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_git_harness.py::test_no_scratch_repo_runs_git_automatic_gc_or_maintenance
    FAILED tests/test_git_harness.py::test_a_failing_git_calls_report_carries_gits_message
    FAILED tests/test_git_harness.py::test_the_report_shows_stdout_when_stderr_is_empty_and_decodes_bytes
    FAILED tests/test_git_harness.py::test_the_hook_adds_nothing_to_any_other_report
    4 failed in 0.16s

### Call 6

Command:
    uv run --group dev pytest -q tests/test_git_harness.py tests/test_spawn_git.py tests/test_suite_shape.py
Exit: 0
Output:
    ................................................                         [100%]
    48 passed in 35.32s

### Call 7

Command:
    printf 'import subprocess\ndef test_x(tmp_path):\n    subprocess.run(["git","rev-parse","HEAD"],cwd=tmp_path,check=True,capture_output=True)\n' > tests/test_zz_tmp.py; uv run --group dev pytest -q -p no:xdist tests/test_zz_tmp.py 2>&1 | grep -A2 "output of"; rm tests/test_zz_tmp.py; git status --short
Exit: 0
Output:
    ------------------------ output of `git rev-parse HEAD` ------------------------
    fatal: not a git repository (or any of the parent directories): .git
    =========================== short test summary info ============================
     M tests/conftest.py
    ?? .sdlc/work/420-scratch-repos-never-gc-and-git-failures-say-why/
    ?? tests/test_git_harness.py

### Call 8

Command:
    uv run --group dev ruff check tests/conftest.py tests/test_git_harness.py && uv run --group dev ruff format --check tests/conftest.py tests/test_git_harness.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 9

Command:
    grep -rn "gc\.auto\|maintenance\|report.sections\|makereport" tests scripts plugins --include=*.py | grep -v test_git_harness | head
Exit: 0
Output:
    tests/conftest.py:98:    maintenance (420), which detaches after a commit and repacks while the test's next git call
    tests/conftest.py:107:        "[gc]\n\tauto = 0\n[maintenance]\n\tauto = false\n",
    tests/conftest.py:128:def pytest_runtest_makereport(item, call):
    tests/conftest.py:139:            report.sections.append((f"output of `{shown}`", said))
    tests/test_playbook.py:44:        "The process is a loop: what maintenance finds re-enters as a new intent",

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 420
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/420-scratch-repos-never-gc-and-git-failures-say-why/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset o

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

