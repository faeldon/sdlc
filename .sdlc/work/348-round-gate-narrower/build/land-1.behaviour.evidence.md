# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5391c776-4a62-4176-bb56-74120a2297bb
Task: land-review

### Call 1

Command:
    ls .sdlc/work/348-round-gate-narrower .sdlc/work/348-round-gate-narrower/* && git diff b4d62d2ae6d5104eac79f1d44f6c006c30dca8c0...HEAD --stat
Exit: 0
Output:
     .../348-round-gate-narrower/runs/approver.sessions |    1 +
     .../348-round-gate-narrower/runs/arbiter.sessions  |    3 +
     .../348-round-gate-narrower/runs/builder.sessions  |    1 +
     .../work/348-round-gate-narrower/runs/costs.jsonl  |   24 +
     .sdlc/work/348-round-gate-narrower/runs/held.md    |    6 +
     .../work/348-round-gate-narrower/runs/land-step.md |    6 +
     .../work/348-round-gate-narrower/runs/mend-causes  |    1 +
     .sdlc/work/348-round-gate-narrower/runs/mended     |    1 +
     .../runs/reviewer-behaviour.sessions               |    4 +
     .../runs/reviewer-code.sessions                    |    3 +
     .../runs/reviewer-docs.sessions                    |    3 +
     .../runs/reviewer-security.sessions                |    3 +
     .../runs/reviewer-test.sessions                    |    3 +
     .../348-round-gate-narrower/runs/spec-draft.md     |  139 +++
     .../348-round-gate-narrower/runs/spec-questions.md |   11 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/348-round-gate-narrower/runs/step.md    |    6 +
     .sdlc/work/348-round-gate-narrower/spec.md         |  139 +++
     tests/test_round_tests.py                          |  493 +++++++-
     60 files changed, 6559 insertions(+), 44 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/348-round-gate-narrower/.sdlc/work/348-round-gate-narrower && cat intent.md spec.md decisions.md build/land-1.gate.md notes.md; ls; ls reviews/land-1
Exit: 0
Output:
      is also the core README's, which many tests name. R1 drops the `factory` folder word as the
      spec asks, but the file-name needle stays. A file name shared across folders could match on
      its path below the top level instead (`factory/README.md`); out of this change's scope.
    - [x] A parameter is read as what calls in the same module pass it (round 1), but not across → seed: 2026-12-12-15
      modules: a function in a `tests/` helper taking a path reads nothing for its callers in a test
      file. Rule (e)'s `_starts()` still reads no parameter at all; reading them with `_arguments()`
      would widen it the same way.

    - [x] code: [correctness] .sdlc/round-tests.py:618: the kept local-variable fix works only when the passed value, and each value it resolves to, is a bare name. A larger expression is handed to the helper's scope with the caller's locals un
    build
    decision.md
    decisions.md
    entries.md
    findings.md
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

### Call 3

Command:
    git diff b4d62d2ae6d5104eac79f1d44f6c006c30dca8c0...HEAD -- .sdlc/round-tests.py
Exit: 0
Output:
       an element of a list or tuple passed to a call or assigned to a name).
    +- A touched definition whose code is the same on both sides once its docstrings are removed
    +  (`_stripped()`: comments and formatting are in no AST) is prose-only: it runs the tests naming
    +  it and those whose code reads a docstring or source, or the changed script's file
    +  (`reads_doc()`), and follows no caller and starts nothing by itself. While a script or a
    +  helper reads a live docstring (`reads_live_doc()`), nothing is prose-only.
     - A changed line outside every definition, a script that won't parse, or one git doesn't track,
    -  runs the tests naming the script's file name or its stem.
    +  runs the tests naming the script's file name or its stem. A comment line outside every
    +  statement is no change, but for the `#!` line and the PEP 723 block (`_inert()`); it runs the
    +  tests `reads_doc()` picks, as a prose-only definition does.
    +- Any change to a script runs the tests reading it as a file (`reads_source()`): `read_text`,
    +  `read_bytes` or `open` on a path naming it, or such a read in a file that lists a checkout
    +  folder holding it (`for p in SCRIPTS.glob("*.py")`, `lists()`).
     - A changed `tests/test_*.py` runs. A test whose code starts a script as a process runs on a
       script change when `main()` or a command is in a changed definition's bounded reach (within
       `CALLER_DEPTH`), or when it can't tell: a changed script with a module-level change, a
    -  deleted definition, no top-level `main()`, or that won't parse (`starts_script()`): it
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/348-round-gate-narrower && cat .sdlc/work/348-round-gate-narrower/plan.md; cat round-check.sh; git status --short | head; git log --oneline -3; git merge-base main HEAD
Exit: 0
Output:
    # `tests/` for all. No tolerance for pytest's exit 5, as in `check.sh`.
    picked=$(uv run --quiet --script .sdlc/round-tests.py)
    tests=()
    while IFS= read -r path; do
      if [[ -n "$path" ]]; then
        tests+=("$path")
      fi
    done <<< "$picked"
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" "${tests[@]}"

    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory
     M .sdlc/work/348-round-gate-narrower/runs/land-step.md
     M .sdlc/work/348-round-gate-narrower/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/348-round-gate-narrower/build/land-1.gate.md
    ?? .sdlc/work/348-round-gate-narrower/runs/land-times.jsonl
    42ec18cb The round gate runs only the tests a change can reach
    b4d62d2a Close 344-rework-spend-by-cause
    dea56d19 A factory change's rework spend is split by what sent the build back
    b4d62d2ae6d5104eac79f1d44f6c006c30dca8c0

### Call 5

Command:
    SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=b4d62d2ae6d5104eac79f1d44f6c006c30dca8c0 uv run --quiet --script .sdlc/round-tests.py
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
    tests/test_metrics.py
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
    uv run --group dev pytest tests/test_round_tests.py -q -p no:cacheprovider
Exit: 0
Output:
    .....................................................................    [100%]
    69 passed in 190.33s (0:03:10)

### Call 7

Command:
    S=$(mktemp -d) && echo "$S" && git clone --quiet . "$S/c" && cat > "$S/probe.py" <<'EOF'
    import ast, importlib.util, subprocess, sys
    from pathlib import Path
    root = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("rt", root / ".sdlc/round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    head = subprocess.run(["git","-C",str(root),"rev-parse","HEAD"],capture_output=True,text=True,check=True).stdout.strip()
    tests = rt._tests(root); shared = rt.shared_assigned(root)
    print("total test files", len(tests), "ALWAYS", len(rt.ALWAYS))
    for t in rt.select(root, ["docs/REFERENCE.md"], head):
        print("doc", t, "always" if t in rt.ALWAYS else "names" if "REFERENCE.md" in tests[t] else "lists" if rt.lists(tests[t], "docs/REFERENCE.md", shared) else "UNEXPLAINED")
    def edit(path, func, old_new):
        f = root / path; text = f.read_text(); 
        node = next(n for n in ast.parse(text).body if getattr(n,"name",None)==func)
        lines = text.splitlines(keepends=True)
        old_new(lines, node); f.write_text("".join(lines))
        got = rt.select(root, [path], head)
        subprocess.run(["git","-C",str(root),"checkout","--quiet","--",path],check=True)
        return got
    def doc(lines, node):
        i = node.body[0].lineno - 1
        lines[i] = lines[i].replace('"""', '"""Probe. ', 1)
    def code(lines, node):
        i = node.body[0].end_lineno
        lines.insert(i, " " * node.body[1].col_offset + "_probe = 1\n")
    def comment(lines, node):
        lines.insert(node.lineno - 1 - len(node.decorator_list), "# probe comment\n")
    for path, func in [("plugins/factory/scripts/factory.py","cmd_verdicts"),("scripts/retro.py","_spec_band"),("scripts/retro.py","_lean_out")]:
        for label, fn in [("docstring",doc),("code",code),("loose-comment",comment)]:
            try: got = edit(path, func, fn)
            except Exception as e: print(path, func, label, "probe failed", repr(e)); continue
            print(path, func, label, len(got), "train" , "tests/test_train.py" in got, "land", "tests/test_land.py" in got, "autopilot", "tests/test_autopilot.py" in got)
    EOF
    uv run --quiet --group dev python "$S/probe.py" "$S/c"
Exit: 0
Output:
    doc tests/test_metrics.py names
    doc tests/test_modules.py always
    doc tests/test_nits.py names
    doc tests/test_nothing_local.py always
    doc tests/test_release.py names
    doc tests/test_retro.py names
    doc tests/test_round_tests.py names
    doc tests/test_skills.py always
    doc tests/test_suite_shape.py always
    doc tests/test_update.py names
    doc tests/test_windows.py always
    plugins/factory/scripts/factory.py cmd_verdicts docstring 28 train True land True autopilot True
    plugins/factory/scripts/factory.py cmd_verdicts code 40 train True land True autopilot True
    plugins/factory/scripts/factory.py cmd_verdicts loose-comment 28 train True land True autopilot True
    scripts/retro.py _spec_band docstring 13 train False land False autopilot True
    scripts/retro.py _spec_band code 14 train False land False autopilot True
    scripts/retro.py _spec_band loose-comment 23 train True land True autopilot True
    scripts/retro.py _lean_out docstring 24 train True land True autopilot True
    scripts/retro.py _lean_out code 28 train True land True autopilot True
    scripts/retro.py _lean_out loose-comment 24 train True land True autopilot True

### Call 8

Command:
    cat > "${TMPDIR}probe348b.py" <<'EOF'
    import ast, importlib.util, subprocess, sys
    from pathlib import Path
    root = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("rt", root / ".sdlc/round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    head = subprocess.run(["git","-C",str(root),"rev-parse","HEAD"],capture_output=True,text=True,check=True).stdout.strip()
    path = "scripts/retro.py"; f = root / path; text = f.read_text()
    node = next(n for n in ast.parse(text).body if getattr(n,"name",None)=="_spec_band")
    lines = text.splitlines(keepends=True); at = node.lineno-1
    print(repr(lines[at-4:at+1]))
    lines.insert(at, "# probe comment\n"); f.write_text("".join(lines))
    print(rt.changed_names(root, path, head))
    print(subprocess.run(["git","-C",str(root),"diff","-U0",head,"--",path],capture_output=True,text=True).stdout)
    got = rt.select(root,[path],head); print(len(got), "tests/test_train.py" in got, "tests/test_land.py" in got)
    tests = rt._tests(root); shared = rt.shared_assigned(root)
    for t in ("tests/test_train.py","tests/test_land.py"):
        print(t, "doc", rt.reads_doc(tests[t],[path],shared), "source", rt.reads_source(tests[t],[path],shared), "stem", rt._names(tests[t],"retro"))
    subprocess.run(["git","-C",str(root),"checkout","--quiet","--",path],check=True)
    EOF
    uv run --quiet --group dev python "${TMPDIR}probe348b.py" <tmp>/tmp.odfzWLrqJ8/c
Exit: 0
Output:
    ['    ("escalated", "escalations_cited"), ("restarted", "restarts_cited"),\n', ')  # fmt: skip\n', '\n', '\n', 'def _spec_band(n: object) -> str | None:\n']
    (set(), {'_spec_band'}, False, False)
    diff --git a/scripts/retro.py b/scripts/retro.py
    index c8e8a19d..36869d50 100644
    --- a/scripts/retro.py
    +++ b/scripts/retro.py
    @@ -1263,0 +1264 @@ SPEC_FIGURES = (
    +# probe comment

    23 True True
    tests/test_train.py doc True source False stem False
    tests/test_land.py doc True source False stem False

### Call 9

Command:
    grep -nE "__doc__|getdoc|getsource|getcomments|get_docstring|__file__\)?\.read_|read_text\(" tests/test_train.py tests/test_land.py | grep -E "__doc__|getdoc|getsource|getcomments|get_docstring|__file__|SCRIPT|FACTORY|LANDING"
Exit: 0
Output:
    tests/test_train.py:2202:        re.findall(r'done\(\s*"(\w+)"', inspect.getsource(factory.landing._train_reading))
    tests/test_train.py:2205:        emitted |= set(re.findall(r'"next": "(\w+)"', inspect.getsource(steps)))
    tests/test_train.py:2207:    verdicts = inspect.getsource(factory.landing.land_verdict)
    tests/test_land.py:4412:    source = inspect.getsource(factory.landing._ship_args)
    tests/test_land.py:5482:        ln for ln in inspect.getsource(L.cmd_resolve).splitlines() if '"a second conflict' in ln

### Call 10

Command:
    uv run --quiet --group dev python <tmp>/tmp.odfzWLrqJ8/probe.py <tmp>/tmp.odfzWLrqJ8/c
Exit: 0
Output:
    doc tests/test_metrics.py names
    doc tests/test_modules.py always
    doc tests/test_nits.py names
    doc tests/test_nothing_local.py always
    doc tests/test_release.py names
    doc tests/test_retro.py names
    doc tests/test_round_tests.py names
    doc tests/test_skills.py always
    doc tests/test_suite_shape.py always
    doc tests/test_update.py names
    doc tests/test_windows.py always
    plugins/factory/scripts/factory.py cmd_verdicts docstring 28 train True land True autopilot True
    plugins/factory/scripts/factory.py cmd_verdicts code 40 train True land True autopilot True
    plugins/factory/scripts/factory.py cmd_verdicts loose-comment 28 train True land True autopilot True
    scripts/retro.py _spec_band docstring 13 train False land False autopilot True
    scripts/retro.py _spec_band code 14 train False land False autopilot True
    scripts/retro.py _spec_band loose-comment 23 train True land True autopilot True
    scripts/retro.py _lean_out docstring 24 train True land True autopilot True
    scripts/retro.py _lean_out code 28 train True land True autopilot True
    scripts/retro.py _lean_out loose-comment 24 train True land True autopilot True

### Call 11

Command:
    uv run --quiet --group dev python "${TMPDIR}probe348b.py" <tmp>/tmp.odfzWLrqJ8/c
Exit: 0
Output:
    ['    ("escalated", "escalations_cited"), ("restarted", "restarts_cited"),\n', ')  # fmt: skip\n', '\n', '\n', 'def _spec_band(n: object) -> str | None:\n']
    (set(), {'_spec_band'}, False, False)
    diff --git a/scripts/retro.py b/scripts/retro.py
    index c8e8a19d..36869d50 100644
    --- a/scripts/retro.py
    +++ b/scripts/retro.py
    @@ -1263,0 +1264 @@ SPEC_FIGURES = (
    +# probe comment

    23 True True
    tests/test_train.py doc True source False stem False
    tests/test_land.py doc True source False stem False

### Call 12

Command:
    grep -n "inspect.getsource" tests/test_train.py tests/test_land.py
Exit: 0
Output:
    tests/test_train.py:2202:        re.findall(r'done\(\s*"(\w+)"', inspect.getsource(factory.landing._train_reading))
    tests/test_train.py:2205:        emitted |= set(re.findall(r'"next": "(\w+)"', inspect.getsource(steps)))
    tests/test_train.py:2207:    verdicts = inspect.getsource(factory.landing.land_verdict)
    tests/test_land.py:4412:    source = inspect.getsource(factory.landing._ship_args)
    tests/test_land.py:5482:        ln for ln in inspect.getsource(L.cmd_resolve).splitlines() if '"a second conflict' in ln

