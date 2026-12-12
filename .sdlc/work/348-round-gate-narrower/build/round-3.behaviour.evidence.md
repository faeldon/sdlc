# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9e9e7326-92ce-4b18-8e0a-fffba0c01384
Task: review

### Call 1

Command:
    cd .sdlc/work/348-round-gate-narrower && ls . build reviews reviews/* && cat intent.md spec.md decisions.md && cat build/round-3.gate.md; ls checks.md && cat checks.md
Exit: 1
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/348-round-gate-narrower/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    ls: checks.md: No such file or directory

### Call 2

Command:
    cd .sdlc/work/348-round-gate-narrower; cat decisions.md reviews/round-2/behaviour.md; cat build/round-3.md; head -20 build/round-3.gate.md; git -C ../../.. log --oneline | head; git -C ../../.. status --short
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
    9f20a037 Close 341-retro-intent-titles
    328b87d1 A retrospective's proposed intent titles are recorded and followed through
    2cde6b2e Close 340-test-helper-tidies
    6ebd6361 Three tests drift from the helpers and the list they check
    ac8072a8 File 2026-12-12-12
    69340d64 File 2026-12-12-11
    31851de9 File 2026-12-12-8, 2026-12-12-9
    207a4a8a The no-tracker adoption test reads no global git config, so a person's commit signing can't fail it
    6e470b1a Close 339-tests-pruned-1-14
    35ebb7ac The slow and drifted tests are pruned again
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
    ?? .sdlc/work/348-round-gate-narrower/

### Call 3

Command:
    cat .sdlc/round-tests.py; cat round-check.sh
Exit: 1
Output:
    cat: .sdlc/round-tests.py: No such file or directory
    cat: round-check.sh: No such file or directory

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/348-round-gate-narrower && cat .sdlc/round-tests.py; cat round-check.sh; git diff --stat main; ls .sdlc
Exit: 0
Output:
    for the whole suite. Every rule widens on doubt, and any error prints `tests/`; rule (e) alone
    reads what a test starts, and a start it can't read is left to the other rules.

    - A path no rule maps runs everything: the project's files (`WIDEN`), anything under `tests/`
      that isn't a `tests/test_*.py`, and Python outside the scripts' folders.
    - A script is a `.py` under `SCRIPT_DIRS`. Its top-level definitions (functions, classes,
      constants) whose lines `git diff -U0 $SDLC_FORK` touches, on either side, are changed; a
      definition owns the comment lines directly above it, and a blank line counts nowhere. Each
      test file whose text names a changed one, as a whole word, runs. Then a definition across the
      scripts and the tests' own helpers that reads a changed one, as a module-level name or an
      attribute in a chain rooted at one (`sdlc.<name>`, `sdlc.closing.<name>`, never a local that
      shares its name), is a caller, and so is a reader of a caller, up to `CALLER_DEPTH` hops from
      the changed definition; a caller read by more than `HUB_READERS` definitions (a hub, every
      command reads it) is a caller, but its readers are not followed. Each test file reading a
      caller the same way, or asking for it as a fixture, runs. A caller registered as a command
      (`@command("<name>")`, which `main()` dispatches to from argv) also runs each test file holding
      its name as a string where an argv is built (`argv_strings()`: a call's positional argument,
      an element of a list or tuple passed to a call or assigned to a name).
    ...
    </persisted-output>

### Call 5

Command:
    SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_board.py
    tests/test_config_resolution.py
    tests/test_defaults.py
    tests/test_factory_docs.py
    tests/test_factory_seed.py
    tests/test_feature_map.py
    tests/test_findings.py
    tests/test_holding.py
    tests/test_host_cases.py
    tests/test_modules.py
    tests/test_nits.py
    tests/test_nothing_local.py
    tests/test_release.py
    tests/test_retro.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_update.py
    tests/test_windows.py

### Call 6

Command:
    uv run --group dev pytest tests/test_round_tests.py -q -n auto
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....................................................................    [100%]
    69 passed in 88.39s (0:01:28)

### Call 7

Command:
    SDLC_CHANGED=guide/review.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_archive.py
    tests/test_config_resolution.py
    tests/test_defaults.py
    tests/test_feature_map.py
    tests/test_findings.py
    tests/test_modules.py
    tests/test_nothing_local.py
    tests/test_round_tests.py
    tests/test_setup_lifecycle.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_windows.py

### Call 8

Command:
    S=$(mktemp -d) && git clone -q . $S/c && cp .sdlc/round-tests.py $S/c/.sdlc/round-tests.py && cp tests/test_round_tests.py $S/c/tests/ && git show main:.sdlc/round-tests.py > $S/c/.sdlc/old-round-tests.py && echo $S && cat > $S/probe.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    root = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("rt", root / ".sdlc/round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    head = 'from pathlib import Path\nimport os\nROOT = Path(__file__).parent.parent\ndef _f(d): return list(d.glob("*.md"))\n'
    cases = {
     "local": 'def test_a():\n    d = ROOT / "skills" / "ship"\n    _f(d)\n',
     "loop": 'def test_a():\n    for d in (ROOT / "skills").iterdir():\n        _f(d)\n',
     "alias": 'def test_a():\n    r = ROOT\n    _f(r)\n',
     "kw": 'def test_a():\n    x = ROOT / "skills" / "ship"\n    _f(d=x)\n',
     "with_tmp": 'def test_a(tmp_path):\n    d = tmp_path / "skills"\n    _f(d)\n',
     "tuple": 'def test_a():\n    a, b = ROOT / "skills" / "ship", 1\n    _f(a)\n',
     "comp": 'def test_a():\n    [_f(d) for d in (ROOT / "skills").iterdir()]\n',
    }
    import inspect
    print(inspect.signature(rt.lists))
    for name, body in cases.items():
        src = head + body
        try:
            print(name, rt.lists(src, "skills/ship/SKILL.md", {}))
        except Exception as e:
            print(name, type(e).__name__, e)
    EOF
    python3 $S/probe.py "$PWD"
Exit: 0
Output:
    <tmp>/tmp.P7hpHq7iVl
    (text: 'str', path: 'str', shared: 'dict') -> 'bool'
    local TypeError unsupported operand type(s) for |: 'type' and 'type'
    loop TypeError unsupported operand type(s) for |: 'type' and 'type'
    alias TypeError unsupported operand type(s) for |: 'type' and 'type'
    kw TypeError unsupported operand type(s) for |: 'type' and 'type'
    with_tmp TypeError unsupported operand type(s) for |: 'type' and 'type'
    tuple TypeError unsupported operand type(s) for |: 'type' and 'type'
    comp TypeError unsupported operand type(s) for |: 'type' and 'type'

### Call 9

Command:
    uv run --quiet --group dev python <tmp>/tmp.P7hpHq7iVl/probe.py "$PWD"
Exit: 0
Output:
    (text: 'str', path: 'str', shared: 'dict') -> 'bool'
    local True
    loop True
    alias False
    kw True
    with_tmp False
    tuple True
    comp True

### Call 10

Command:
    S=<tmp>/tmp.P7hpHq7iVl && sed -i '' 's/d.glob("\*.md")/d.rglob("*.md")/' $S/probe.py && uv run --quiet --group dev python $S/probe.py "$PWD"
Exit: 0
Output:
    (text: 'str', path: 'str', shared: 'dict') -> 'bool'
    local True
    loop True
    alias True
    kw True
    with_tmp False
    tuple True
    comp True

### Call 11

Command:
    grep -n "^def _spec_band\|^def cmd_verdicts\|^def park_text\|MEND_CAUSES" scripts/retro.py plugins/factory/scripts/*.py; grep -n "def _arguments" -A75 .sdlc/round-tests.py
Exit: 0
Output:
    646-            given = passed.get(getattr(node, "name", ""), {})
    647-            yield from _scoped_calls(node, {**assigned, **given})
    648-        elif isinstance(node, ast.Call):
    649-            yield node, assigned
    650-
    651-
    652-def _folders(node: ast.AST, assigned: dict, seen: frozenset = frozenset()) -> set[str] | None:
    653-    """The checkout folders a listing's receiver can be, relative to the checkout (`""` its root),
    654-    or None for a scratch folder: one built on a parameter or a value it can't read (`tmp_path`,
    655-    an unknown call's result). A folder built on `__file__` is in the checkout: a test's own is
    656-    `tests/<file>`, so `Path(__file__).parents[1]` is the root; a module's `__file__` or a
    657-    script's own path under `SELF_KEY` is a file at a depth it can't tell (`**/<file>`), and
    658-    `**` matches any folders (`_listed()`), which only widens. A part it can't read is `**` too.
    659-    A bare string is relative to the tests' working directory, the checkout's root."""
    660-    if isinstance(node, ast.Constant):
    661-        return {node.value.strip("/")} if isinstance(node.value, str) else None
    662-    if isinstance(node, ast.Name):
    663-        if node.id == "__file__":
    664-            return {OWN_FILE}
    665-        if node.id in seen:

### Call 12

Command:
    S=<tmp>/tmp.P7hpHq7iVl && cat > $S/edits.py <<'EOF'
    import ast, sys
    from pathlib import Path

    which, root = sys.argv[1], Path(sys.argv[2])
    rel, name = {
        "retro": ("scripts/retro.py", "_spec_band"),
        "verdicts": ("plugins/factory/scripts/factory.py", "cmd_verdicts"),
        "parking": ("plugins/factory/scripts/parking.py", "park_text"),
    }[which]
    path = root / rel
    lines = path.read_text(encoding="utf-8").split("\n")
    fn = next(n for n in ast.parse("\n".join(lines)).body if getattr(n, "name", None) == name)
    if which == "verdicts":
        doc = fn.body[0]
        lines[doc.lineno - 1] = lines[doc.lineno - 1].replace('"""', '"""Probe. ', 1)
    else:
        stmt = fn.body[1] if isinstance(fn.body[0], ast.Expr) else fn.body[0]
        pad = " " * stmt.col_offset
        new = "# MEND_CAUSES is not read here" if which == "parking" else "_probe = 1"
        lines.insert(stmt.lineno - 1, pad + new)
    path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    EOF
    cat > $S/run.sh <<'EOF'
    S=$(dirname "$0"); cd "$S/c" || exit 1
    for w in parking verdicts retro; do
      git checkout -q -- scripts plugins && uv run --quiet python -I "$S/edits.py" $w "$S/c" || exit 1
      f=$(git diff --name-only -- scripts plugins)
      SDLC_CHANGED=$f SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py > "$S/new-$w.txt" || exit 1
      SDLC_CHANGED=$f SDLC_FORK=HEAD uv run --quiet --script .sdlc/old-round-tests.py > "$S/old-$w.txt" || exit 1
      echo "== $w ($f) new $(wc -l < "$S/new-$w.txt") old $(wc -l < "$S/old-$w.txt")"
      cat "$S/new-$w.txt"; echo "-- only old:"; comm -13 "$S/new-$w.txt" "$S/old-$w.txt" | tr '\n' ' '; echo
    done
    git checkout -q -- scripts plugins
    EOF
    sh $S/run.sh
Exit: 0
Output:
    tests/test_windows.py
    -- only old:
    tests/test_adoption.py tests/test_evals.py tests/test_factory_decisions.py tests/test_factory_docs.py tests/test_factory_edits.py tests/test_factory_gate.py tests/test_factory_seed.py tests/test_factory_ui.py tests/test_gate_queue.py tests/
    == retro (scripts/retro.py) new       14 old       23
    tests/test_autopilot.py
    tests/test_board.py
    tests/test_board_browser.py
    tests/test_comment_health.py
    tests/test_defaults.py
    tests/test_feature_map.py
    tests/test_modules.py
    tests/test_nothing_local.py
    tests/test_preflight.py
    tests/test_retro.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_windows.py
    -- only old:
    tests/test_adoption.py tests/test_evals.py tests/test_factory_agent.py tests/test_factory_gate.py tests/test_factory_seed.py tests/test_function_heat.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_land.py tests/test_records_

### Call 13

Command:
    grep -n -B3 -A20 "PROSE_CAP\b\|def test_a_docstring_edit_on_this_repo_is_bounded" tests/test_round_tests.py | head -60; grep -n "ALWAYS = " -A10 .sdlc/round-tests.py
Exit: 0
Output:
    1123-    assert rounds.select_names(ROOT, set(), prose={"cmd_verdicts"}, files=[FACTORY_SCRIPT])
    1124-
    1125-
    1126-def test_the_docstring_states_the_bounded_rules() -> None:
    1127-    """R9: the module docstring names the bounds and the narrowed rules; the bounds are ints of
    1128-    at least 1."""
    1129-    doc = rounds.__doc__
    1130-    assert all(word in doc for word in ("CALLER_DEPTH", "HUB_READERS", "argv", "main()"))
    1131-    assert all(word in doc for word in ("prose-only", "bound_modules", "glob")), "348 R14"
    81:ALWAYS = [
    82-    "tests/test_skills.py",
    83-    "tests/test_nothing_local.py",
    84-    "tests/test_defaults.py",
    85-    "tests/test_modules.py",
    86-    "tests/test_windows.py",
    87-    "tests/test_suite_shape.py",
    88-]
    89-# How far a changed definition's readers are followed, in hops from it; and the fan-in past which
    90-# a reached definition (read by nearly every command: the config, the trunk) is a hub, taken but
    91-# never followed.

### Call 14

Command:
    sh <tmp>/tmp.P7hpHq7iVl/run.sh
Exit: 0
Output:
    tests/test_windows.py
    -- only old:
    tests/test_adoption.py tests/test_evals.py tests/test_factory_decisions.py tests/test_factory_docs.py tests/test_factory_edits.py tests/test_factory_gate.py tests/test_factory_seed.py tests/test_factory_ui.py tests/test_gate_queue.py tests/
    == retro (scripts/retro.py) new       14 old       23
    tests/test_autopilot.py
    tests/test_board.py
    tests/test_board_browser.py
    tests/test_comment_health.py
    tests/test_defaults.py
    tests/test_feature_map.py
    tests/test_modules.py
    tests/test_nothing_local.py
    tests/test_preflight.py
    tests/test_retro.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_windows.py
    -- only old:
    tests/test_adoption.py tests/test_evals.py tests/test_factory_agent.py tests/test_factory_gate.py tests/test_factory_seed.py tests/test_function_heat.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_land.py tests/test_records_

### Call 15

Command:
    uv run --quiet --group dev python <tmp>/tmp.P7hpHq7iVl/probe.py "$PWD"
Exit: 0
Output:
    (text: 'str', path: 'str', shared: 'dict') -> 'bool'
    local True
    loop True
    alias True
    kw True
    with_tmp False
    tuple True
    comp True

