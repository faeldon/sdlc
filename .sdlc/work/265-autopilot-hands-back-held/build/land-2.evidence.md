# Evidence: build/land-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5e61df48-a838-4c6f-9dd7-aa0be7d9e3c3
Task: land-fix

### Call 1

Command:
    grep -n "def sdlc" -A3 tests/test_autopilot.py; grep -n "_sdlc(" plugins/factory/scripts/autopilot.py plugins/factory/scripts/landing.py | head; grep -n "^def _sdlc" -A4 plugins/factory/scripts/factory.py
Exit: 0
Output:
    677:    def sdlc(self, args, cwd):
    678-        if args[0] == "config":
    679-            return 0, DOCS, ""
    680-        if args[:2] == ["status", "--json"]:
    plugins/factory/scripts/autopilot.py:223:    _, cfg, _ = factory._sdlc(["config"], root)
    plugins/factory/scripts/autopilot.py:374:    code, data, said = factory._sdlc(["status", "--json"], main)
    plugins/factory/scripts/autopilot.py:1098:    code, _, said = factory._sdlc(["new", slug, "--tier", tier, "--worktree"], main)
    plugins/factory/scripts/landing.py:309:    _, pre, out = factory._sdlc(["preflight", folder.name], worktree, pinned=True)
    plugins/factory/scripts/landing.py:407:    _, data, said = factory._sdlc(["bugs"], worktree)
    plugins/factory/scripts/landing.py:1414:        code, _, said = factory._sdlc(["next-entry", "--count", str(want)], root)
    plugins/factory/scripts/landing.py:1571:        code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)
    plugins/factory/scripts/landing.py:1591:        code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)
    plugins/factory/scripts/landing.py:1657:    _, cfg_out, _ = factory._sdlc(["config"], root)
    plugins/factory/scripts/landing.py:1952:    code, closed, said = factory._sdlc(["close", ident], main)
    7719:def _sdlc(args: list[str], cwd: Path, *, pinned: bool = False) -> tuple[int, dict | None, str]:
    7720-    """Run `sdlc.py <args>` of this factory's own version from `cwd`, and return its exit, its
    7721-    JSON when it printed one, and its output. Text mode in UTF-8, no shell, nothing on stdin.
    7722-    `pinned` stops `sdlc.py` handing the command to a change's own `scripts/` (`OWN_SCRIPT_ENV`),
    7723-    so this version answers it too."""

### Call 2

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_a_held_ready_change_is_handed_back_at_stage_test 2>&1 | grep -E "TypeError|passed|failed"
Exit: 0
Output:
    E       TypeError: Steps.sdlc() got an unexpected keyword argument 'pinned'
    plugins/factory/scripts/landing.py:309: TypeError
    1 failed in 14.98s

### Call 3

Command:
    uv run --group dev pytest -q -n auto tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 68%]
    .................................                                        [100%]
    105 passed in 16.44s

### Call 4

Command:
    uv run --group dev ruff check tests/test_autopilot.py && uv run --group dev ruff format --check tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

