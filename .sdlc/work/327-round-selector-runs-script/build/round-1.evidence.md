# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a9ed2cc7-99be-4250-8199-0c7b78e4d138
Task: build

### Call 1

Command:
    ls .sdlc/work/327-round-selector-runs-script && cat .sdlc/work/327-round-selector-runs-script/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    that aren't `test_*.py`, such as `factory_helpers.py` and `train_driver.py`): a helper function
    that starts a script the same way marks every test file that calls it, reusing the caller reading
    the selector already has for the tests' helpers where it fits. A file that fails to parse is kept,
    as running a script. Keep the module's docstring bullet on rule (e) true to the new rule.

    Update `test_a_test_that_runs_a_script_whole_follows_every_script` and add the cases the Outcome
    lists, in the selector's own scratch-repo fixture. Measure the counts the Outcome asks for by
    running the selector on this repo with `SDLC_CHANGED` and `SDLC_FORK` set, and write them in the
    change's `notes.md`.

    Out of scope: skipping a docstring-only or comment-only diff to a script altogether, and any other
    rule of the selector. Either can be a seed of its own once this one's count is known.

    ## Open questions

    - None.
    ?? .sdlc/work/327-round-selector-runs-script/
    8b72e366 Retire 2026-12-08-38
    7c247c18 Retire 2026-11-22-44
    8808a7f0 Close 326-landing-step-memo

### Call 2

Command:
    wc -l .sdlc/round-tests.py tests/test_round_tests.py && cat .sdlc/round-tests.py
Exit: 0
Output:
        return sorted(picked)


    def main() -> int:
        changed, fork = os.environ.get("SDLC_CHANGED"), os.environ.get("SDLC_FORK")
        root = Path.cwd()
        if changed is None or not fork or _git(root, "cat-file", "-e", f"{fork}^{{commit}}") is None:
            print(WHOLE)
            return 0
        try:
            picked = select(root, [p for p in changed.split("\n") if p], fork)
        except Exception as e:  # a selector that can't tell runs everything, never less
            print(f"round-tests: {e}; running every test", file=sys.stderr)
            picked = [WHOLE]
        print("\n".join(picked))
        return 0


    if __name__ == "__main__":
        sys.exit(main())

### Call 3

