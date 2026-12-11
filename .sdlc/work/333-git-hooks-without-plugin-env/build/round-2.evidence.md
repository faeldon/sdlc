# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 26f148b9-2f65-444f-9d5f-97d3a113f892
Task: rework

### Call 1

Command:
    cat .sdlc/work/333-git-hooks-without-plugin-env/reviews/round-1/verified.md | head -40; python3 - <<'EOF'
    import ast,glob
    WR={"_go_on","_git_env","_git_run","_rebase_settling"}
    for p in sorted(glob.glob('scripts/*.py')+glob.glob('scripts/trackers/*.py')+glob.glob('plugins/factory/scripts/*.py')):
        t=ast.parse(open(p).read())
        for top in t.body:
            for fn in (top.body if isinstance(top,ast.ClassDef) else [top]):
                if not isinstance(fn,(ast.FunctionDef,)): continue
                for n in ast.walk(fn):
                    if isinstance(n,ast.Dict) and any(isinstance(k,ast.Constant) and str(k.value).startswith("GIT_") for k in n.keys):
                        print("DICT",p,fn.name,ast.unparse(n))
                    if isinstance(n,ast.Call):
                        f=n.func; name=f.id if isinstance(f,ast.Name) else f.attr if isinstance(f,ast.Attribute) else None
                        if name=="git_env" and (n.args or n.keywords): print("GE",p,fn.name,ast.unparse(n))
                        if name in WR: print("WR",p,fn.name,ast.unparse(n)[:120], "environ" in ast.unparse(fn))
    EOF
Exit: 0
Output:
    WR plugins/factory/scripts/landing.py _replay _git_run(root, ['show', f'{pre}:{rel}'], binary=True) False
    WR plugins/factory/scripts/landing.py _replay _git_run(root, ['cat-file', 'blob', sha], binary=True) False
    DICT plugins/factory/scripts/landing.py cmd_resolve {'GIT_EDITOR': 'true'}
    WR plugins/factory/scripts/landing.py cmd_resolve _git_run(root, ['rebase', '--continue'], env=env) False
    WR plugins/factory/scripts/landing.py cmd_resolve _rebase_settling(root, tip, upstream, env) False
    WR plugins/factory/scripts/landing.py cmd_resolve _rebase_settling(root, onto, mine['on'], env) False
    GE scripts/closing.py _push sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})
    DICT scripts/closing.py _push {'GIT_TERMINAL_PROMPT': '0'}
    GE scripts/sdlc.py _git_env git_env(env)
    DICT scripts/sdlc.py _base_tree {'GIT_INDEX_FILE': str(tmp / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}
    WR scripts/sdlc.py _base_tree _git_env(home, env, 'read-tree', commit) False
    WR scripts/sdlc.py _base_tree _git_env(home, env, 'checkout-index', '-a', f'--prefix={tree.as_posix()}/') False
    GE scripts/sdlc.py _go_on git_env(over)
    DICT scripts/sdlc.py cmd_resolve {'GIT_EDITOR': 'true'}
    WR scripts/sdlc.py cmd_resolve _go_on(tree, env) False
    WR scripts/sdlc.py cmd_resolve _go_on(tree, env) False
    GE scripts/sdlc.py _fetch_notes git_env({'GIT_TERMINAL_PROMPT': '0'})
    DICT scripts/sdlc.py _fetch_notes {'GIT_TERMINAL_PROMPT': '0'}
    GE scripts/updates.py latest_release sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})
    DICT scripts/updates.py latest_release {'GIT_TERMINAL_PROMPT': '0'}

