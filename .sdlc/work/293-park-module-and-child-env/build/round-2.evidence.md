# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1f777edb-949f-424e-a416-782cfca3ffdb
Task: rework

### Call 1

Command:
    grep -n "def _given_child_env" -A 50 tests/test_modules.py | sed -n 1,60p
Exit: 0
Output:
    696-    command added without it fails here."""
    697-    wrong, given = [], set()
    698-    for path in FACTORY_SCRIPTS:
    699-        for function, call in _children(path):
    700-            if _given_child_env(call):
    701-                given.add(function)
    702-            elif not _git_call(call) and function not in OWN_ENV:
    703-                wrong.append(f"{path.name}:{call.lineno} in {function}")
    704-    assert not wrong, f"these start a child without child_env(): {wrong}"
    705-    assert given >= HOST_CHILDREN, f"no child_env() in {sorted(HOST_CHILDREN - given)}"
    706-
    707-
    708-def test_one_env_builder() -> None:
    709-    """293 R8: `child_env()` is the one builder of a host command's or agent's environment:
    710-    `factory.py` defines it, and neither it nor a bound module defines `share_env` or
    711-    `agent_env`."""
    712-    assert "child_env" in _defined(_tree(FACTORY_PY))
    713-    for path in FACTORY_SCRIPTS:
    714-        old = {"share_env", "agent_env"} & _defined(_tree(path))
    715-        assert not old, f"{path.name} still defines {sorted(old)}"

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); s = p.read_text(encoding="utf-8")
    pairs = [
    ('''# The host's commands and `claude`, each of which must take `child_env()`.
    HOST_CHILDREN = {"_run_check", "_run_setup", "_serve", "shots", "_claude"}
    ''',
    '''# The host's commands and `claude`, each of which must take `child_env()`: the check, the build
    # and `claude` with the share of `gate_jobs` (one argument), the setup and the UI commands with no
    # share of the script's (none), as REFERENCE.md's *The machine's share* promises.
    SHARED_CHILDREN = {"_run_check", "_claude"}
    UNSHARED_CHILDREN = {"_run_setup", "_serve", "shots"}
    HOST_CHILDREN = SHARED_CHILDREN | UNSHARED_CHILDREN
    '''),
    ('''def _given_child_env(call: ast.Call) -> bool:
        """Whether `call` passes `env=` built by `child_env()`, bare or as `factory.child_env()`."""
        for keyword in call.keywords:
            if keyword.arg == "env" and isinstance(keyword.value, ast.Call):
                func = keyword.value.func
                if isinstance(func, ast.Name) and func.id == "child_env":
                    return True
                if (
                    isinstance(func, ast.Attribute)
                    and func.attr == "child_env"
                    and isinstance(func.value, ast.Name)
                    and func.value.id == "factory"
                ):
                    return True
        return False
    ''',
    '''def _given_child_env(call: ast.Call) -> ast.Call | None:
        """The `child_env()` call `call` passes as `env=`, bare or as `factory.child_env()`; None
        when its `env=` is built otherwise, or it passes none."""
        for keyword in call.keywords:
            if keyword.arg == "env" and isinstance(keyword.value, ast.Call):
                func = keyword.value.func
                if isinstance(func, ast.Name) and func.id == "child_env":
                    return keyword.value
                if (
                    isinstance(func, ast.Attribute)
                    and func.attr == "child_env"
                    and isinstance(func.value, ast.Name)
                    and func.value.id == "factory"
                ):
                    return keyword.value
        return None
    '''),
    ('''    """293 R9: every child the factory starts is git's, one of `OWN_ENV`'s, or given
        `child_env()`; and each host command and `claude` takes `child_env()`, so a fifth host
        command added without it fails here."""
        wrong, given = [], set()
        for path in FACTORY_SCRIPTS:
            for function, call in _children(path):
                if _given_child_env(call):
                    given.add(function)
                elif not _git_call(call) and function not in OWN_ENV:
                    wrong.append(f"{path.name}:{call.lineno} in {function}")
        assert not wrong, f"these start a child without child_env(): {wrong}"
        assert given >= HOST_CHILDREN, f"no child_env() in {sorted(HOST_CHILDREN - given)}"
    ''',
    '''    """293 R9, R10: every child the factory starts is git's, one of `OWN_ENV`'s, or given
        `child_env()`; and each host command and `claude` takes `child_env()`, so a fifth host
        command added without it fails here. The check, the build and `claude` pass it the share of
        `gate_jobs`, one argument; the setup and the UI commands pass none, so they are never given an
        `SDLC_CPUS` of the script's."""
        wrong, given, shares = [], set(), {}
        for path in FACTORY_SCRIPTS:
            for function, call in _children(path):
                env = _given_child_env(call)
                if env is not None:
                    given.add(function)
                    shares.setdefault(function, []).append(len(env.args) + len(env.keywords))
                elif not _git_call(call) and function not in OWN_ENV:
                    wrong.append(f"{path.name}:{call.lineno} in {function}")
        assert not wrong, f"these start a child without child_env(): {wrong}"
        assert given >= HOST_CHILDREN, f"no child_env() in {sorted(HOST_CHILDREN - given)}"
        shared = sorted(f for f in SHARED_CHILDREN if set(shares[f]) != {1})
        unshared = sorted(f for f in UNSHARED_CHILDREN if set(shares[f]) != {0})
        assert not shared, f"child_env() is given no jobs in {shared}: they take the share"
        assert not unshared, f"child_env() is given jobs in {unshared}: they take no SDLC_CPUS"
    '''),
    ]
    for o, n in pairs:
        assert s.count(o) == 1, o[:60]; s = s.replace(o, n)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff check tests/test_modules.py && uv run --group dev ruff format --check tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted
    [This command modified 1 file you've previously read: tests/test_modules.py. Call Read before editing.]

### Call 3

Command:
    cp plugins/factory/scripts/factory.py /tmp/b293/factory.bak && python3 -c "
    from pathlib import Path
    p=Path('plugins/factory/scripts/factory.py');s=p.read_text(encoding='utf-8')
    o='stderr=subprocess.STDOUT, env=child_env(), **group,';assert s.count(o)==1
    p.write_text(s.replace(o,'stderr=subprocess.STDOUT, env=child_env(2), **group,'),encoding='utf-8',newline='\n')"; uv run --group dev pytest -q tests/test_modules.py::test_every_host_command_gets_child_env 2>&1 | grep -E "AssertionError|passed|failed"; cp /tmp/b293/factory.bak plugins/factory/scripts/factory.py && grep -c "env=child_env(), \*\*group" plugins/factory/scripts/factory.py
Exit: 0
Output:
    E       AssertionError: child_env() is given jobs in ['_serve']: they take no SDLC_CPUS
    tests/test_modules.py:718: AssertionError
    1 failed in 1.14s
    1

### Call 4

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_every_host_command_gets_child_env tests/test_modules.py::test_one_env_builder
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 1.78s

### Call 5

Command:
    git diff --stat plugins/factory/scripts/factory.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
     plugins/factory/scripts/factory.py | 398 +++++++------------------------------
     1 file changed, 69 insertions(+), 329 deletions(-)
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    392 files already formatted