Command:
    cat tests/test_round_tests.py && cat tests/uv_run.py | head -40 && ls tests/*.py | grep -v /test_
Exit: 0
Output:
    def uv_script(
        script: Path, cwd: Path, args, env: dict, timeout: float | None = None
    ) -> subprocess.CompletedProcess:
        """`uv run --script`, as the skills run it. When uv can't reach the package index (no network,
        as on a gate whose machine lost its DNS), the script never ran, so it runs once more from the
        packages uv's cache holds; with none there, the test skips naming the network. With the
        network up nothing changes: a dependency the script doesn't declare still fails it."""

        def run(*flags: str) -> subprocess.CompletedProcess:
            return subprocess.run(
                ["uv", "run", "--quiet", *flags, "--script", str(script), *args],
                cwd=cwd, capture_output=True, encoding="utf-8", env=env, timeout=timeout,
            )  # fmt: skip

        ran = run()
    tests/conftest.py
    tests/factory_helpers.py
    tests/train_driver.py
    tests/uv_run.py

### Call 4

Command:
    grep -lE 'uv_run|--script' tests/test_*.py | wc -l && grep -lE 'uv_run|--script' tests/test_*.py && echo --- && grep -nE 'subprocess\.(run|Popen|check_output|check_call|call)|^from subprocess|uv_script|import uv_run|from uv_run' tests/*.py | grep -v '"git"' | head -80
Exit: 0
Output:
    tests/test_retro.py:4502:        done = subprocess.run(
    tests/test_factory_agent.py:254:    """What `subprocess.run` returns, for `_claude()` read without a process."""
    tests/test_factory_agent.py:1205:    run = subprocess.run(
    tests/test_register_lands.py:37:    out = subprocess.run(
    tests/test_register_lands.py:425:    real = subprocess.run
    tests/test_evals.py:59:    subprocess.run(
    tests/test_evals.py:73:    checked = subprocess.run(
    tests/test_evals.py:88:    ran = subprocess.run(
    tests/test_evals.py:313:    ran = subprocess.run(
    tests/test_setup_lifecycle.py:51:    out = subprocess.run(
    tests/test_setup_lifecycle.py:666:    subprocess.run(
    tests/test_retro_hosts.py:64:    out = subprocess.run(
    tests/test_retro_hosts.py:259:    real = subprocess.run
    tests/test_retro_hosts.py:272:    real = subprocess.run
    tests/test_skills.py:1289:    for line in subprocess.run(
    tests/test_skills.py:1475:    tracked = subprocess.run(
    tests/test_groups.py:275:    status = subprocess.run(
    tests/test_sdlc.py:745:    out = subprocess.run(
    tests/test_sdlc.py:1727:    subprocess.run(out["undo"].split(), check=True, capture_output=True)
    tests/test_factory_seed.py:332:        done = subprocess.run(

### Call 5

Command:
    for f in $(grep -lE 'uv_run|--script' tests/test_*.py); do echo "=== $f"; grep -nE 'uv_run|--script|sys\.executable|_PY\b.*=|SCRIPT.*= ' $f | head -12; done
Exit: 0
Output:
    23:SCRIPTS = {"sdlc": "sdlc.py", "sdlc-factory": "factory.py"}
    441:    """The script declares its own dependencies, so every call goes through `uv run --script`,
    450:        assert f'uv run --quiet --script "${{CLAUDE_PLUGIN_ROOT}}"/scripts/{script}' in ln, ln
    451:    other = SCRIPTS["sdlc" if _plugin(skill) == "sdlc-factory" else "sdlc-factory"]
    879:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)',
    880:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro *)',
    881:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro-commit *)',
    882:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry *)',
    1005:    run = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py upstream'
    1066:    run = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status --all'
    1394:UPDATE_HOOK = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py update --hook'
    1637:    rule = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py gate *)'
    === tests/test_upstream.py
    110:    "Command": 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close 031',
    === tests/test_windows.py
    23:SDLC_PY = REPO / "scripts" / "sdlc.py"
    24:SCRIPTS = [
    198:        ["uv", "run", "--quiet", "--script", str(SDLC_PY), "status"],
    === tests/test_update.py
    26:from uv_run import uv_script  # noqa: E402

### Call 6

Command:
    mkdir -p /tmp/sdlc327 && cat > /tmp/sdlc327/measure.py <<'EOF'
    """Rule (e)'s count and a docstring-only factory.py change's selection, on the repo in cwd."""
    import importlib.util, subprocess, sys
    from pathlib import Path

    root = Path.cwd()
    spec = importlib.util.spec_from_file_location("rt", root / ".sdlc" / "round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    tests = {f"tests/{p.name}": p.read_text(encoding="utf-8") for p in sorted((root / "tests").glob("test_*.py"))}
    if hasattr(rt, "runs_script"):
        rule_e = sorted(t for t, text in tests.items() if rt.runs_script(root, text))
    else:
        rule_e = sorted(t for t, text in tests.items() if any(w in text for w in rt.RUNS_WHOLE))
    print("rule (e):", len(rule_e)); print("\n".join("  " + t for t in rule_e))
    path = root / "plugins/factory/scripts/factory.py"
    orig = path.read_text(encoding="utf-8")
    fork = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=root).stdout.strip()
    for label, old, new in [
        ("module docstring", '"""', '"""Docstring-only edit. '),
        ("a function docstring", '    """`uv run --script', '    """Docstring-only edit. `uv run --script'),
    ]:
        pass
    # A docstring inside one function: the first function docstring in the file.
    import ast
    tree = ast.parse(orig)
    fn = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and ast.get_docstring(n))
    line = fn.body[0].lineno
    lines = orig.splitlines(keepends=True)
    cases = {"module docstring": 1, f"docstring of {fn.name}()": line}
    try:
        for label, n in cases.items():
            edited = lines.copy()
            edited[n - 1] = edited[n - 1].replace('"""', '"""Docstring-only edit. ', 1)
            path.write_text("".join(edited), encoding="utf-8", newline="\n")
            picked = rt.select(root, ["plugins/factory/scripts/factory.py"], fork)
            print(f"{label}: {len(picked)} of {len(tests)}")
    finally:
        path.write_text(orig, encoding="utf-8", newline="\n")
    EOF
    cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && python3 /tmp/sdlc327/measure.py && git status --short
Exit: 0
Output:
      tests/test_defaults.py
      tests/test_evals.py
      tests/test_evidence_record.py
      tests/test_factory_gate.py
      tests/test_factory_seed.py
      tests/test_feature_map.py
      tests/test_hand_gate.py
      tests/test_metrics.py
      tests/test_modules.py
      tests/test_readiness.py
      tests/test_resolve.py
      tests/test_round_tests.py
      tests/test_skills.py
      tests/test_train.py
      tests/test_update.py
      tests/test_upstream.py
      tests/test_windows.py
    module docstring: 22 of 73
    docstring of _load_evidence(): 54 of 73
    ?? .sdlc/work/327-round-selector-runs-script/

### Call 7

Command:
    uv run --group dev pytest tests/test_round_tests.py -q -k "script_whole or starting_a_script" 2>&1 | tail -8
Exit: 0
Output:
    E         'tests/test_by_path.py'
    E         'tests/test_broken.py'
    E         'tests/test_fstring.py'

    tests/test_round_tests.py:301: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_round_tests.py::test_only_a_test_starting_a_script_follows_every_script
    1 failed, 1 passed, 28 deselected in 5.44s

### Call 8

Command:
    uv run --group dev pytest tests/test_round_tests.py -q 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..............................                                           [100%]
    30 passed in 2.47s

### Call 9

Command:
    sed -i '' 's/rt.runs_script(root, text)/rt.starts_script(text, rt.runners(root))/; s/hasattr(rt, "runs_script")/hasattr(rt, "starts_script")/' /tmp/sdlc327/measure.py && python3 /tmp/sdlc327/measure.py && git status --short
Exit: 0
Output:
    rule (e): 14
      tests/test_adoption.py
      tests/test_board.py
      tests/test_comment_health.py
      tests/test_evals.py
      tests/test_factory_gate.py
      tests/test_function_heat.py
      tests/test_hand_gate.py
      tests/test_land.py
      tests/test_nits.py
      tests/test_resolve.py
      tests/test_retro.py
      tests/test_train.py
      tests/test_update.py
      tests/test_windows.py
    module docstring: 19 of 73
    docstring of _load_evidence(): 51 of 73
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
    ?? .sdlc/work/327-round-selector-runs-script/

### Call 10

Command:
    grep -nE 'FACTORY_PY|^from|^import' tests/test_factory_seed.py | head; grep -n 'FACTORY_PY\|SDLC_PY\|SCRIPT\b' tests/factory_helpers.py | head -5; sed -n 185,210p tests/test_gate_queue.py; grep -nE '^(SCRIPT|FACTORY|ROOT)' tests/test_gate_queue.py tests/test_board.py tests/test_land.py tests/test_nits.py tests/test_retro.py
Exit: 0
Output:
            stdout=subprocess.PIPE, encoding="utf-8",
        )  # fmt: skip
        assert child.stdout.readline().strip() == "held 0"
        return child


    def _waiter(root: Path, change: str, level: str, dependents: int = 0) -> subprocess.Popen:
        return subprocess.Popen(
            [sys.executable, "-c", WAIT, str(FACTORY_PY), str(root), change, level, str(dependents),
             "0.3"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8",
        )  # fmt: skip


    def _kill(child: subprocess.Popen) -> None:
    tests/test_nits.py:13:ROOT = Path(__file__).resolve().parents[1]
    tests/test_land.py:25:ROOT = Path(__file__).resolve().parents[1]
    tests/test_board.py:27:ROOT = Path(__file__).resolve().parent.parent
    tests/test_retro.py:24:ROOT = Path(__file__).resolve().parents[1]
    tests/test_retro.py:4250:FACTORY = ("Sdlc-Mode: factory",)

### Call 11

Command:
    cat > /tmp/sdlc327/which.py <<'EOF'
    import ast, importlib.util, sys
    from pathlib import Path
    root = Path.cwd()
    spec = importlib.util.spec_from_file_location("rt", root / ".sdlc" / "round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    for f in sys.argv[1:]:
        tree = ast.parse(Path(f).read_text())
        a = rt._assigned(tree)
        for c in (n for n in ast.walk(tree) if isinstance(n, ast.Call)):
            if rt._starts(c, a):
                print(f, c.lineno)
                break
    EOF
    python3 /tmp/sdlc327/which.py tests/test_board.py tests/test_land.py tests/test_nits.py tests/test_retro.py tests/test_function_heat.py && sed -n 1864,1870p tests/test_board.py && sed -n 3405,3414p tests/test_land.py
Exit: 0
Output:
    tests/test_nits.py 79
    tests/test_retro.py 4502
    tests/test_function_heat.py 141
        monkeypatch.delenv("VIRTUAL_ENV", raising=False)
        repo = tmp_path / "repo"
        done = subprocess.run(
            ["sh", str(FIXTURE / "build.sh"), str(FIXTURE / "changes"), str(repo)],
            capture_output=True, encoding="utf-8", errors="replace",
        )  # fmt: skip
        assert done.returncode == 0, done.stdout + done.stderr
        `--continue`, from the command line and from the function alike."""
        root = _repo(tmp_path)
        tree = _ready(root, "lone", "lone's one")
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "001", False)
        assert code == 1 and "--onto" in out["refusals"][0] and "--continue" in out["refusals"][0]
        script = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
        for args in (["resolve", "001"], ["resolve", "001", "--onto", "main", "--continue"]):
            done = subprocess.run([sys.executable, str(script), *args], cwd=tree,
                                  capture_output=True, encoding="utf-8")  # fmt: skip
            assert done.returncode == 2, (args, done.stdout, done.stderr)

### Call 12

Command:
    sed -n 1650,1660p tests/test_board.py; sed -n 75,84p tests/test_nits.py; sed -n 4498,4506p tests/test_retro.py; sed -n 138,146p tests/test_function_heat.py
Exit: 0
Output:
            "assert got == said.removeprefix('none:').strip(), got\n"
            "print(time.monotonic() - start)\n"
        )
        try:
            done = subprocess.run(
                [sys.executable, "-c", child, str(ROOT / "scripts" / "sdlc.py")],
                capture_output=True, encoding="utf-8", timeout=60,
            )  # fmt: skip
        except subprocess.TimeoutExpired:
        _commit(repo, "on the side", ONE.replace("return 1", "return 9"))
        (repo / "mod.py").write_text("def other():\n    pass\n", encoding="utf-8", newline="\n")
        before = _git(repo, "status", "--porcelain")
        ran = subprocess.run(
            [sys.executable, str(SCRIPT), "mod.py"],
            cwd=repo, capture_output=True, encoding="utf-8",
        )  # fmt: skip
        assert ran.returncode == 0, ran.stderr
        names = {json.loads(line)["name"] for line in ran.stdout.splitlines()}

### Call 13

Command:
    grep -n '_assigned\|def _starts\|def runners\|def starts_script' .sdlc/round-tests.py
Exit: 0
Output:
    273:def _assigned(tree: ast.AST) -> dict[str, list[ast.expr]]:
    338:def _starts(node: ast.AST, assigned: dict) -> bool:
    361:def runners(root: Path) -> set[str]:
    373:        assigned = _assigned(tree)
    382:def starts_script(text: str, helpers: set[str]) -> bool:
    391:        or _starts(tree, _assigned(tree))

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/round-tests.py")
    t = p.read_text()
    old = t[t.index("def runners(root: Path) -> set[str]:"):t.index("def _names(text: str, needle: str)")]
    new = '''def runners(root: Path) -> tuple[set[str], dict]:
        """The tests' own helpers (`tests/*.py` that aren't a test), read for the test files: the
        top-level definitions that start a script as a process (`_starts()`), with each helper
        definition reading one, to a fixed point; and the names the helpers assign at module level,
        which a test importing one (`FACTORY_PY`) reads its argv through."""
        trees = []
        for path in sorted((root / "tests").glob("*.py")):
            text = path.read_text(encoding="utf-8", errors="replace")
            tree = None if path.name.startswith("test_") else _parse(text)
            if tree is not None:
                trees.append((text, tree))
        shared: dict[str, list[ast.expr]] = {}
        for _, tree in trees:
            for name, values in _assigned(tree).items():
                shared.setdefault(name, []).extend(values)
        starting, defs = set(), []
        for text, tree in trees:
            own = {**shared, **_assigned(tree)}
            starting |= {node.name for node in tree.body
                         if isinstance(node, SCOPES) and _starts(node, own)}  # fmt: skip
            defs += references(text)
        return _reach(defs, starting), shared


    def starts_script(text: str, helpers: tuple[set[str], dict]) -> bool:
        """Whether a test file's code starts a script as a process: it imports `uv_run`, a call in it
        starts one (`_starts()`, a name it doesn't assign read through the helpers'), or it reads a
        helper that does (`runners()`); True when it won't parse."""
        tree = _parse(text)
        if tree is None:
            return True
        names, shared = helpers
        return _imports_uv_run(tree) or _starts(tree, shared) or bool(code_names(text) & names)


    '''
    p.write_text(t.replace(old, new), newline="\n")
    EOF
    grep -n "for node in _own(scope)" .sdlc/round-tests.py
Exit: 0
Output:
    291:    for node in _own(scope):

### Call 15

Command:
    uv run --group dev pytest tests/test_round_tests.py -q 2>&1 | tail -4 && sed -i '' 's/rt.starts_script(text, rt.runners(root))/rt.starts_script(text, helpers)/; s/^if hasattr(rt, "starts_script"):/helpers = rt.runners(root) if hasattr(rt, "runners") else None\nif helpers is not None:/' /tmp/sdlc327/measure.py && python3 /tmp/sdlc327/measure.py
Exit: 0
Output:
    30 passed in 7.80s
    rule (e): 16
      tests/test_adoption.py
      tests/test_board.py
      tests/test_comment_health.py
      tests/test_evals.py
      tests/test_factory_agent.py
      tests/test_factory_gate.py
      tests/test_factory_seed.py
      tests/test_function_heat.py
      tests/test_gate_queue.py
      tests/test_hand_gate.py
      tests/test_land.py
      tests/test_resolve.py
      tests/test_retro.py
      tests/test_train.py
      tests/test_update.py
      tests/test_windows.py
    module docstring: 21 of 73
    docstring of _load_evidence(): 51 of 73

### Call 16

Command:
    cat > /tmp/sdlc327/which.py <<'EOF'
    import ast, importlib.util, sys
    from pathlib import Path
    root = Path.cwd()
    spec = importlib.util.spec_from_file_location("rt", root / ".sdlc" / "round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    names, shared = rt.runners(root)
    print("helper runners:", sorted(names))
    for f in sys.argv[1:]:
        tree = ast.parse(Path(f).read_text())
        for fn in ast.walk(tree):
            if isinstance(fn, ast.FunctionDef) and rt._starts(fn, {**shared, **rt._assigned(tree)}):
                print(f, fn.name, fn.lineno)
        print(f, "reads helpers:", rt.code_names(Path(f).read_text()) & names)
    EOF
    python3 /tmp/sdlc327/which.py tests/test_board.py tests/test_factory_agent.py
Exit: 0
Output:
    helper runners: ['uv_script']
    tests/test_board.py test_a_change_being_rebased_keeps_its_card 1646
    tests/test_board.py test_a_shipped_change_whose_landing_rebase_is_stopped_keeps_its_card 1675
    tests/test_board.py test_status_lists_a_change_closing_or_rebasing_under_landing 3406
    tests/test_board.py reads helpers: set()
    tests/test_factory_agent.py test_the_verifier_role_and_task_are_gone 1203
    tests/test_factory_agent.py reads helpers: set()

### Call 17

Command:
    sed -n 1203,1210p tests/test_factory_agent.py; grep -nE '^\s*(tree|repo|folder)\s*=' tests/test_board.py | head -5; grep -nE '^[A-Za-z_]+ *=.*(scripts|\.py)' tests/test_board.py tests/factory_helpers.py tests/conftest.py tests/train_driver.py | head
Exit: 0
Output:
    def test_the_verifier_role_and_task_are_gone(tmp_path, argv) -> None:
        """187 R12: the verifier is the arbiter, with no alias: argparse refuses the old names."""
        run = subprocess.run(
            [sys.executable, str(FACTORY_PY), "agent", "008", *argv],
            cwd=tmp_path, capture_output=True, encoding="utf-8",
        )  # fmt: skip
        assert run.returncode == 2, run.stdout + run.stderr
        assert "invalid choice" in run.stderr
    79:    folder = root / ".sdlc" / "work" / name
    199:    tree = root / ".claude" / "worktrees" / name
    201:    folder = _change(tree, name, tier, stage, name.split("-", 1)[1])
    223:    folder = _worktree(repo, "009-draft-share", 1, "plan", commit=["src/share.py"])
    262:    folder = _worktree(repo, name, 1, stage, commit=["src/pins.py"])
    tests/factory_helpers.py:26:factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    tests/factory_helpers.py:27:sdlc = _load("sdlc_for_factory", ROOT / "scripts" / "sdlc.py")
    tests/factory_helpers.py:336:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    tests/test_board.py:37:sdlc = _load("sdlc_board_under_test", ROOT / "scripts" / "sdlc.py")
    tests/test_board.py:38:factory = _load("factory_board_pins", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    tests/test_board.py:2989:GATE_WHY = "- ESCALATED: gate: tests/test_nothing_local.py fails on the behaviour record\n"

### Call 18

Command:
    uv run --group dev pytest tests/test_round_tests.py -q 2>&1 | tail -2 && python3 /tmp/sdlc327/measure.py
Exit: 0
Output:
    ..............................                                           [100%]
    30 passed in 2.40s
    rule (e): 15
      tests/test_adoption.py
      tests/test_comment_health.py
      tests/test_evals.py
      tests/test_factory_agent.py
      tests/test_factory_gate.py
      tests/test_factory_seed.py
      tests/test_function_heat.py
      tests/test_gate_queue.py
      tests/test_hand_gate.py
      tests/test_land.py
      tests/test_resolve.py
      tests/test_retro.py
      tests/test_train.py
      tests/test_update.py
      tests/test_windows.py
    module docstring: 20 of 73
    docstring of _load_evidence(): 51 of 73

### Call 19

Command:
    rm -rf /tmp/sdlc327/red && mkdir -p /tmp/sdlc327/red/tests /tmp/sdlc327/red/.sdlc && git show HEAD:.sdlc/round-tests.py > /tmp/sdlc327/red/.sdlc/round-tests.py && grep -v 'assert set(RUNNERS) <= picked' tests/test_round_tests.py > /tmp/sdlc327/red/tests/test_round_tests.py && cd /tmp/sdlc327/red && uv run --project <path-to-clone>/.claude/worktrees/327-round-selector-runs-script --group dev pytest -q -p no:cacheprovider tests/test_round_tests.py -k starting_a_script 2>&1 | grep -E 'assert not|passed|failed|test_[a-z_]+\.py' | tail -5
Exit: 0
Output:
    E       assert not ({'tests/test_docstring.py', 'tests/test_git_only.py', 'tests/test_loaded.py', 'tests/test_other_scope.py', 'tests/test_quiet_helper.py'} & {'tests/test_docstring.py', 'tests/test_from_uv.py', 'tests/test_imports_uv.py',
    E        +  where {'tests/test_docstring.py', 'tests/test_git_only.py', 'tests/test_loaded.py', 'tests/test_other_scope.py', 'tests/test_quiet_helper.py'} = set({'tests/test_docstring.py': '"""Runs nothing: the skills call `uv run --script
    tests/test_round_tests.py:317: AssertionError
    FAILED tests/test_round_tests.py::test_only_a_test_starting_a_script_follows_every_script
    1 failed, 29 deselected in 0.21s
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/327-round-selector-runs-script

### Call 20

Command:
    uv run --quiet --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --quiet --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
Exit: 1
Output:
        -         "def test_it():\n    subprocess.check_output([sys.executable, str(SCRIPT), \"go\"])\n"
    244 +         'def test_it():\n    subprocess.check_output([sys.executable, str(SCRIPT), "go"])\n'
    245 |     ),
    --------------------------------------------------------------------------------
    249 |     ),
        -     "tests/test_via_runner.py": (
        -         "import runners\n\n\ndef test_it():\n    runners.start_app()\n"
        -     ),
    250 +     "tests/test_via_runner.py": ("import runners\n\n\ndef test_it():\n    runners.start_app()\n"),
    251 |     "tests/test_helper_path.py": (
    --------------------------------------------------------------------------------
    280 |     ),
        -     "tests/test_quiet_helper.py": (
        -         "import runners\n\n\ndef test_it():\n    runners.list_tags()\n"
        -     ),
    281 +     "tests/test_quiet_helper.py": ("import runners\n\n\ndef test_it():\n    runners.list_tags()\n"),
    282 | }
        |

    1 file would be reformatted, 1 file already formatted

### Call 21

Command:
    uv run --quiet --group dev ruff format tests/test_round_tests.py && git diff --stat
Exit: 0
Output:
    1 file reformatted
     .sdlc/round-tests.py      | 165 ++++++++++++++++++++++++++++++++++++++++++++--
     tests/test_round_tests.py |  89 ++++++++++++++++++++++++-
     2 files changed, 249 insertions(+), 5 deletions(-)
    [This command modified 1 file you've previously read: tests/test_round_tests.py. Call Read before editing.]

### Call 22

Command:
    ls templates/ && cat templates/notes.md 2>/dev/null
Exit: 0
Output:
    changelog.md
    checks.md
    direction.md
    findings.md
    inbox.md
    intent.md
    issue.md
    notes.md
    plan.md
    retro.md
    spec.md
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 23

Command:
    git diff .sdlc/round-tests.py | head -230
Exit: 0
Output:
    +    tree = _parse(text)
    +    if tree is None:
    +        return True
    +    names, shared = helpers
    +    return _imports_uv_run(tree) or _starts(tree, shared) or bool(code_names(text) & names)
    +
    +
     def _names(text: str, needle: str) -> bool:
         return re.search(rf"(?<![\w-]){re.escape(needle)}(?![\w-])", text) is not None

    @@ -285,7 +441,8 @@ def select(root: Path, changed: list[str], fork: str) -> list[str]:
                 picked |= {t for t, text in tests.items()
                            if stem.name in text or _names(text, stem.stem)}  # fmt: skip
         if scripts:
    -        picked |= {t for t, text in tests.items() if any(w in text for w in RUNS_WHOLE)}
    +        helpers = runners(root)
    +        picked |= {t for t, text in tests.items() if starts_script(text, helpers)}
         if names:
             everything = callers(root, names)
             run = {c for d, c in commands(root).items() if d in everything}

### Call 24

Command:
    time (SDLC_CHANGED=scripts/sdlc.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py | wc -l)
Exit: 0
Output:
          20
    ( SDLC_CHANGED=scripts/sdlc.py SDLC_FORK=HEAD uv run --quiet --script  | wc -)  1.60s user 0.03s system 98% cpu 1.650 total

### Call 25

Command:
    uv run --group dev pytest -q tests/test_round_tests.py tests/test_windows.py tests/test_nothing_local.py tests/test_suite_shape.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 25%]
    ........................................................................ [ 51%]
    ........................................................................ [ 77%]
    ..............................................................           [100%]
    278 passed in 9.35s

### Call 26

Command:
    uv run --quiet --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --quiet --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 27

Command:
    python3 /tmp/sdlc327/measure.py
Exit: 0
Output:
    rule (e): 15
      tests/test_adoption.py
      tests/test_comment_health.py
      tests/test_evals.py
      tests/test_factory_agent.py
      tests/test_factory_gate.py
      tests/test_factory_seed.py
      tests/test_function_heat.py
      tests/test_gate_queue.py
      tests/test_hand_gate.py
      tests/test_land.py
      tests/test_resolve.py
      tests/test_retro.py
      tests/test_train.py
      tests/test_update.py
      tests/test_windows.py
    module docstring: 20 of 73
    docstring of _load_evidence(): 51 of 73

### Call 28

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
    ?? .sdlc/work/327-round-selector-runs-script/