### Call 2

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    anchor='def test_one_env_builder() -> None:'
    new='''# 333 R4: what each git call sets over `git_env()`, by the function that sets it: every dict
    # literal holding a `GIT_*` key, as written, so a value dropped, changed or spread over
    # `os.environ` again changes the text; and every `git_env(...)` given anything, so an override
    # lost on its way to git does too.
    GIT_OVERRIDES = {
        ("sdlc.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
        ("sdlc.py", "_base_tree"): [
            "{'GIT_INDEX_FILE': str(tmp / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}"
        ],
        ("sdlc.py", "_fetch_notes"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
        ("closing.py", "_push"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
        ("updates.py", "latest_release"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
        ("landing.py", "_land_close_step"): ["{'GIT_EDITOR': 'true'}"],
        ("landing.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
    }
    GIT_ENV_GIVEN = {
        ("sdlc.py", "_git_env"): ["git_env(env)"],
        ("sdlc.py", "_go_on"): ["git_env(over)"],
        ("sdlc.py", "_fetch_notes"): ["git_env({'GIT_TERMINAL_PROMPT': '0'})"],
        ("closing.py", "_push"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
        ("updates.py", "latest_release"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
        ("landing.py", "_git_run"): ["factory.git_env(env)"] * 2,
    }
    # The wrappers that take a caller's overrides and hand them to `git_env()`.
    GIT_FORWARDERS = {"_git_env", "_go_on", "_git_run", "_rebase_settling"}


    def test_each_git_call_keeps_its_overrides() -> None:
        """333 R4: `GIT_EDITOR` for resolve's and the landing's rebases, `GIT_TERMINAL_PROMPT` for
        the push, the notes fetch and the update check, `GIT_INDEX_FILE` and `GIT_LFS_SKIP_SMUDGE`
        for `_base_tree()`: each is set where `GIT_OVERRIDES` says, as it says, and reaches
        `git_env()` as `GIT_ENV_GIVEN` says; and no function that hands overrides to a wrapper in
        `GIT_FORWARDERS` reads `os.environ`, so none lays the plugin's `PATH` back over them."""
        paths = [
            *sorted((ROOT / "scripts").glob("*.py")),
            *sorted((ROOT / "scripts" / "trackers").glob("*.py")),
            *sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")),
        ]
        overrides, given, environ = {}, {}, []
        for path in paths:
            for top in _tree(path).body:
                for fn in top.body if isinstance(top, ast.ClassDef) else [top]:
                    if not isinstance(fn, ast.FunctionDef):
                        continue
                    key, forwards = (path.name, fn.name), False
                    for node in ast.walk(fn):
                        if isinstance(node, ast.Dict) and any(
                            isinstance(k, ast.Constant) and str(k.value).startswith("GIT_")
                            for k in node.keys
                        ):
                            overrides.setdefault(key, []).append(ast.unparse(node))
                        if not isinstance(node, ast.Call):
                            continue
                        func = node.func
                        name = getattr(func, "id", None) or getattr(func, "attr", None)
                        if name == "git_env" and (node.args or node.keywords):
                            given.setdefault(key, []).append(ast.unparse(node))
                        if name in GIT_FORWARDERS and fn.name not in GIT_FORWARDERS:
                            forwards = True
                    if forwards and "os.environ" in ast.unparse(fn):
                        environ.append(f"{path.name} in {fn.name}")
        assert overrides == GIT_OVERRIDES, overrides
        assert given == GIT_ENV_GIVEN, given
        assert not environ, f"these read os.environ beside a git call's overrides: {environ}"


    '''
    assert s.count(anchor)==1
    open(p,'w').write(s.replace(anchor,new+anchor))
    EOF
    uv run --group dev ruff format tests/test_modules.py && uv run --group dev pytest -q tests/test_modules.py::test_each_git_call_keeps_its_overrides 2>&1 | tail -3
Exit: 0
Output:
    1 file left unchanged
    .                                                                        [100%]
    1 passed in 0.40s

### Call 3

Command:
    cat > /tmp/333-mut.py <<'EOF'
    import shutil, subprocess, sys
    muts = [
     ("scripts/sdlc.py", '    env = {"GIT_EDITOR": "true"}\n\n    def finish', '    env = {**os.environ, "GIT_EDITOR": "true"}\n\n    def finish'),
     ("plugins/factory/scripts/landing.py", '                env={"GIT_EDITOR": "true"},', '                env={**os.environ, "GIT_EDITOR": "true"},'),
     ("plugins/factory/scripts/landing.py", '    env = {"GIT_EDITOR": "true"}', '    env = {**os.environ, "GIT_EDITOR": "true"}'),
     ("scripts/sdlc.py", 'env=git_env({"GIT_TERMINAL_PROMPT": "0"}),', 'env=git_env(),'),
     ("scripts/updates.py", 'env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),', 'env=sdlc.git_env(),'),
     ("scripts/sdlc.py", ', "GIT_LFS_SKIP_SMUDGE": "1"}', '}'),
     ("scripts/sdlc.py", 'env=git_env(over)', 'env=git_env()'),
    ]
    for path, old, new in muts:
        text = open(path).read()
        assert text.count(old) == 1, (path, old)
        shutil.copy(path, "/tmp/333-mut-backup")
        open(path, "w").write(text.replace(old, new))
        try:
            r = subprocess.run(["uv", "run", "--group", "dev", "pytest", "-q",
                "tests/test_modules.py::test_each_git_call_keeps_its_overrides",
                "tests/test_modules.py::test_every_git_call_gets_git_env"], capture_output=True, text=True)
            print("RED " if r.returncode else "MISSED ", path, new[:50])
        finally:
            shutil.copy("/tmp/333-mut-backup", path)
    EOF
    python3 /tmp/333-mut.py && git diff --stat | tail -1
Exit: 0
Output:
    RED  scripts/sdlc.py     env = {**os.environ, "GIT_EDITOR": "true"}


    RED  plugins/factory/scripts/landing.py                 env={**os.environ, "GIT_EDITOR": "
    RED  plugins/factory/scripts/landing.py     env = {**os.environ, "GIT_EDITOR": "true"}
    RED  scripts/sdlc.py env=git_env(),
    RED  scripts/updates.py env=sdlc.git_env(),
    RED  scripts/sdlc.py }
    RED  scripts/sdlc.py env=git_env()
     12 files changed, 342 insertions(+), 45 deletions(-)

