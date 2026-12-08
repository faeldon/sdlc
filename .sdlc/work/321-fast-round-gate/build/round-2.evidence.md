# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 677a4afe-f1f3-4941-b534-74d95f5160a0
Task: rework

### Call 1

Command:
    grep -n "def run_digest" -A22 plugins/factory/scripts/factory.py; grep -n "run_digest(" plugins/factory/scripts/*.py tests/*.py | head -20; grep -n "def command" -A5 scripts/sdlc.py plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    tests/test_factory.py:1287:    assert run == factory.run_digest(fields, "make check", ["docs/"])
    plugins/factory/scripts/factory.py:192:def command(name: str, about: str, *specs: tuple):
    plugins/factory/scripts/factory.py-193-    """Register the decorated adapter as command `name`, with its help line and its arguments in
    plugins/factory/scripts/factory.py-194-    the order its parser takes them. A name registered twice is refused as the script loads."""
    plugins/factory/scripts/factory.py-195-
    plugins/factory/scripts/factory.py-196-    def register(run):
    plugins/factory/scripts/factory.py-197-        if name in COMMANDS:
    scripts/sdlc.py:103:def command(name: str, about: str, *specs: tuple):
    scripts/sdlc.py-104-    """Register the decorated adapter as command `name`, with its help line and its arguments in
    scripts/sdlc.py-105-    the order its parser takes them. A name registered twice is refused as the script loads."""
    scripts/sdlc.py-106-
    scripts/sdlc.py-107-    def register(run):
    scripts/sdlc.py-108-        if name in COMMANDS:
    --
    scripts/sdlc.py:8742:    def command(rows: list[dict]) -> str:
    scripts/sdlc.py-8743-        return seed_command(rows, factory, ignored, drafts)
    scripts/sdlc.py-8744-
    scripts/sdlc.py-8745-    def nits_command(theme: str) -> str:
    scripts/sdlc.py-8746-        # Free words build can't take: intent's, unless nothing can open.
    scripts/sdlc.py-8747-        return SETUP_COMMAND if ignored else f"/sdlc:intent pay down the [{theme}] nits"

### Call 2

Command:
    grep -n "attrs = \|def select\|everything = callers\|def _graph_files\|def callers" -A6 .sdlc/round-tests.py | head -60
Exit: 0
Output:
    210-    defs = []
    211-    for path in _graph_files(root):
    212-        defs += references(path.read_text(encoding="utf-8", errors="replace"))
    213-    found = set(names)
    --
    242:def select(root: Path, changed: list[str], fork: str) -> list[str]:
    243-    """The test files to run for `changed` against `fork`, or `[WHOLE]`."""
    244-    kinds = {p: kind(p) for p in changed}
    245-    if "widen" in kinds.values():
    246-        return [WHOLE]
    247-    tests = {f"tests/{p.name}": p.read_text(encoding="utf-8", errors="replace")
    248-             for p in sorted((root / "tests").glob("test_*.py"))}  # fmt: skip
    --
    263:        everything = callers(root, names)
    264-        picked |= {
    265-            t for t, text in tests.items()
    266-            if set(WORD_RE.findall(text)) & names or code_names(text) & everything
    267-        }  # fmt: skip
    268-    for path in (p for p, k in kinds.items() if k == "text"):
    269-        pure = PurePosixPath(path)

### Call 3

Command:
    python3 - <<'EOF'
    p='.sdlc/round-tests.py'
    s=open(p).read()
    reps=[
    ('''        attrs = {n.attr for n in ast.walk(node) if isinstance(n, ast.Attribute)
                     and isinstance(n.value, ast.Name) and n.value.id in seen}  # fmt: skip
            out.append((own, seen | attrs))
        return out
    ''','''        attrs = {n.attr for n in ast.walk(node)
                     if isinstance(n, ast.Attribute) and _root_name(n) in seen}  # fmt: skip
            out.append((own, seen | attrs))
        return out


    def _root_name(node: ast.Attribute) -> str | None:
        """The bare name an attribute chain starts from (`sdlc` in `sdlc.factory_records.x`), or None
        when it starts from a call, a subscript or anything else."""
        value = node.value
        while isinstance(value, ast.Attribute):
            value = value.value
        return value.id if isinstance(value, ast.Name) else None


    def commands(root: Path) -> dict[str, str]:
        """Each definition decorated `@command("<name>", …)` across the scripts, as its command name:
        `main()` dispatches by the name from argv, never by naming the definition."""
        found = {}
        for path in _graph_files(root):
            tree = _parse(path.read_text(encoding="utf-8", errors="replace"))
            for node in tree.body if tree else []:
                for d in getattr(node, "decorator_list", []):
                    func = d.func if isinstance(d, ast.Call) else None
                    named = func.id if isinstance(func, ast.Name) else getattr(func, "attr", None)
                    first = d.args[0] if isinstance(d, ast.Call) and d.args else None
                    if named == "command" and isinstance(first, ast.Constant):
                        found[node.name] = str(first.value)
        return found
    '''),
    ('''        everything = callers(root, names)
            picked |= {
                t for t, text in tests.items()
                if set(WORD_RE.findall(text)) & names or code_names(text) & everything
            }  # fmt: skip''','''        everything = callers(root, names)
            run = {c for d, c in commands(root).items() if d in everything}
            quoted = {f'"{c}"' for c in run} | {f"'{c}'" for c in run}
            picked |= {
                t for t, text in tests.items()
                if set(WORD_RE.findall(text)) & names or code_names(text) & everything
                or any(q in text for q in quoted)
            }  # fmt: skip'''),
    ('''  attribute of one (`sdlc.<name>`, never a local that shares its name), is a caller, to a fixed
      point, and each test file reading a caller the same way, or asking for it as a fixture, runs.''','''  attribute in a chain rooted at one (`sdlc.<name>`, `sdlc.closing.<name>`, never a local that
      shares its name), is a caller, to a fixed point, and each test file reading a caller the same
      way, or asking for it as a fixture, runs. A caller registered as a command (`@command("<name>")`,
      which `main()` dispatches to from argv) also runs each test file holding its name quoted.'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a[:60]
        s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    export SDLC_FORK=$(git merge-base main HEAD); for c in scripts/retro.py scripts/factory_records.py plugins/factory/scripts/factory.py; do n=$(SDLC_CHANGED="$c" uv run --quiet --script .sdlc/round-tests.py | wc -l); echo "$c $n"; done
Exit: 0
Output:
    scripts/retro.py       32
    scripts/factory_records.py       66
    plugins/factory/scripts/factory.py       67

### Call 4

Command:
    cat > /tmp/dbg11_321.py <<'EOF'
    import importlib.util, re
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("rt", ".sdlc/round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    root = Path.cwd()
    tests = {f"tests/{p.name}": p.read_text() for p in sorted(Path("tests").glob("test_*.py"))}
    cmds = rt.commands(root)
    for names, want in (({"_inherit_lock"}, ["tests/test_cleanup.py", "tests/test_push.py"]),
                        ({"cmd_ship"}, ["tests/test_ship_rounds.py", "tests/test_ship_marker.py"]),
                        ({"pipeline_counts"}, [])):
        ev = rt.callers(root, names)
        run = {c for d, c in cmds.items() if d in ev}
        q = {f'"{c}"' for c in run} | {f"'{c}'" for c in run}
        got = {t for t, x in tests.items() if set(re.findall(r"\w+", x)) & names or rt.code_names(x) & ev or any(s in x for s in q)}
        print(names, [w in got for w in want], len(got), "_pipeline" in ev)
    EOF
    python3 /tmp/dbg11_321.py
Exit: 0
Output:
    {'_inherit_lock'} [True, True] 19 False
    {'cmd_ship'} [True, True] 28 False
    {'pipeline_counts'} [] 17 True

### Call 5

Command:
    python3 - <<'EOF'
    p='tests/test_round_tests.py'
    s=open(p).read()
    reps=[
    # A: second half of changed-function test
    ('''    _edit(repo, "LIMIT = 3", "LIMIT = 4")
        _edit(repo, "    return LIMIT + 1\\n", "    return LIMIT\\n")
        assert {"tests/test_helper.py", "tests/test_caller.py"} <= set(_picked(repo, "scripts/app.py"))
    ''','''    _git(repo, "checkout", "-q", "--", "scripts/app.py")
        _edit(repo, "LIMIT = 3", "LIMIT = 4")
        picked = _picked(repo, "scripts/app.py")
        assert {"tests/test_helper.py", "tests/test_caller.py"} <= set(picked), "a constant's readers"
        assert "tests/test_other.py" not in picked


    def _commit(repo: Path, files: dict[str, str]) -> None:
        for rel, text in files.items():
            _write(repo, rel, text)
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "-m", "more")


    def test_a_caller_through_a_chain_is_found_to_a_fixed_point(repo) -> None:
        """R11b: a caller reaching the changed function through a binding (`pkg.app.helper`) is a
        caller, and a caller of that caller defined above it is found on a later pass."""
        outer = (
            "import pkg\\n\\n\\ndef outermost():\\n    return middle()\\n\\n\\n"
            "def middle():\\n    return pkg.app.helper()\\n"
        )
        _commit(repo, {"scripts/outer.py": outer,
                       "tests/test_outermost.py": "def test_it():\\n    assert outermost\\n"})  # fmt: skip
        _edit(repo, "    return LIMIT\\n", "    return LIMIT + 1\\n")
        assert "tests/test_outermost.py" in _picked(repo, "scripts/app.py")


    def test_a_command_run_through_main_is_found_by_its_name(repo) -> None:
        """R11b: `main()` dispatches by argv, so a caller registered `@command("<name>")` runs the
        tests holding its name quoted, which reach it only through `main()`."""
        cli = (
            "import app\\n\\n\\ndef command(name):\\n    return lambda f: f\\n\\n\\n"
            '@command("tidy")\\ndef cli_tidy(args):\\n    return app.helper()\\n'
        )
        _commit(repo, {"scripts/cli.py": cli,
                       "tests/test_cli.py": 'def test_it():\\n    main(["tidy"])\\n'})  # fmt: skip
        _edit(repo, "    return LIMIT\\n", "    return LIMIT + 1\\n")
        assert "tests/test_cli.py" in _picked(repo, "scripts/app.py")


    def test_a_test_reaching_a_change_through_its_helpers_runs(repo) -> None:
        """R11b: the tests' own helpers are in the name graph, so a test calling only a helper that
        calls the changed function runs."""
        _commit(repo, {
            "tests/helpers.py": "import app\\n\\n\\ndef run_it():\\n    return app.caller()\\n",
            "tests/test_via_helper.py": "from helpers import run_it\\n\\n\\ndef test_it():\\n    run_it()\\n",
        })  # fmt: skip
        _edit(repo, "    return LIMIT\\n", "    return LIMIT + 1\\n")
        assert "tests/test_via_helper.py" in _picked(repo, "scripts/app.py")
    '''),
    # E: uv_run marker
    ('''    _edit(repo, "    return os.sep\\n", "    return os.linesep\\n")
        assert "tests/test_whole.py" in _picked(repo, "scripts/app.py")
    ''','''    _commit(repo, {"tests/test_uv.py": "from uv_run import uv_script\\n"})
        _edit(repo, "    return os.sep\\n", "    return os.linesep\\n")
        picked = _picked(repo, "scripts/app.py")
        assert "tests/test_whole.py" in picked and "tests/test_uv.py" in picked
    '''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a[:60]
        s=s.replace(a,b)

    # F, G: after untracked test
    a='''# ---------------------------------------------------------------- round-check.sh (R10)'''
    b='''def test_a_script_that_wont_parse_runs_the_tests_naming_it(repo) -> None:
        """Design, widening on doubt: a changed script that won't parse is a module-level change."""
        _edit(repo, "def other():", "def other(:")
        assert "tests/test_by_file.py" in _picked(repo, "scripts/app.py")


    def test_main_prints_the_selection_one_a_line(repo, capsys, monkeypatch) -> None:
        """R11: `main()` reads both values and prints the files, sorted, one a line; no changed path
        at all prints the always-run set, never `tests/`; a selector that raises prints `tests/`."""
        monkeypatch.chdir(repo)
        monkeypatch.setenv("SDLC_FORK", _git(repo, "merge-base", "main", "HEAD"))
        _write(repo, "docs/guide.md", "# Guide, again\\n")
        _write(repo, "tests/test_other.py", "def test_it():\\n    assert other is not None\\n")
        monkeypatch.setenv("SDLC_CHANGED", "tests/test_other.py\\ndocs/guide.md")
        assert rounds.main() == 0
        assert capsys.readouterr().out == (
            "tests/test_guide.py\\ntests/test_other.py\\ntests/test_skills.py\\n"
        )
        monkeypatch.setenv("SDLC_CHANGED", "")
        assert rounds.main() == 0 and capsys.readouterr().out == "tests/test_skills.py\\n"

        def broken(*_):
            raise ValueError("no reading")

        monkeypatch.setattr(rounds, "select", broken)
        monkeypatch.setenv("SDLC_CHANGED", "docs/guide.md")
        assert rounds.main() == 0 and capsys.readouterr().out == "tests/\\n"


    # ---------------------------------------------------------------- round-check.sh (R10)'''
    assert s.count(a)==1
    s=s.replace(a,b)

    # H: LOGGER and script tests
    reps=[
    ('''  *round-tests.py*) printf '%s\\\\n' tests/test_a.py tests/test_b.py ;;
    esac
    exit "${FAKE_EXIT:-0}"
    """''','''  *round-tests.py*) printf '%s\\\\n' tests/test_a.py tests/test_b.py ;;
    esac
    # Fails, with FAKE_EXIT, only on a call whose argv holds FAIL_ON (set empty, every call).
    case "$*" in
      *"${FAIL_ON-<none>}"*) exit "${FAKE_EXIT:-1}" ;;
    esac
    exit 0
    """'''),
    ('''    assert _run(here, {**env, "SDLC_CHANGED": "a.py", "FAKE_EXIT": "3"}) == (3, ["check.sh "])''',
    '''    failing = {**env, "SDLC_CHANGED": "a.py", "FAIL_ON": "", "FAKE_EXIT": "3"}
        assert _run(here, failing) == (3, ["check.sh "])'''),
    ('''    code, log = _run(here, {**env, "SDLC_CHANGED": "README.md", "FAKE_EXIT": "5"})
        assert code == 5 and log == ["uv run --quiet --script .sdlc/round-tests.py"], log
    ''','''    code, log = _run(here, {**env, "SDLC_CHANGED": "README.md", "FAIL_ON": "round-tests",
                                "FAKE_EXIT": "5"})  # fmt: skip
        assert code == 5 and log == ["uv run --quiet --script .sdlc/round-tests.py"], log


    def test_round_check_has_no_tolerance_for_pytests_exit_5(tmp_path) -> None:
        """R10: pytest's exit 5 (nothing collected) is the script's exit, and the validates never
        run after it."""
        here, env = _scratch(tmp_path)
        env = {**env, "SDLC_CHANGED": "README.md", "SDLC_FORK": "abc", "FAIL_ON": "pytest",
               "FAKE_EXIT": "5"}  # fmt: skip
        code, log = _run(here, env)
        assert code == 5 and log[-1].startswith("uv run --quiet --group dev pytest "), log
        assert not [line for line in log if line.startswith("claude ")], log


    def test_round_check_with_no_changed_path_runs_the_always_set_and_validates(tmp_path) -> None:
        """Design, edge cases: `SDLC_CHANGED` set but empty is a round with nothing changed: the
        selector, pytest and both validates run, with no ruff and no `check.sh`."""
        here, env = _scratch(tmp_path)
        code, log = _run(here, {**env, "SDLC_CHANGED": "", "SDLC_FORK": "abc", "SDLC_CPUS": "2"})
        assert code == 0 and log == [
            "uv run --quiet --script .sdlc/round-tests.py",
            "uv run --quiet --group dev pytest -q -n 2 tests/test_a.py tests/test_b.py",
            "claude plugin validate --strict .",
            "claude plugin validate --strict plugins/factory",
        ], log
    '''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a[:60]
        s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev ruff format tests/test_round_tests.py .sdlc/round-tests.py && uv run --group dev ruff check tests/test_round_tests.py .sdlc/round-tests.py && uv run --group dev pytest -q tests/test_round_tests.py 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 1
Output:
    148 |     )
    149 |     _commit(repo, {"scripts/outer.py": outer,
    150 |                    "tests/test_outermost.py": "def test_it():\n    assert outermost\n"})  # fmt: skip
        |                                                                                                     ^
    151 |     _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
    152 |     assert "tests/test_outermost.py" in _picked(repo, "scripts/app.py")
        |

    E501 Line too long (101 > 100)
       --> tests/test_round_tests.py:173:101
        |
    171 |     _commit(repo, {
    172 |         "tests/helpers.py": "import app\n\n\ndef run_it():\n    return app.caller()\n",
    173 |         "tests/test_via_helper.py": "from helpers import run_it\n\n\ndef test_it():\n    run_it()\n",
        |                                                                                                     ^
    174 |     })  # fmt: skip
    175 |     _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
        |

    Found 2 errors.

### Call 6

Command:
    python3 - <<'EOF'
    p='tests/test_round_tests.py'
    s=open(p).read()
    reps=[('''    _commit(repo, {"scripts/outer.py": outer,
                       "tests/test_outermost.py": "def test_it():\\n    assert outermost\\n"})  # fmt: skip''','''    test = "def test_it():\\n    assert outermost\\n"
        _commit(repo, {"scripts/outer.py": outer, "tests/test_outermost.py": test})'''),
    ('''        "tests/test_via_helper.py": "from helpers import run_it\\n\\n\\ndef test_it():\\n    run_it()\\n",''','''        "tests/test_via_helper.py": (
                "from helpers import run_it\\n\\n\\ndef test_it():\\n    run_it()\\n"
            ),''')]
    for a,b in reps:
        assert s.count(a)==1,a[:60]
        s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev ruff format tests/test_round_tests.py && uv run --group dev ruff check tests/test_round_tests.py .sdlc/round-tests.py && uv run --group dev pytest -q tests/test_round_tests.py 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    29 passed in 2.46s
    [This command modified 1 file you've previously read: tests/test_round_tests.py. Call Read before editing.]

### Call 7

Command:
    cat > /tmp/mut_321.py <<'EOF'
    import shutil, subprocess, sys
    M = [
     (".sdlc/round-tests.py", "and _root_name(n) in seen}", "and isinstance(n.value, ast.Name) and n.value.id in seen}", "test_a_caller_through_a_chain_is_found_to_a_fixed_point"),
     (".sdlc/round-tests.py", "                grew = True\n    return found", "                grew = False\n    return found", "test_a_caller_through_a_chain_is_found_to_a_fixed_point"),
     (".sdlc/round-tests.py", "            or any(q in text for q in quoted)\n", "", "test_a_command_run_through_main_is_found_by_its_name"),
     (".sdlc/round-tests.py", 'found += [p for p in (root / "tests").glob("*.py") if not p.name.startswith("test_")]', "pass", "test_a_test_reaching_a_change_through_its_helpers_runs"),
     (".sdlc/round-tests.py", 'RUNS_WHOLE = ("uv_run", "--script")', 'RUNS_WHOLE = ("--script",)', "test_a_test_that_runs_a_script_whole_follows_every_script"),
     (".sdlc/round-tests.py", '    print("\\n".join(picked))', '    print(WHOLE)', "test_main_prints_the_selection_one_a_line"),
     (".sdlc/round-tests.py", "        return set(), bool(numbers)", "        return set(), False", "test_a_script_that_wont_parse_runs_the_tests_naming_it"),
     ("round-check.sh", '"${tests[@]}"\n', '"${tests[@]}" || true\n', "test_round_check_has_no_tolerance_for_pytests_exit_5"),
     ("round-check.sh", "${SDLC_CHANGED+set}", "${SDLC_CHANGED:-}", "test_round_check_with_no_changed_path_runs_the_always_set_and_validates"),
     ("tests/test_round_tests.py", '    _git(repo, "checkout", "-q", "--", "scripts/app.py")\n', "", None),
    ]
    for path, a, b, test in M:
        if test is None: continue
        src = open(path).read(); assert src.count(a) == 1, (path, a)
        shutil.copy(path, "/tmp/mut-bak")
        open(path, "w").write(src.replace(a, b))
        try:
            r = subprocess.run(["uv", "run", "--quiet", "--group", "dev", "pytest", "-q", f"tests/test_round_tests.py::{test}"], capture_output=True, text=True)
            print(test, "FAILS" if r.returncode else "PASSES (bad)")
        finally:
            shutil.copy("/tmp/mut-bak", path)
    EOF
    python3 /tmp/mut_321.py; git diff --stat -- round-check.sh .sdlc/round-tests.py | tail -1; ls -l round-check.sh
Exit: 0
Output:
    test_a_caller_through_a_chain_is_found_to_a_fixed_point FAILS
    test_a_caller_through_a_chain_is_found_to_a_fixed_point FAILS
    test_a_command_run_through_main_is_found_by_its_name FAILS
    test_a_test_reaching_a_change_through_its_helpers_runs FAILS
    test_a_test_that_runs_a_script_whole_follows_every_script FAILS
    test_main_prints_the_selection_one_a_line FAILS
    test_a_script_that_wont_parse_runs_the_tests_naming_it FAILS
    test_round_check_has_no_tolerance_for_pytests_exit_5 FAILS
    test_round_check_with_no_changed_path_runs_the_always_set_and_validates FAILS
    -rwxr-xr-x@ 1 <term>  staff  1403  8 Dec 14:07 round-check.sh

### Call 8

Command:
    sed -n 330,356p tests/test_factory.py; sed -n 1596,1604p plugins/factory/scripts/factory.py; for n in 2405 2508 6141 9730; do sed -n "${n},$((n+6))p" plugins/factory/scripts/factory.py; echo ---; done; grep -rn "run_digest\|RUN_KEYS" scripts/*.py | head
Exit: 0
Output:
                out["question"], out["hold"] = held_question(
                    out["question"], out["waits_on"], folder.name, seed=False, run=run
                )
    ---
            out["refusals"].append("no base branch: set [git] base in .sdlc/config.toml")
        if out["refusals"]:
            return emit(out, 1)
        if run and run != run_digest(_run_fields(root, tier), _base_check(root, base),
                                     _sensitive(root, base)):  # fmt: skip
            out["refusals"].append(f"the run changed since it was shown: run start {ident} again")
            return emit(out, 1)
    ---
        out["waits_on"] = waits
        out["warnings"] += warned
        if out["waits_on"]:
            run = run_digest(_run_fields(main, tier), check, _sensitive(main, base))
            out["question"], out["hold"] = held_question(
                out["question"], out["waits_on"], f"NNN-{out['slug']}", seed=True,
                spec_on_release=hold_only, run=run,
    ---

### Call 9

Command:
    python3 - <<'EOF'
    p='tests/test_factory.py'
    s=open(p).read()
    a='''def test_nothing_waiting_leaves_the_question_as_it_was(tmp_path, capsys, monkeypatch) -> None:'''
    b='''@pytest.mark.portable
    def test_the_run_digest_covers_the_round_check_when_set() -> None:
        """321: a build round's gate command is part of the run a yes approves, so a changed
        `round_check` changes the digest; unset, the digest is what it was before the key."""
        check, sensitive = "./check.sh", ["scripts/"]
        before = factory.run_digest(RUN_FIELDS, check, sensitive)
        assert factory.run_digest(RUN_FIELDS, check, sensitive, None) == before
        fast = factory.run_digest(RUN_FIELDS, check, sensitive, "./round-check.sh")
        assert fast != before
        assert factory.run_digest(RUN_FIELDS, check, sensitive, "make quick") not in (fast, before)


    def test_nothing_waiting_leaves_the_question_as_it_was(tmp_path, capsys, monkeypatch) -> None:'''
    assert s.count(a)==1
    open(p,'w',newline='\n').write(s.replace(a,b,1))
    EOF
    uv run --group dev pytest -q tests/test_factory.py::test_the_run_digest_covers_the_round_check_when_set 2>&1 | tail -1
Exit: 0
Output:
    1 failed in 0.12s

### Call 10

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    reps=[
    ('''def run_digest(start: dict, check: str | None, sensitive: list[str]) -> str:
        """The SHA-256 of the run a yes approves (303 R2): a canonical JSON, keys sorted, of
        `start`'s `RUN_KEYS`, the gate `check` and the `sensitive` list. Any other field of `start`
        (the change, its head) changes nothing."""
        row = {k: start.get(k) for k in RUN_KEYS} | {"check": check, "sensitive": list(sensitive)}''',
    '''def run_digest(
        start: dict, check: str | None, sensitive: list[str], round_check: str | None = None
    ) -> str:
        """The SHA-256 of the run a yes approves (303 R2): a canonical JSON, keys sorted, of
        `start`'s `RUN_KEYS`, the gate `check` and the `sensitive` list, and the build rounds' gate
        `round_check` when the base branch sets one (321), so a digest from before the key still
        reads. Any other field of `start` (the change, its head) changes nothing."""
        row = {k: start.get(k) for k in RUN_KEYS} | {"check": check, "sensitive": list(sensitive)}
        if round_check is not None:
            row["round_check"] = round_check'''),
    ('''    if base is None or run_digest(_run_fields(root, tier), _base_check(root, base),
                                      _sensitive(root, base)) != record["run"]:  # fmt: skip''',
    '''    if base is None or run_digest(_run_fields(root, tier), _base_check(root, base),
                                      _sensitive(root, base),
                                      _base_command(root, base, "round_check")) != record["run"]:  # fmt: skip'''),
    ('''            run = run_digest(_run_fields(root, tier), check, _sensitive(root, base))''',
    '''            run = run_digest(_run_fields(root, tier), check, _sensitive(root, base),
                                 _base_command(root, base, "round_check"))  # fmt: skip'''),
    ('''    if run and run != run_digest(_run_fields(root, tier), _base_check(root, base),
                                     _sensitive(root, base)):  # fmt: skip''',
    '''    if run and run != run_digest(_run_fields(root, tier), _base_check(root, base),
                                     _sensitive(root, base),
                                     _base_command(root, base, "round_check")):  # fmt: skip'''),
    ('''        run = run_digest(_run_fields(main, tier), check, _sensitive(main, base))''',
    '''        run = run_digest(_run_fields(main, tier), check, _sensitive(main, base),
                             _base_command(main, base, "round_check"))  # fmt: skip'''),
    ('''# the base branch's `[commands] check` and `[review] sensitive`, `run_digest()` hashes them.''',
    '''# the base branch's `[commands] check` (and `round_check`, when set) and `[review] sensitive`,
    # `run_digest()` hashes them.'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a[:70]
        s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/factory.py; uv run --group dev ruff format --check plugins/factory/scripts/factory.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (106 > 100)
        --> plugins/factory/scripts/factory.py:2416:101
         |
    2414 |     if base is None or run_digest(_run_fields(root, tier), _base_check(root, base),
    2415 |                                   _sensitive(root, base),
    2416 |                                   _base_command(root, base, "round_check")) != record["run"]:  # fmt: skip
         |                                                                                                     ^^^^^^
    2417 |         why.append(
    2418 |             "the run the yes approved is not the run that would start now: the base branch's "
         |

    Found 1 error.
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 11

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a='''    if base is None or run_digest(_run_fields(root, tier), _base_check(root, base),
                                      _sensitive(root, base),
                                      _base_command(root, base, "round_check")) != record["run"]:  # fmt: skip'''
    b='''    fast = _base_command(root, base, "round_check") if base else None
        if base is None or run_digest(_run_fields(root, tier), _base_check(root, base),
                                      _sensitive(root, base), fast) != record["run"]:  # fmt: skip'''
    assert s.count(a)==1
    open(p,'w',newline='\n').write(s.replace(a,b))
    EOF
    uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py && sed -n 6146,6156p plugins/factory/scripts/factory.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted
        if not ids:
            out["refusals"].append("--on names no change to wait on")
        elif base is None:
            out["refusals"].append("no base branch: set [git] base in .sdlc/config.toml")
        if out["refusals"]:
            return emit(out, 1)
        if run and run != run_digest(_run_fields(root, tier), _base_check(root, base),
                                     _sensitive(root, base),
                                     _base_command(root, base, "round_check")):  # fmt: skip
            out["refusals"].append(f"the run changed since it was shown: run start {ident} again")
            return emit(out, 1)
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 12

Command:
    grep -n '_base_command(root, base, "round_check"))  # fmt: skip\|_base_command(main, base, "round_check"))' plugins/factory/scripts/factory.py; sed -n 2490,2500p plugins/factory/scripts/factory.py; sed -n 9720,9732p plugins/factory/scripts/factory.py
Exit: 0
Output:
                f"{purpose} starts from {allowed}; {folder.name} is tier {tier} at stage: {stage}"
            )
            if purpose == "spec" and tier == 1:
                out["refusals"].append("a Tier 1 change has no spec: its intent's Approach is the spec")
        # Each gate's question, worded by the script. The build gate's gate and depth clauses are the
        # base branch's, so with none it refuses rather than say there is no gate.
        if purpose == "spec" and not out["refusals"]:
        if hold_only and not refusals and not any("depends_on" in w["why"].split("; ") for w in waits):
            refusals.append(no_spec)
        out["hold_only"] = hold_only
        if refusals:
            return emit(out, 1)
        out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
        out["models_at"] = {
            level: {role: model_for(role, cfg, tier, level) for role in ROLES}
            for level in ("light", "full")
        }
        base = out["base"]
        check = _base_check(main, base)
        serving = serving_clause(meta.get("serves") or "", _outcome_names(config, open_ids))

### Call 13

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py 2>&1 | tail -2
Exit: 0
Output:
    ....................................................................     [100%]
    140 passed in 23.75s

### Call 14

Command:
    sed -n 268,278p docs/REFERENCE.md; grep -n "gate_fail" docs/REFERENCE.md | head -3; cd plugins/factory/agents && sed -n 58,64p builder.md; sed -n 183,188p builder.md; for f in reviewer-code.md arbiter.md reviewer-behaviour.md reviewer-docs.md reviewer-security.md reviewer-test.md reviewer-ui.md reviewer-ux.md; do echo "== $f"; grep -n "\[commands\] check" $f; done
Exit: 0
Output:
    branch's `[commands] check`, and records each attempt in
    `.sdlc/work/NNN-slug/build/round-N.gate.md`. That file is the gate's record; your own run of it is a
    check along the way. When it is red, the supervisor resumes you naming that file: fix what its
    output shows, in the change's code (never the gate's own config), and report as you would any round.
    == reviewer-code.md
    35:The repo's gate, the base branch's `[commands] check`, is the script's, not yours: `factory.py`
    == arbiter.md
    29:The repo's gate, the base branch's `[commands] check`, is the script's, not yours: `factory.py`
    == reviewer-behaviour.md
    23:The repo's gate, the base branch's `[commands] check`, is the script's, not yours: `factory.py`
    == reviewer-docs.md
    28:The repo's gate, the base branch's `[commands] check`, is the script's, not yours: `factory.py`
    == reviewer-security.md
    27:The repo's gate, the base branch's `[commands] check`, is the script's, not yours: `factory.py`
    == reviewer-test.md
    26:The repo's gate, the base branch's `[commands] check`, is the script's, not yours: `factory.py`
    == reviewer-ui.md
    28:The repo's gate, the base branch's `[commands] check`, is the script's, not yours: `factory.py`
    == reviewer-ux.md
    26:The repo's gate, the base branch's `[commands] check`, is the script's, not yours: `factory.py`

### Call 15

Command:
    for f in reviewer-code.md arbiter.md reviewer-behaviour.md; do echo "== $f"; n=$(grep -n "\[commands\] check" $f | cut -d: -f1); sed -n "${n},$((n+5))p" $f; done; sed -n 1966,1972p ../../../docs/REFERENCE.md; grep -rn "agents/\*\.md\|reviewer-code.md\|_RE.*paragraph\|same paragraph" ../../../tests/*.py | head -5
Exit: 0
Output:
    == reviewer-behaviour.md
    The repo's gate, the base branch's `[commands] check`, is the script's, not yours: `factory.py`
    ran it on this build before any reviewer, and its record is
    `.sdlc/work/NNN-slug/build/round-N.gate.md`, green or no review would have started. Read it; never
    run the gate again yourself.

    The gate's record is the whole suite's result for this round, so never run the whole suite
    reviewer: its `CHANGES` verdicts, its requests and, from a run with an arbiter, how many of them
    the arbiter `dropped`; a run from before that has no `dropped`, read as unknown; and
    `gate_fail`, the red attempts of the factory's script gate, which runs `[commands] check` from the
    base branch's `.sdlc/config.toml` on each build before its review and on every change a landing
    gates, absent for a run with no gate
    file and read as unknown). The spec edits are read from the session transcripts, so a spec that a
    factory agent or a landing fixed counts none there; `Sdlc-Spec` measures that from git. Exploration
    ../../../tests/test_archive.py:645:        (["plugins/factory/agents/reviewer-code.md"], {"agents": ["sdlc-factory:reviewer-code"]}),
    ../../../tests/test_factory_docs.py:273:    agent = (ROOT / "plugins" / "factory" / "agents" / "reviewer-code.md").read_text("utf-8")
    ../../../tests/test_factory_docs.py:314:    """R12.6: each `agents/*.md` as `sdlc:<stem>`."""
    ../../../tests/test_factory_decisions.py:1926:        "agents/reviewer-code.md": ["version mismatch", "`- CHANGE:`"],
    ../../../tests/test_feature_map.py:197:    "agents/*.md",

### Call 16

Command:
    cd <path-to-clone>/.claude/worktrees/321-fast-round-gate && python3 - <<'EOF'
    import glob
    a = "The repo's gate, the base branch's `[commands] check`, is the script's, not yours: `factory.py`\n"
    b = ("The repo's gate is the script's, not yours. It is the base branch's `[commands] check`, or on a\n"
         "build round its `[commands] round_check` when it sets one, a narrower check whose attempt is\n"
         "marked `Scope: round` (a landing round always runs `check`). `factory.py`\n")
    for f in ["reviewer-code","arbiter","reviewer-behaviour","reviewer-docs","reviewer-security","reviewer-test","reviewer-ui","reviewer-ux"]:
        p=f"plugins/factory/agents/{f}.md"; s=open(p).read(); assert s.count(a)==1,p
        open(p,'w',newline='\n').write(s.replace(a,b))
    EOF
    grep -n "whole suite" plugins/factory/agents/*.md
Exit: 0
Output:
    plugins/factory/agents/reviewer-behaviour.md:30:The gate's record is the whole suite's result for this round, so never run the whole suite
    plugins/factory/agents/resolver.md:45:  whole suite at the train's tip; for a full run, the `check` command your prompt names, which
    plugins/factory/agents/reviewer-test.md:34:The gate's record is the whole suite's result for this round, so never run the whole suite
    plugins/factory/agents/reviewer-docs.md:33:run the gate yourself, the whole suite, `factory.py check`, or anything that writes; a command
    plugins/factory/agents/reviewer-code.md:43:The gate's record is the whole suite's result for this round, so never run the whole suite
    plugins/factory/agents/builder.md:60:The script's gate runs the whole suite on your build before any reviewer reads it (*A red gate*),

### Call 17

Command:
    for f in reviewer-behaviour reviewer-test reviewer-code; do sed -n "/The gate's record is the whole suite/,/^$/p" plugins/factory/agents/$f.md; echo ==; done
Exit: 0
Output:
    The gate's record is the whole suite's result for this round, so never run the whole suite
    another way: not the gate's command, not the test runner with no test named, not `factory.py
    check`; run only the named tests a finding rests on, beside the end-to-end path below. The gate
    record is the suite's result for this round, and the script already holds it: where your evidence
    rests on the suite, name that record in prose. A file you read with the Read tool is no command:
    name it in prose, never as a `$ ` line.

    ==
    The gate's record is the whole suite's result for this round, so never run the whole suite
    another way: not the gate's command, not the test runner with no test named, not `factory.py
    check`; run only the named tests a finding rests on.

    ==
    The gate's record is the whole suite's result for this round, so never run the whole suite
    another way: not the gate's command, not the test runner with no test named, not `factory.py
    check`; run only the named tests a finding rests on.

    ==

### Call 18

Command:
    python3 - <<'EOF'
    a = ("The gate's record is the whole suite's result for this round, so never run the whole suite\n"
         "another way: not the gate's command,")
    b = ("The gate's record is the suite's result for this round (with `Scope: round`, the tests the round\n"
         "check picked; the landing's gate runs the whole suite), so never run the whole suite another way:\n"
         "not the gate's command,")
    for f in ["reviewer-behaviour","reviewer-test","reviewer-code"]:
        p=f"plugins/factory/agents/{f}.md"; s=open(p).read(); assert s.count(a)==1,p
        open(p,'w',newline='\n').write(s.replace(a,b))
    p="plugins/factory/agents/builder.md"; s=open(p).read()
    reps=[("""The script's gate runs the whole suite on your build before any reviewer reads it (*A red gate*),
    so a whole-suite run only for your report repeats it,""","""The script's gate runs on your build before any reviewer reads it (*A red gate*): the base branch's
    `[commands] check`, the whole suite, or its `[commands] round_check` when it sets one, a narrower
    check of what the round changed; the landing's gate always runs the full `check`. Either way a
    whole-suite run only for your report repeats or outruns what the gate is for,"""),
    ("""Before any reviewer reads your build, `factory.py` runs the repo's gate on it itself, the base
    branch's `[commands] check`, and records each attempt in""","""Before any reviewer reads your build, `factory.py` runs the repo's gate on it itself, the base
    branch's `[commands] check` (or its `[commands] round_check` when set, the attempt marked
    `Scope: round`), and records each attempt in""")]
    for a,b in reps:
        assert s.count(a)==1,a[:50]; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    p="docs/REFERENCE.md"; s=open(p).read()
    reps=[("""The host's check and build as the factory runs them (the gate's `[commands] check`, `factory.py
    check`, a landing's `[commands] build`),""","""The host's check and build as the factory runs them (the gate's `[commands] check`, or
    `round_check` in a build round, `factory.py check`, a landing's `[commands] build`),"""),
    ("""`gate_fail`, the red attempts of the factory's script gate, which runs `[commands] check` from the
    base branch's `.sdlc/config.toml` on each build before its review and on every change a landing
    gates,""","""`gate_fail`, the red attempts of the factory's script gate, which runs `[commands] check` (on a
    build round, `round_check` when set) from the base branch's `.sdlc/config.toml` on each build
    before its review, and `check` on every change a landing gates,""")]
    for a,b in reps:
        assert s.count(a)==1,a[:50]; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    sed -n 58,66p plugins/factory/agents/builder.md; git diff -U0 docs/REFERENCE.md plugins/factory/agents | grep "^+" | awk 'length > 101'
Exit: 0
Output:
       suite.

    The script's gate runs on your build before any reviewer reads it (*A red gate*): the base branch's
    `[commands] check`, the whole suite, or its `[commands] round_check` when it sets one, a narrower
    check of what the round changed; the landing's gate always runs the full `check`. Either way a
    whole-suite run only for your report repeats or outruns what the gate is for, and on a machine running several builds at
    once it slows every gate. When you do want a full run (a change that reaches across the repo, a
    lint the slice's tests don't cover), use the `check` command your prompt names: it runs the repo's
    gate in one of the gate slots, waiting its turn. Run it in the foreground with the Bash tool's
    +`round_check` in a build round, `factory.py check`, a landing's `[commands] build`), every agent session it starts, and the hand gate's check
    +whole-suite run only for your report repeats or outruns what the gate is for, and on a machine running several builds at

### Call 19

Command:
    python3 - <<'EOF'
    for p,a,b in [
    ("plugins/factory/agents/builder.md","""check of what the round changed; the landing's gate always runs the full `check`. Either way a
    whole-suite run only for your report repeats or outruns what the gate is for, and on a machine running several builds at
    once it slows every gate.""","""check of what the round changed; the landing's gate always runs the full `check`. Either way, a
    whole-suite run only for your report adds little, and on a machine running several builds at once
    it slows every gate."""),
    ("docs/REFERENCE.md","""`round_check` in a build round, `factory.py check`, a landing's `[commands] build`), every agent session it starts, and the hand gate's check
    ""","""`round_check` in a build round, `factory.py check`, a landing's `[commands] build`), every agent
    session it starts, and the hand gate's check
    """),]:
        s=open(p).read(); assert s.count(a)==1,(p,a[:40]); open(p,'w',newline='\n').write(s.replace(a,b))
    EOF
    sed -n 270,278p docs/REFERENCE.md; git diff -U0 docs/REFERENCE.md plugins/factory/agents | grep "^+" | awk 'length > 101'
Exit: 0
Output:
    ### The machine's share: `SDLC_CPUS`

    The host's check and build as the factory runs them (the gate's `[commands] check`, or
    `round_check` in a build round, `factory.py check`, a landing's `[commands] build`), every agent
    session it starts, and the hand gate's check
    (`sdlc.py gate`) run with `SDLC_CPUS` set to their share of the machine: the usable cores divided
    by the base branch's `gate_jobs` (`.sdlc/factory.toml`, 1 by default), rounded down and never
    below 1. With

### Call 20

Command:
    python3 - <<'EOF'
    p='.sdlc/work/321-fast-round-gate/plan.md'; s=open(p).read()
    a='''  On this change's own diff that picks 60 of 73 for `factory_records.py`, 61 for `factory.py`
      and 29 for `retro.py`; 20 of those are rule (e)'s, which holds as specified.
      `test_a_local_sharing_a_name_is_no_reference` pins it.'''
    b='''  - an attribute counts anywhere in a chain rooted at a module-level name
        (`sdlc.factory_records.pipeline_counts`, `sdlc.closing.cmd_close`), round 1's review;
      - a caller registered `@command("<name>")`, which `main()` reaches only by argv, also runs each
        test holding `"<name>"` quoted, round 1's review.
      On this change's own diff that picks 66 of 73 for `factory_records.py`, 67 for `factory.py`
      and 32 for `retro.py`; 20 of those are rule (e)'s, which holds as specified.
      `test_a_local_sharing_a_name_is_no_reference`,
      `test_a_caller_through_a_chain_is_found_to_a_fixed_point` and
      `test_a_command_run_through_main_is_found_by_its_name` pin it.
    - `run_digest()` takes the base branch's `round_check` when it is set (a nit from round 1's
      review), so a held build's approval goes stale when its round gate's command changes; unset,
      the digest is what it was.
    - The factory's agents (`builder.md`, `arbiter.md` and the seven reviewers) and REFERENCE.md's
      `SDLC_CPUS` and `gate_fail` text now say a round's gate may be `round_check`, marked
      `Scope: round`, and the landing's is always `check` (round 1's review).'''
    assert s.count(a)==1; open(p,'w',newline='\n').write(s.replace(a,b))
    p='.sdlc/work/321-fast-round-gate/notes.md'; s=open(p).read()
    a='''- [ ] `run_digest()` (what `start`'s hold approves) covers the base branch's `check` but not
          `round_check`; a changed round check doesn't make an approved run stale.
    '''
    assert s.count(a)==1; open(p,'w',newline='\n').write(s.replace(a,'''- [x] `run_digest()` (what `start`'s hold approves) covers the base branch's `check` but not
          `round_check`; a changed round check doesn't make an approved run stale. Done in round 1's
          rework.
    '''))
    EOF
    uv run --group dev pytest -q -n 4 tests/test_round_tests.py tests/test_factory.py tests/test_factory_docs.py tests/test_prompts.py tests/test_factory_decisions.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.py tests/test_skills.py tests/test_windows.py tests/test_modules.py tests/test_factory_gate.py
Exit: 1
Output:
    tests/test_skills.py:1677: AssertionError
    _____________ test_the_reviewers_read_the_gate_for_the_whole_suite _____________
    [gw2] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/321-fast-round-gate/.venv/bin/python

        def test_the_reviewers_read_the_gate_for_the_whole_suite() -> None:
            """155 R8: each reviewer that may run tests takes the gate's record as the suite's result,
            never runs the whole suite another way, and runs only the named tests a finding rests on; the
            behaviour check still runs the spec's end-to-end path."""
            for role in ("code", "test", "behaviour"):
                text = (FACTORY / "agents" / f"reviewer-{role}.md").read_text(encoding="utf-8")
                flat = " ".join(text.split())
    >           assert "The gate's record is the whole suite's result for this round" in flat, role
    E           AssertionError: code
    E           assert "The gate's record is the whole suite's result for this round" in "--- name: reviewer-code description: Reviews one change's uncommitted diff for correctness against its spec, readabil...notes. A nit without weights is on

    tests/test_skills.py:1689: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_builder_leaves_the_whole_suite_to_the_gate
    FAILED tests/test_skills.py::test_the_reviewers_read_the_gate_for_the_whole_suite
    2 failed, 1399 passed in 38.07s

### Call 21

Command:
    sed -n 1683,1700p tests/test_skills.py
Exit: 0
Output:
        """155 R8: each reviewer that may run tests takes the gate's record as the suite's result,
        never runs the whole suite another way, and runs only the named tests a finding rests on; the
        behaviour check still runs the spec's end-to-end path."""
        for role in ("code", "test", "behaviour"):
            text = (FACTORY / "agents" / f"reviewer-{role}.md").read_text(encoding="utf-8")
            flat = " ".join(text.split())
            assert "The gate's record is the whole suite's result for this round" in flat, role
            assert (
                "never run the whole suite another way: not the gate's command, not the test runner "
                "with no test named, not `factory.py check`" in flat
            ), role
            assert "run only the named tests a finding rests on" in flat, role
        behaviour = (FACTORY / "agents" / "reviewer-behaviour.md").read_text(encoding="utf-8")
        assert "**The end-to-end path** the spec or Approach describes" in behaviour


    def test_the_resolver_runs_the_conflicts_tests_and_check_for_a_full_run() -> None:
        """155 R9: the resolver runs the tests the conflict touched by name, a full run only through

### Call 22

Command:
    python3 - <<'EOF'
    p='tests/test_skills.py'; s=open(p).read()
    reps=[
    ('''            "The script's gate runs the whole suite on your build before any reviewer reads it",
                "a whole-suite run only for your report repeats it",''','''            "The script's gate runs on your build before any reviewer reads it",
                # 321: a build round's gate may be the narrower `round_check`; the landing's is `check`.
                "or its `[commands] round_check` when it sets one",
                "the landing's gate always runs the full `check`",
                "a whole-suite run only for your report adds little",'''),
    ('''        assert "The gate's record is the whole suite's result for this round" in flat, role''','''        assert "The gate's record is the suite's result for this round" in flat, role
            # 321: a round check's record is the picked tests', and the landing runs the whole suite.
            assert "with `Scope: round`, the tests the round check picked" in flat, role'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a[:50]; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py 2>&1 | tail -1
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 14, in <module>
    AssertionError:             "The script's gate runs the whole suit
    2 failed, 512 passed in 1.77s

### Call 23

Command:
    sed -n 1666,1680p tests/test_skills.py | cat -A | cut -c1-110 | head -15
Exit: 0
Output:
    ····builder·=·(FACTORY·/·"agents"·/·"builder.md").read_text(encoding="utf-8")␊
    ····flat·=·"·".join(builder.split())␊
    ····for·phrase·in·(␊
    ········"then·run·the·slice's·own·tests·by·name,·not·the·whole·suite",␊
    ········"The·script's·gate·runs·the·whole·suite·on·your·build·before·any·reviewer·reads·it",␊
    ········"a·whole-suite·run·only·for·your·report·repeats·it",␊
    ········"use·the·`check`·command·your·prompt·names",␊
    ········"never·a·bare·`[commands]·check`·or·the·test·runner·with·no·test·named",␊
    ········"the·named·tests·you·ran·and·their·counts",␊
    ········"Leave·the·gate's·result·to·`build/round-N.gate.md`",␊
    ····):␊
    ········assert·phrase·in·flat,·phrase␊
    ····commands·=·_evidence_commands(builder)␊
    ····assert·commands·and·"./check.sh"·not·in·commands,·commands␊
    ␊

### Call 24

Command:
    python3 - <<'EOF'
    p='tests/test_skills.py'; s=open(p).read()
    reps=[
    ('''        "The script's gate runs the whole suite on your build before any reviewer reads it",
            "a whole-suite run only for your report repeats it",''','''        "The script's gate runs on your build before any reviewer reads it",
            # 321: a build round's gate may be the narrower `round_check`; the landing's is `check`.
            "or its `[commands] round_check` when it sets one",
            "the landing's gate always runs the full `check`",
            "a whole-suite run only for your report adds little",'''),
    ('''        assert "The gate's record is the whole suite's result for this round" in flat, role''','''        assert "The gate's record is the suite's result for this round" in flat, role
            # 321: a round check's record is the picked tests', and the landing runs the whole suite.
            assert "with `Scope: round`, the tests the round check picked" in flat, role'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a[:50]; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py 2>&1 | tail -1
Exit: 0
Output:
    514 passed in 2.37s

### Call 25

Command:
    uv run --group dev pytest -q -n 4 tests/test_round_tests.py tests/test_factory.py tests/test_factory_docs.py tests/test_prompts.py tests/test_factory_decisions.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.py tests/test_skills.py tests/test_windows.py tests/test_modules.py tests/test_factory_gate.py tests/test_factory_seed.py
Exit: 0
Output:
    ........................................................................ [ 14%]
    ........................................................................ [ 19%]
    ........................................................................ [ 24%]
    ........................................................................ [ 29%]
    ........................................................................ [ 34%]
    ........................................................................ [ 39%]
    ........................................................................ [ 44%]
    ........................................................................ [ 49%]
    ........................................................................ [ 54%]
    ........................................................................ [ 59%]
    ........................................................................ [ 63%]
    ........................................................................ [ 68%]
    ........................................................................ [ 73%]
    ........................................................................ [ 78%]
    ........................................................................ [ 83%]
    ........................................................................ [ 88%]
    ........................................................................ [ 93%]
    ........................................................................ [ 98%]
    ........................                                                 [100%]
    1464 passed in 105.62s (0:01:45)

### Call 26

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    399 files already formatted

### Call 27

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 321 > /tmp/full-321.log 2>&1; echo "exit $?"; tail -5 /tmp/full-321.log
Exit: 0
Output:
    exit 0
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 28

Command:
    grep -E "passed|failed" /tmp/full-321.log | tail -3; cd <path-to-clone>/.claude/worktrees/321-fast-round-gate && git status --short && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/factory_records.py
     M scripts/retro.py
     M scripts/sdlc.py
     M tests/test_config_resolution.py
     M tests/test_factory.py
     M tests/test_factory_docs.py
     M tests/test_factory_gate.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_windows.py
    ?? .sdlc/round-tests.py
    ?? .sdlc/work/321-fast-round-gate/
    ?? round-check.sh
    ?? tests/test_round_tests.py
    ae1d52d6 Close 313-host-skill-cases

