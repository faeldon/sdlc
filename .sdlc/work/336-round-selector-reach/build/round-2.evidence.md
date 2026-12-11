# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c3a66786-6ae5-4b55-b61d-6245753c2636
Task: rework

### Call 1

Command:
    cat .sdlc/work/336-round-selector-reach/reviews/round-1/verified.md | head -60; grep -n "def callers\|callers(" .sdlc/round-tests.py tests/*.py; sed -n 555,580p .sdlc/round-tests.py
Exit: 0
Output:
        if "widen" in kinds.values():
            return [WHOLE]
        tests = _tests(root)
        picked = {p for p, k in kinds.items() if k == "test" and p in tests}
        names: set[str] = set()
        starters = False
        for path in (p for p, k in kinds.items() if k == "script"):
            found, loose = changed_names(root, path, fork)
            names |= found
            starters = starters or loose or not _has_main(root / path)
            if loose:
                stem = PurePosixPath(path)
                picked |= {t for t, text in tests.items()
                           if stem.name in text or _names(text, stem.stem)}  # fmt: skip
        picked |= set(select_names(root, names, starters=starters))
        for path in (p for p, k in kinds.items() if k == "text"):
            pure = PurePosixPath(path)
            needles = [path, pure.name, *(part for part in pure.parent.parts if part != ".")]
            picked |= {t for t, text in tests.items() if any(_names(text, n) for n in needles)}
        return sorted(picked)

### Call 2

Command:
    grep -n 'path.write_text(ENTRY.replace("return 0"' -A2 tests/test_round_tests.py; sed -n 175,205p tests/test_round_tests.py
Exit: 0
Output:
            "scripts/hub.py": hub,
            "tests/test_hub.py": "def test_it():\n    assert hub\n",
            "tests/test_past_hub.py": "def test_it():\n    assert past_0\n",
        })  # fmt: skip
        _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
        picked = _picked(repo, "scripts/app.py")
        assert "tests/test_hub.py" in picked and "tests/test_past_hub.py" not in picked


    def test_a_changed_hub_still_takes_its_direct_callers(repo) -> None:
        """R1: a changed definition that is itself a hub still takes its direct readers."""
        _commit(repo, {
            "scripts/many.py": _readers("reader", "helper", rounds.HUB_READERS + 1),
            "tests/test_reader.py": "def test_it():\n    assert reader_0\n",
        })  # fmt: skip
        _edit(repo, "    return LIMIT\n", "    return LIMIT + 1\n")
        assert "tests/test_reader.py" in _picked(repo, "scripts/app.py")


    def test_a_command_run_through_main_is_found_by_its_name(repo) -> None:

### Call 3

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k "entry_point or argv_position or exactly_hub" 2>&1 | grep -E "^E  +Assert|passed|failed"
Exit: 0
Output:
    E       AssertionError: a deleted command
    1 failed, 2 passed, 45 deselected in 20.63s

### Call 4

Command:
    sed -n 250,268p .sdlc/round-tests.py
Exit: 0
Output:
                for d in getattr(node, "decorator_list", []):
                    func = d.func if isinstance(d, ast.Call) else None
                    named = func.id if isinstance(func, ast.Name) else getattr(func, "attr", None)
                    first = d.args[0] if isinstance(d, ast.Call) and d.args else None
                    if named == "command" and isinstance(first, ast.Constant):
                        found[node.name] = str(first.value)
        return found


    def callers(root: Path, names: set[str]) -> set[str]:
        """`names` and every definition across the scripts and the tests' helpers that reads one of
        them (`references()`), to a fixed point."""
        defs = []
        for path in _graph_files(root):
            defs += references(path.read_text(encoding="utf-8", errors="replace"))
        return _reach(defs, names)


    def reach(root: Path, names: set[str]) -> set[str]:

### Call 5

Command:
    grep -n "callers()\|_has_main\|no top-level\|deleted" .sdlc/round-tests.py
Exit: 0
Output:
    543:    top-level `main()` and still defines each of `changed` (a deleted one, a `@command` among

### Call 6

Command:
    sed -n 30,34p .sdlc/round-tests.py
Exit: 0
Output:
    - A changed `tests/test_*.py` runs. A test whose code starts a script as a process runs on a
      script change when `main()` or a command is in a changed definition's bounded reach (within
      `CALLER_DEPTH`), or when it can't tell: a changed script with a module-level change, no
      top-level `main()`, or that won't parse (`starts_script()`): it imports `uv_run`, or a
      `subprocess` call in it, or in a function of the tests' own helpers it reads, has an argv

### Call 7

Command:
    uv run --group dev pytest -q -n auto tests/test_round_tests.py tests/test_windows.py tests/test_suite_shape.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 24%]
    ........................................................................ [ 48%]
    ........................................................................ [ 72%]
    ........................................................................ [ 96%]
    .........                                                                [100%]
    297 passed in 15.19s

### Call 8

Command:
    cp .sdlc/round-tests.py /tmp/rt336.py && cat > /tmp/mutate336.sh <<'EOF'
    set -u
    cd <path-to-clone>/.claude/worktrees/336-round-selector-reach
    for m in 's/starters or loose or not/starters or not/' 's/ and k.arg == "args"/ and False/' 's/fan_in.get(name, 0) <= hub/fan_in.get(name, 0) < hub/'; do
      cp /tmp/rt336.py .sdlc/round-tests.py
      python3 -c "import re,sys; p='.sdlc/round-tests.py'; t=open(p).read(); a,b=sys.argv[1][2:-1].split('/'); assert a in t, a; open(p,'w').write(t.replace(a,b))" "$m"
      printf '%s -> ' "$m"
      uv run --group dev pytest -q tests/test_round_tests.py -k "entry_point or argv_position or exactly_hub" 2>&1 | tail -1
    done
    cp /tmp/rt336.py .sdlc/round-tests.py
    cmp /tmp/rt336.py .sdlc/round-tests.py && echo restored
    EOF
    grep -n 'k.arg == "args"' .sdlc/round-tests.py; bash /tmp/mutate336.sh
Exit: 0
Output:
    417:        argv = [*call.args[:1], *(k.value for k in call.keywords if k.arg == "args")]
    502:            held += [k.value for k in node.keywords if k.arg == "args"]
    s/starters or loose or not/starters or not/ -> 1 failed, 2 passed, 45 deselected in 0.39s
    Traceback (most recent call last):
      File "<string>", line 1, in <module>
        import re,sys; p='.sdlc/round-tests.py'; t=open(p).read(); a,b=sys.argv[1][2:-1].split('/'); assert a in t, a; open(p,'w').write(t.replace(a,b))
                                                                                                            ^^^^^^
    AssertionError:  and k.arg == "args"
    s/ and k.arg == "args"/ and False/ -> 3 passed, 45 deselected in 0.44s
    s/fan_in.get(name, 0) <= hub/fan_in.get(name, 0) < hub/ -> 1 failed, 2 passed, 45 deselected in 0.51s
    restored

### Call 9

Command:
    cp .sdlc/round-tests.py /tmp/rt336.py && python3 -c "
    p='.sdlc/round-tests.py'; t=open(p).read(); a='held += [k.value for k in node.keywords if k.arg == \"args\"]'; assert t.count(a)==1; open(p,'w').write(t.replace(a,'pass'))" && uv run --group dev pytest -q tests/test_round_tests.py -k argv_position 2>&1 | tail -1; cp /tmp/rt336.py .sdlc/round-tests.py && cmp /tmp/rt336.py .sdlc/round-tests.py && echo restored
Exit: 0
Output:
    1 failed, 47 deselected in 0.13s
    restored

### Call 10

Command:
    uv run --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
Exit: 1
Output:
    31 |   script change when `main()` or a command is in a changed definition's bounded reach (within
    32 |   `CALLER_DEPTH`), or when it can't tell: a changed script with a module-level change, a
    33 |   deleted definition, no top-level `main()`, or that won't parse (`starts_script()`): it imports `uv_run`, or a
       |                                                                                                     ^^^^^^^^^^^
    34 |   `subprocess` call in it, or in a function of the tests' own helpers it reads, has an argv
    35 |   naming `--script` or a script's path, through the values its scope, the module or the helpers
       |

    E501 Line too long (101 > 100)
       --> tests/test_round_tests.py:374:101
        |
    372 |     path.write_text("import os\n" + ENTRY, encoding="utf-8", newline="\n")
    373 |     assert "tests/test_whole.py" in _picked(repo, "scripts/entry.py"), "a module-level change"
    374 |     gone = ENTRY.replace('@command("go")\ndef cli_go(args):\n    return reached() + deepest()\n', "")
        |                                                                                                     ^
    375 |     assert gone != ENTRY
    376 |     path.write_text(gone, encoding="utf-8", newline="\n")
        |

    Found 2 errors.

### Call 11

Command:
    uv run --group dev pytest -q -n auto tests/test_round_tests.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py tests/test_modules.py tests/test_windows.py tests/test_suite_shape.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 13%]
    ........................................................................ [ 20%]
    ........................................................................ [ 26%]
    ........................................................................ [ 33%]
    ........................................................................ [ 40%]
    ........................................................................ [ 46%]
    ........................................................................ [ 53%]
    ........................................................................ [ 60%]
    ........................................................................ [ 66%]
    ........................................................................ [ 73%]
    ........................................................................ [ 80%]
    ........................................................................ [ 86%]
    ........................................................................ [ 93%]
    ........................................................................ [100%]
    1080 passed in 29.36s

### Call 12

Command:
    python3 - <<'EOF'
    p = ".sdlc/round-tests.py"
    t = open(p, encoding="utf-8").read()
    a = """  `CALLER_DEPTH`), or when it can't tell: a changed script with a module-level change, a
      deleted definition, no top-level `main()`, or that won't parse (`starts_script()`): it imports `uv_run`, or a
      `subprocess` call in it, or in a function of the tests' own helpers it reads, has an argv
      naming `--script` or a script's path, through the values its scope, the module or the helpers
      assign a name, or a loaded module's own path (`<module>.__file__`, or a name a script assigns
      its own file, `FACTORY_SCRIPT`). A test"""
    b = """  `CALLER_DEPTH`), or when it can't tell: a changed script with a module-level change, a
      deleted definition, no top-level `main()`, or that won't parse (`starts_script()`): it
      imports `uv_run`, or a `subprocess` call in it, or in a function of the tests' own helpers it
      reads, has an argv naming `--script` or a script's path, through the values its scope, the
      module or the helpers assign a name, or a loaded module's own path (`<module>.__file__`, or a
      name a script assigns its own file, `FACTORY_SCRIPT`). A test"""
    assert t.count(a) == 1
    open(p, "w", encoding="utf-8", newline="\n").write(t.replace(a, b))
    p = "tests/test_round_tests.py"
    t = open(p, encoding="utf-8").read()
    a = """    gone = ENTRY.replace('@command("go")\\ndef cli_go(args):\\n    return reached() + deepest()\\n', "")"""
    b = """    command = '@command("go")\\ndef cli_go(args):\\n    return reached() + deepest()\\n'
        gone = ENTRY.replace(command, "")"""
    assert t.count(a) == 1
    open(p, "w", encoding="utf-8", newline="\n").write(t.replace(a, b))
    EOF
    sed -n 28,40p .sdlc/round-tests.py
Exit: 0
Output:
    - A changed line outside every definition, a script that won't parse, or one git doesn't track,
      runs the tests naming the script's file name or its stem.
    - A changed `tests/test_*.py` runs. A test whose code starts a script as a process runs on a
      script change when `main()` or a command is in a changed definition's bounded reach (within
      `CALLER_DEPTH`), or when it can't tell: a changed script with a module-level change, a
      deleted definition, no top-level `main()`, or that won't parse (`starts_script()`): it
      imports `uv_run`, or a `subprocess` call in it, or in a function of the tests' own helpers it
      reads, has an argv naming `--script` or a script's path, through the values its scope, the
      module or the helpers assign a name, or a loaded module's own path (`<module>.__file__`, or a
      name a script assigns its own file, `FACTORY_SCRIPT`). A test
      that won't parse counts; a docstring, a comment or an asserted string never does. An argv it
      can't read (a parameter, an unknown call's result, an alias of `subprocess.run`) starts nothing
      here; the name graph still reaches what the test calls.

### Call 13

Command:
    uv run --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 14

Command:
    uv run --group dev pytest -q -n auto tests/test_round_tests.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py tests/test_modules.py tests/test_windows.py tests/test_suite_shape.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 13%]
    ........................................................................ [ 20%]
    ........................................................................ [ 26%]
    ........................................................................ [ 33%]
    ........................................................................ [ 40%]
    ........................................................................ [ 46%]
    ........................................................................ [ 53%]
    ........................................................................ [ 60%]
    ........................................................................ [ 66%]
    ........................................................................ [ 73%]
    ........................................................................ [ 80%]
    ........................................................................ [ 86%]
    ........................................................................ [ 93%]
    ........................................................................ [100%]
    1080 passed in 29.31s

### Call 15

Command:
    python3 - <<'EOF'
    p = ".sdlc/work/336-round-selector-reach/plan.md"
    t = open(p, encoding="utf-8").read()
    a = "  unbounded `_reach()` (kept for `callers()` and `runners()`);"
    b = "  unbounded `_reach()` (kept for `runners()`; `callers()`, left with no user, is removed in\n  round 2);"
    assert t.count(a) == 1; t = t.replace(a, b)
    a = "  `select_names()`, passing whether any changed script is loose or has no top-level `main()`;"
    b = ("  `select_names()`, passing whether any changed script is loose, has no top-level `main()`, or\n"
         "  no longer defines a changed name (`_entry_known()`, round 2: a deleted `@command` is read by\n"
         "  nothing, so the graph can't tell);")
    assert t.count(a) == 1; t = t.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

## Run 2

Session: c3a66786-6ae5-4b55-b61d-6245753c2636
Task: mend

### Call 1

Command:
    grep -c "_entry_known\|name a script assigns its own file, \`FACTORY_SCRIPT\`). A test that won't parse counts; a" .sdlc/round-tests.py && ! grep -n "def callers" .sdlc/round-tests.py
Exit: 0
Output:
    3

### Call 2

Command:
    bash /tmp/mutate336.sh
Exit: 0
Output:
    caught: starters or loose or not|starters or not
    caught: held += [k.value for k in node.keywords if k.arg == "args"]|pass
    caught: fan_in.get(name, 0) <= hub|fan_in.get(name, 0) < hub
    restored

### Call 3

Command:
    uv run --group dev pytest -q -n auto tests/test_round_tests.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py tests/test_modules.py tests/test_windows.py tests/test_suite_shape.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 13%]
    ........................................................................ [ 20%]
    ........................................................................ [ 26%]
    ........................................................................ [ 33%]
    ........................................................................ [ 40%]
    ........................................................................ [ 46%]
    ........................................................................ [ 53%]
    ........................................................................ [ 60%]
    ........................................................................ [ 66%]
    ........................................................................ [ 73%]
    ........................................................................ [ 80%]
    ........................................................................ [ 86%]
    ........................................................................ [ 93%]
    ........................................................................ [100%]
    1080 passed in 50.35s

### Call 4

Command:
    uv run --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