### Call 4

Command:
    sed -n 278,300p docs/REFERENCE.md
Exit: 0
Output:
    Every host command the plugin runs (the gate's check and build, `accept`'s checks, the cases'
    `scope` and `run`, `close_cleanup`, release's `after_bump`, `prepare` and `publish`, the lookup and
    `archive.command`, the worktree setup and `[ui]`'s commands) and every agent session the factory
    starts gets the environment the plugin was started in, minus the plugin's own virtual
    environment: the `VIRTUAL_ENV` naming it and every `PATH` entry inside it. `uv run --script` puts
    that environment first on `PATH`, so without this a bare `python` in a host's command would be the
    plugin's, with none of the host's packages. Everything else reaches the command as it was: your
    `PATH` in its order, your own virtualenv's folder on it, and every other variable. One case can't
    be undone: `uv` sets `VIRTUAL_ENV` before the plugin's first line runs, so a `VIRTUAL_ENV` you had
    set yourself is gone by then, though your venv's folder on `PATH` stays. Each gate attempt's record
    says, on its `Python:` line after `Exit:`, the `python` (else `python3`) that the check's `PATH`
    finds first, or `none on PATH`: an interpreter that isn't the host's shows there at a glance.

    ### The machine's share: `SDLC_CPUS`

    The host's check and build as the factory runs them (the gate's `[commands] check`, or
    `round_check` in a build round, `factory.py check`, a landing's `[commands] build`), every agent
    session it starts, and the hand gate's check
    (`sdlc.py gate`) run with `SDLC_CPUS` set to their share of the machine: the usable cores divided

### Call 5

Command:
    python3 - <<'EOF'
    p='.sdlc/work/333-git-hooks-without-plugin-env/plan.md'
    s=open(p).read()
    o="- R4 (values kept): `tests/test_resolve.py`"
    n="- R4 (each override pinned where it is set and where it reaches `git_env()`, and no `os.environ`\n  beside a wrapper's overrides): `tests/test_modules.py::test_each_git_call_keeps_its_overrides`.\n"+o
    assert s.count(o)==1; s=s.replace(o,n)
    o2="- `AGENTS.md`: the `host_env()` sentence names `git_env()` (R9)."
    s=s.replace(o2,o2+"\n- `docs/REFERENCE.md`: *The environment a host's command gets* says git, and its hooks, get it too.")
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    402 files already formatted
    [This command modified 1 file you've previously read: .sdlc/work/333-git-hooks-without-plugin-env/plan.md. Call Read before editing.]

### Call 6

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_each_git_call_keeps_its_overrides tests/test_modules.py::test_every_git_call_gets_git_env tests/test_modules.py::test_the_docs_point_to_the_parking_module tests/test_nothing_local.py tests/test_feature_map.py
Exit: 0
Output:
    .....................                                                    [100%]
    21 passed in 2.05s

## Run 2

Session: 26f148b9-2f65-444f-9d5f-97d3a113f892
Task: mend

### Call 1

Command:
    python3 /tmp/333-mut.py
Exit: 0
Output:
    RED  scripts/sdlc.py     env = {**os.environ, "GIT_EDITOR": "true"}


    RED  plugins/factory/scripts/landing.py                 env={**os.environ, "GIT_EDITOR": "
    RED  plugins/factory/scripts/landing.py     env = {**os.environ, "GIT_EDITOR": "true"}
    RED  scripts/sdlc.py env=git_env(),
    RED  scripts/updates.py env=sdlc.git_env(),
    RED  scripts/sdlc.py }
    RED  scripts/sdlc.py env=git_env()

### Call 2

Command:
    git diff --stat
Exit: 0
Output:
     AGENTS.md                            |   4 +-
     docs/REFERENCE.md                    |   4 +-
     plugins/factory/scripts/autopilot.py |   2 +-
     plugins/factory/scripts/factory.py   |  25 ++++--
     plugins/factory/scripts/landing.py   |  17 ++--
     scripts/closing.py                   |  11 +--
     scripts/retro.py                     |   7 +-
     scripts/sdlc.py                      |  53 ++++++++----
     scripts/updates.py                   |   2 +-
     tests/test_adoption.py               |  48 +++++++++++
     tests/test_land.py                   |  35 ++++++++
     tests/test_modules.py                | 156 ++++++++++++++++++++++++++++++++++-
     tests/test_windows.py                |  27 ++++++
     13 files changed, 345 insertions(+), 46 deletions(-)

### Call 3

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 4

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    405 files already formatted

### Call 5

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_each_git_call_keeps_its_overrides tests/test_modules.py::test_every_git_call_gets_git_env tests/test_modules.py::test_the_docs_point_to_the_parking_module tests/test_nothing_local.py tests/test_feature_map.py
Exit: 0
Output:
    .....................                                                    [100%]
    21 passed in 2.11s

