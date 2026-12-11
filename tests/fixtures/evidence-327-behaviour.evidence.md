# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 71255554-45f9-4ebe-ae44-4961c39d5b6f
Task: review

### Call 1

Command:
    ls -R .sdlc/work/327-round-selector-runs-script && git log --oneline -8 && git status --short && git diff --stat main...HEAD
Exit: 0
Output:
    .sdlc/work/327-round-selector-runs-script/runs:
    builder.sessions
    costs.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    step.md
    8b72e366 Retire 2026-12-08-38
    7c247c18 Retire 2026-11-22-44
    8808a7f0 Close 326-landing-step-memo
    c6a6844a Each landing step asks git each fact once
    d47a56b8 Close 325-cases-from-base-tree
    42a1adb3 A host's cases scope and runner run from the base branch's own tree
    10083026 Close 323-checks-rerun-docs
    482ce153 Who runs a host's command and who reruns a change's checks, said truly everywhere
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
    ?? .sdlc/work/327-round-selector-runs-script/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script/.sdlc/work/327-round-selector-runs-script && cat intent.md decisions.md notes.md build/round-1.md build/round-1.gate.md build/round-1.files; ls checks.md spec.md 2>&1
Exit: 1
Output:
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/327-round-selector-runs-script/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    ceefe844ebc2f959e33e1c5b0ba9f9c8ac5d01ecb213bec30f30dc396ca5d775  .sdlc/round-tests.py
    391302ac9334ad476b77b5ce9b83e7b08c8dcc8ae3b470a8323216e43c0c1d1d  tests/test_round_tests.py
    ls: checks.md: No such file or directory
    ls: spec.md: No such file or directory

### Call 3

Command:
    git diff
Exit: 0
Output:
    +"""
    +
    +
    +def test_only_a_test_starting_a_script_follows_every_script(repo) -> None:
    +    """R11e, as 327 reads it: a test file runs on any script change only when its code starts a
    +    script as a process (imports `uv_run`, or calls a subprocess whose argv names `--script` or a
    +    script's path, itself or through a `tests/` helper it calls or a path a helper assigns); a
    +    file that won't parse counts. `--script` in a docstring, a comment or an asserted string, a
    +    subprocess that starts no script, or a script's path assigned only in another function's
    +    scope, selects nothing."""
    +    _commit(repo, {**RUNNERS, **QUIET, "tests/runners.py": HELPER})
    +    _edit(repo, "    return os.sep\n", "    return os.linesep\n")
    +    picked = set(_picked(repo, "scripts/app.py"))
    +    assert set(RUNNERS) <= picked, set(RUNNERS) - picked
    +    assert not set(QUIET) & picked, set(QUIET) & picked
    +
    +
     def test_a_text_path_selects_the_tests_naming_it(repo) -> None:
         """R11f: a doc selects the tests naming its path, its file name or a parent folder's name."""
         _write(repo, "docs/guide.md", "# Guide, again\n")

### Call 4

Command:
    cat tests/uv_run.py; grep -n "uv_run\|uv_script\|subprocess\.\(run\|Popen\|check_output\|check_call\|call\)\|FACTORY_PY =\|SCRIPT =" tests/[!t]*.py tests/t[!e]*.py
Exit: 0
Output:
                ["uv", "run", "--quiet", *flags, "--script", str(script), *args],
                cwd=cwd, capture_output=True, encoding="utf-8", env=env, timeout=timeout,
            )  # fmt: skip

        ran = run()
        if ran.returncode == 0 or not UNREACHED.match(ran.stderr):
            return ran
        cached = run("--offline")
        if cached.returncode != 0 and UNCACHED.search(cached.stderr):
            first = ran.stderr.splitlines()[0]
            pytest.skip(f"no network: the package index can't be reached ({first}), and uv's cache "
                        "lacks the script's dependencies")  # fmt: skip
        return cached
    tests/factory_helpers.py:51:    out = subprocess.run(
    tests/factory_helpers.py:59:    `-C` root first, as the factory passes it): `subprocess.run` wrapped where `factory.py` and
    tests/factory_helpers.py:62:    real = subprocess.run
    tests/factory_helpers.py:336:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    tests/uv_run.py:26:def uv_script(
    tests/uv_run.py:35:        return subprocess.run(
    tests/train_driver.py:268:    subprocess.run(entry["run"], cwd=cwd, capture_output=True)

### Call 5

Command:
    S=$(mktemp -d) && echo "$S" && git clone -q <path-to-clone>/.claude/worktrees/327-round-selector-runs-script "$S/repo" && cp .sdlc/round-tests.py "$S/new.py" && git show HEAD:.sdlc/round-tests.py > "$S/old.py" && cp tests/test_round_tests.py "$S/repo/tests/test_round_tests.py" && cp .sdlc/round-tests.py "$S/repo/.sdlc/round-tests.py" && git -C "$S/repo" -c user.name=x -c user.email=x@example.invalid commit -qam wip && python3 -c "
    import pathlib,sys
    p=pathlib.Path(sys.argv[1]); t=p.read_text(); i=t.index('\"\"\"')+3; p.write_text(t[:i]+'X '+t[i:])
    " "$S/repo/plugins/factory/scripts/factory.py" && cd "$S/repo" && for v in old new; do echo "== $v"; SDLC_CHANGED=plugins/factory/scripts/factory.py SDLC_FORK=HEAD python3 "$S/$v.py" > "$S/$v.txt"; wc -l < "$S/$v.txt"; done; diff "$S/old.txt" "$S/new.txt"
Exit: 0
Output:
    <tmp>/tmp.16MilMF5Uq
    == old
          56
    == new
          53
    5d4
    < tests/test_board_browser.py
    39d37
    < tests/test_readiness.py
    54d51
    < tests/test_upstream.py

### Call 6

Command:
    grep -nE "subprocess|Popen|check_output|\-\-script|uv_run|uv_script|sys\.executable|os\.system|multiprocessing" tests/test_board_browser.py tests/test_metrics.py tests/test_modules.py tests/test_readiness.py tests/test_upstream.py tests/test_evidence_record.py tests/test_feature_map.py | head -80
Exit: 0
Output:
    tests/test_metrics.py:1628:        ("uv run --quiet --script /x/scripts/factory.py land-check", None, False),
    tests/test_metrics.py:1629:        ("uv run --quiet --script /x/scripts/factory.py gate 155", None, False),
    tests/test_modules.py:422:    import subprocess
    tests/test_modules.py:427:        subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)
    tests/test_modules.py:533:    """292 R4: the module runs no process and loads nothing: it imports neither `subprocess` nor
    tests/test_modules.py:543:    assert not imported & {"subprocess", "importlib"}, imported
    tests/test_modules.py:544:    assert not {"subprocess", "importlib"} & _named(tree), "the module names no process or loader"
    tests/test_modules.py:669:    which `uv run --script` and the tests would each resolve differently."""
    tests/test_modules.py:816:    """Each `subprocess.run` or `subprocess.Popen` call in `path`, with the top-level function
    tests/test_modules.py:823:                and node.func.attr in ("run", "Popen")
    tests/test_modules.py:825:                and node.func.value.id == "subprocess"
    tests/test_modules.py:1078:    assert "subprocess" not in names, "the module runs no process"
    tests/test_modules.py:1651:    import subprocess
    tests/test_modules.py:1654:        subprocess.run(["git", "-C", str(where), "-c", "user.name=t", "-c", "user.email=t@t",
    tests/test_evidence_record.py:1041:    script = "uv run --quiet --script {}/scripts/sdlc.py config"
    tests/test_evidence_record.py:1073:    script = "uv run --quiet --script {}/scripts/sdlc.py config"
    tests/test_feature_map.py:317:        "uv run --script sdlc.py check --strict", "run `check --strict`",
    tests/test_readiness.py:13:import subprocess
    tests/test_readiness.py:32:    out = subprocess.run(
    tests/test_readiness.py:139:    vet = "Bash(uv run --quiet --script */scripts/sdlc.py vet *)"

### Call 7

Command:
    python3 -c '
    import importlib.util, pathlib, re
    s=importlib.util.spec_from_file_location("r", ".sdlc/round-tests.py"); r=importlib.util.module_from_spec(s); s.loader.exec_module(r)
    root=pathlib.Path(".")
    h=r.runners(root)
    print("helper runners:", sorted(h[0])[:80])
    picked=[p.name for p in sorted(root.glob("tests/test_*.py")) if r.starts_script(p.read_text(), h)]
    print(len(picked), picked)
    rest=[p for p in sorted(root.glob("tests/test_*.py")) if p.name not in picked and re.search(r"sys\.executable|uv_script|\"--script\"|\"uv\"", p.read_text())]
    print("unpicked but mention an interpreter:", [p.name for p in rest])
    '
Exit: 0
Output:
    helper runners: ['uv_script']
    15 ['test_adoption.py', 'test_comment_health.py', 'test_evals.py', 'test_factory_agent.py', 'test_factory_gate.py', 'test_factory_seed.py', 'test_function_heat.py', 'test_gate_queue.py', 'test_hand_gate.py', 'test_land.py', 'test_resolve.py
    unpicked but mention an interpreter: ['test_autopilot.py', 'test_board.py', 'test_evidence_record.py', 'test_factory_park.py', 'test_factory_ui.py', 'test_host_cases.py', 'test_records_ledger.py', 'test_round_tests.py', 'test_upstream.py']

### Call 8

Command:
    grep -nE -A3 "sys\.executable|uv_script|\"--script\"|\"uv\"|FACTORY_PY\b.*run|subprocess\.(run|Popen)\($" tests/test_autopilot.py tests/test_board.py tests/test_factory_park.py tests/test_factory_ui.py tests/test_host_cases.py tests/test_records_ledger.py | head -150
Exit: 0
Output:
    --
    tests/test_host_cases.py:84:    out = subprocess.run(
    tests/test_host_cases.py-85-        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    tests/test_host_cases.py-86-    )
    tests/test_host_cases.py-87-    return out.stdout.strip()
    --
    tests/test_host_cases.py:91:    call = f"{shlex.quote(Path(sys.executable).as_posix())} {shlex.quote(fake.as_posix())}"
    tests/test_host_cases.py-92-    return (f'[cases]\nscope = "{call} {kind} {{base}} {{checkout}}"\n'
    tests/test_host_cases.py-93-            f'run = "{call} run {{base}} {{checkout}} {{out}}"\n')  # fmt: skip
    tests/test_host_cases.py-94-
    --
    tests/test_host_cases.py:98:    call = shlex.quote(Path(sys.executable).as_posix())
    tests/test_host_cases.py-99-    return (f'[cases]\nscope = "{call} {scope} scope {{base}} {{checkout}}"\n'
    tests/test_host_cases.py-100-            f'run = "{call} {run} run {{base}} {{checkout}} {{out}}"\n')  # fmt: skip
    tests/test_host_cases.py-101-
    --
    tests/test_host_cases.py:314:    call = shlex.quote(Path(sys.executable).as_posix())
    tests/test_host_cases.py-315-    evil = CHANGED.replace('os.environ.get("FAKE_SCOPE", "")', repr(EMPTY))
    tests/test_host_cases.py-316-    cases = {
    tests/test_host_cases.py-317-        "symlink": (_tools_table(), {"tools/cases": "->real", "tools/real": FAKE},

### Call 9

Command:
    grep -nE -A4 "subprocess\.(run|Popen|check_output)\(" tests/test_board_browser.py tests/test_upstream.py tests/test_readiness.py tests/test_round_tests.py; grep -nE "FACTORY_SCRIPT|sdlc_path\(\)|\.__file__" tests/test_autopilot.py tests/test_records_ledger.py | head -20
Exit: 0
Output:
    tests/test_round_tests.py-292-
    tests/test_round_tests.py-293-
    tests/test_round_tests.py-294-def start_app():
    tests/test_round_tests.py-295-    return _start("go")
    --
    tests/test_round_tests.py:299:    return subprocess.run(["git", "tag"])
    tests/test_round_tests.py-300-"""
    tests/test_round_tests.py-301-
    tests/test_round_tests.py-302-
    tests/test_round_tests.py-303-def test_only_a_test_starting_a_script_follows_every_script(repo) -> None:
    --
    tests/test_round_tests.py:410:    done = subprocess.run(
    tests/test_round_tests.py-411-        ["bash", str(here / "round-check.sh")], cwd=here, env=env, capture_output=True,
    tests/test_round_tests.py-412-        encoding="utf-8",
    tests/test_round_tests.py-413-    )  # fmt: skip
    tests/test_round_tests.py-414-    log = Path(env["ROUND_LOG"])
    tests/test_autopilot.py:1905:            str(factory.FACTORY_SCRIPT),
    tests/test_autopilot.py:2144:        [factory.sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", *args],
    tests/test_autopilot.py:2880:    script = factory.FACTORY_SCRIPT.read_bytes()
    tests/test_records_ledger.py:208:    writers = [(factory.__file__, "a"), (sdlc.__file__, "b")]

### Call 10

Command:
    uv run --quiet --group dev pytest -q tests/test_round_tests.py
Exit: 0
Output:
    ..............................                                           [100%]
    30 passed in 22.83s

### Call 11

Command:
    grep -n -m6 '"""' plugins/factory/scripts/factory.py; sed -n 1,12p plugins/factory/scripts/factory.py; grep -lE "uv_run|--script" tests/test_*.py | wc -l; grep -n "sdlc.py\|factory.py\|--script" tests/fixtures/board/build.sh | head
Exit: 0
Output:
    138:    its: the factory never imports `sdlc.py`."""
    145:    """`evidence.py`, beside this file: the evidence check (292), its docstring the rules, kept
    149:    this module's while it loads, so the names defined below reach it by the time it runs."""
    #!/usr/bin/env python3
    # /// script
    # requires-python = ">=3.11"
    # dependencies = []
    # ///
    """factory — the mechanical half of the optional sdlc-factory layer.

    The factory's skills hand a change's spec, plan, build and review to agents, inside the change
    loop the `sdlc` plugin runs. This script does what must not be left to a model's reading: which
    change a session is in and whether its stage lets a step start, where `HEAD` was when a run began,
    what verdict each review file holds (`opening()`), which step the loop takes next, and the one
    frontmatter line a step moves.
          20
    2:# build.sh <changes> <dir>: a scratch repo at <dir>, new, for `sdlc.py board` to show. Each folder
    6:# and each change `gates` names gets a current hand-gate record (`sdlc.py gate`) that passes or
    14:sdlc="$here/../../../scripts/sdlc.py"
    67:    (cd "$tree" && uv run --quiet --script "$sdlc" gate "$name" > /dev/null) || true

### Call 12

Command:
    cat /tmp/sdlc327/measure.py; ls /tmp/sdlc327
Exit: 0
Output:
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
    measure.py
    red
    which.py

### Call 13

Command:
    S=<tmp>/tmp.16MilMF5Uq; cd "$S/repo" && git diff -U0 -- plugins/factory/scripts/factory.py && git checkout -q -- plugins/factory/scripts/factory.py && echo "== no edit at all" && for v in old new; do echo "$v $(SDLC_CHANGED=plugins/factory/scripts/factory.py SDLC_FORK=HEAD python3 "$S/$v.py" | wc -l)"; done && echo "== line 1 of factory.py" && grep -n -m1 '' plugins/factory/scripts/factory.py
Exit: 0
Output:
    diff --git a/plugins/factory/scripts/factory.py b/plugins/factory/scripts/factory.py
    index 6ecf28f1..bf03543d 100644
    --- a/plugins/factory/scripts/factory.py
    +++ b/plugins/factory/scripts/factory.py
    @@ -6 +6 @@
    -"""factory — the mechanical half of the optional sdlc-factory layer.
    +"""X factory — the mechanical half of the optional sdlc-factory layer.
    == no edit at all
    old       22
    new       20
    == line 1 of factory.py
    1:#!/usr/bin/env python3
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/327-round-selector-runs-script

### Call 14

Command:
    S=<tmp>/tmp.16MilMF5Uq; cd "$S/repo" && sed -i '' '6s/^"""/"""X /' plugins/factory/scripts/factory.py && git diff --stat && for v in old new; do echo "$v $(SDLC_CHANGED=plugins/factory/scripts/factory.py SDLC_FORK=HEAD python3 "$S/$v.py" | wc -l)"; done
Exit: 0
Output:
     plugins/factory/scripts/factory.py | 2 +-
     1 file changed, 1 insertion(+), 1 deletion(-)
    old       56
    new       53
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/327-round-selector-runs-script

### Call 15

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
    ?? .sdlc/work/327-round-selector-runs-script/

## Run 2

Session: 49c31d2b-6227-451d-b55c-f4bd27e90a1c
Task: mend

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script/.sdlc/work/327-round-selector-runs-script && cat intent.md decisions.md notes.md build/round-1.md build/round-1.gate.md build/round-1.files; ls checks.md spec.md 2>&1
Exit: 1
Output:
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/327-round-selector-runs-script/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    ceefe844ebc2f959e33e1c5b0ba9f9c8ac5d01ecb213bec30f30dc396ca5d775  .sdlc/round-tests.py
    391302ac9334ad476b77b5ce9b83e7b08c8dcc8ae3b470a8323216e43c0c1d1d  tests/test_round_tests.py
    ls: checks.md: No such file or directory
    ls: spec.md: No such file or directory

### Call 2

Command:
    python3 -c '
    import importlib.util, pathlib, re
    s=importlib.util.spec_from_file_location("r", ".sdlc/round-tests.py"); r=importlib.util.module_from_spec(s); s.loader.exec_module(r)
    root=pathlib.Path(".")
    h=r.runners(root)
    print("helper runners:", sorted(h[0])[:80])
    picked=[p.name for p in sorted(root.glob("tests/test_*.py")) if r.starts_script(p.read_text(), h)]
    print(len(picked), picked)
    rest=[p for p in sorted(root.glob("tests/test_*.py")) if p.name not in picked and re.search(r"sys\.executable|uv_script|\"--script\"|\"uv\"", p.read_text())]
    print("unpicked but mention an interpreter:", [p.name for p in rest])
    '
Exit: 0
Output:
    helper runners: ['uv_script']
    15 ['test_adoption.py', 'test_comment_health.py', 'test_evals.py', 'test_factory_agent.py', 'test_factory_gate.py', 'test_factory_seed.py', 'test_function_heat.py', 'test_gate_queue.py', 'test_hand_gate.py', 'test_land.py', 'test_resolve.py
    unpicked but mention an interpreter: ['test_autopilot.py', 'test_board.py', 'test_evidence_record.py', 'test_factory_park.py', 'test_factory_ui.py', 'test_host_cases.py', 'test_records_ledger.py', 'test_round_tests.py', 'test_upstream.py']

### Call 3

Command:
    ls tests/*.py | grep -v /test_; grep -nE "subprocess\.|Popen|sys\.executable|uv_script|\"--script\"|FACTORY_PY|SDLC_PY|\bSCRIPT\b" tests/factory_helpers.py tests/train_driver.py tests/conftest.py tests/test_autopilot.py tests/test_board.py tests/test_factory_park.py tests/test_factory_ui.py tests/test_host_cases.py tests/test_records_ledger.py tests/test_upstream.py tests/test_evidence_record.py
Exit: 0
Output:
    tests/test_host_cases.py:91:    call = f"{shlex.quote(Path(sys.executable).as_posix())} {shlex.quote(fake.as_posix())}"
    tests/test_host_cases.py:98:    call = shlex.quote(Path(sys.executable).as_posix())
    tests/test_host_cases.py:183:    """Every argv `subprocess.run` starts in the script, run as it would be."""
    tests/test_host_cases.py:185:    real = sdlc.subprocess.run
    tests/test_host_cases.py:314:    call = shlex.quote(Path(sys.executable).as_posix())
    tests/test_host_cases.py:609:            raise sdlc.subprocess.TimeoutExpired("sh", timeout)
    tests/test_host_cases.py:616:        return sdlc.subprocess.CompletedProcess(argv, 0, "", "")
    tests/test_host_cases.py:620:    monkeypatch.setattr(sdlc.subprocess, "Popen", Proc)
    tests/test_host_cases.py:636:    kills its group, as `subprocess.run` would kill its child, and is raised on."""
    tests/test_host_cases.py:651:    monkeypatch.setattr(sdlc.subprocess, "Popen", Proc)
    tests/train_driver.py:268:    subprocess.run(entry["run"], cwd=cwd, capture_output=True)
    tests/test_factory_park.py:556:    py = Path(factory.sys.executable).as_posix()
    tests/test_factory_ui.py:140:    state = subprocess.run(["ps", "-o", "stat=", "-p", str(pid)], capture_output=True, text=True)
    tests/test_factory_ui.py:145:    py = sys.executable
    tests/test_factory_ui.py:201:    sleeper = f'"{sys.executable}" "{tmp_path / "sleep.py"}" "{tmp_path / "sleep.pid"}"'
    tests/test_factory_ui.py:245:    serve = f'"{sys.executable}" "{tmp_path / "fixture_serve.py"}" {{port}} {{fixture}} '
    tests/test_factory_ui.py:327:    serve = f'"{sys.executable}" "{tmp_path / "building_serve.py"}" {{port}} {{fixture}}'
    tests/test_upstream.py:32:    out = subprocess.run(
    tests/test_upstream.py:97:    def gh(self, *args: str, stdin: str | None = None) -> subprocess.CompletedProcess:
    tests/test_upstream.py:100:        return subprocess.CompletedProcess(["gh", *args], 0 if out else 1, out or "", "")

### Call 4

Command:
    for f in tests/test_board.py:1866 tests/test_board.py:2269 tests/test_board.py:2947 tests/test_records_ledger.py:190 tests/test_autopilot.py:1900 tests/test_autopilot.py:2140; do echo "== $f"; n=${f##*:}; awk -v a=$n 'NR>=a && NR<a+22' ${f%:*}; done; grep -nE "uv_run|--script" tests/test_autopilot.py; grep -n "FACTORY_SCRIPT =" plugins/factory/scripts/factory.py; grep -n "_autopilot(" tests/test_autopilot.py
Exit: 0
Output:
            encoding="utf-8",
            timeout=600,
        )


    def test_fake_claudes_marker_names_are_the_factorys() -> None:
        """228 R2: the stand-in `claude` names the loops' markers in full, since it can't import the
        factory; a rename of either fails here, never silently in the end-to-end test."""
        from train_driver import FAKE_CLAUDE

        assert f'("{factory.AUTOPILOT_RUN_ENV}", "{factory.landing.TRAIN_RUN_ENV}")' in FAKE_CLAUDE


    @needs_uv
    8237:FACTORY_SCRIPT = Path(__file__).resolve()
    188:def test_land_message_says_by_autopilot(tmp_path) -> None:
    1431:def test_a_fenced_built_line_still_holds_autopilot(tmp_path) -> None:
    2141:def _autopilot(root: Path, *args: str) -> subprocess.CompletedProcess:
    2182:    begun = _autopilot(
    2186:    ran = _autopilot(root, "--run")

### Call 5

Command:
    SDLC_CHANGED=plugins/factory/scripts/factory.py SDLC_FORK=HEAD python3 .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_adoption.py
    tests/test_comment_health.py
    tests/test_defaults.py
    tests/test_evals.py
    tests/test_factory_agent.py
    tests/test_factory_gate.py
    tests/test_factory_seed.py
    tests/test_function_heat.py
    tests/test_gate_queue.py
    tests/test_hand_gate.py
    tests/test_land.py
    tests/test_modules.py
    tests/test_nothing_local.py
    tests/test_resolve.py
    tests/test_retro.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_train.py
    tests/test_update.py
    tests/test_windows.py

### Call 6

Command:
    uv run --quiet --group dev pytest -q tests/test_round_tests.py
Exit: 0
Output:
    ..............................                                           [100%]
    30 passed in 4.79s

### Call 7

Command:
    grep -n "str(factory.FACTORY_SCRIPT)" tests/test_autopilot.py
Exit: 0
Output:
    1905:            str(factory.FACTORY_SCRIPT),
    2144:        [factory.sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", *args],

## Run 3

Session: f3f9666b-00d7-4cc7-84de-f37ac0a9d531
Task: reask

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script/.sdlc/work/327-round-selector-runs-script && cat intent.md decisions.md notes.md build/round-1.md build/round-1.gate.md build/round-1.files; ls checks.md spec.md 2>&1
Exit: 1
Output:
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/327-round-selector-runs-script/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    ceefe844ebc2f959e33e1c5b0ba9f9c8ac5d01ecb213bec30f30dc396ca5d775  .sdlc/round-tests.py
    391302ac9334ad476b77b5ce9b83e7b08c8dcc8ae3b470a8323216e43c0c1d1d  tests/test_round_tests.py
    ls: checks.md: No such file or directory
    ls: spec.md: No such file or directory

### Call 2

Command:
    python3 -c '
    import importlib.util, pathlib, re
    s=importlib.util.spec_from_file_location("r", ".sdlc/round-tests.py"); r=importlib.util.module_from_spec(s); s.loader.exec_module(r)
    root=pathlib.Path(".")
    h=r.runners(root)
    print("helper runners:", sorted(h[0])[:80])
    picked=[p.name for p in sorted(root.glob("tests/test_*.py")) if r.starts_script(p.read_text(), h)]
    print(len(picked), picked)
    rest=[p for p in sorted(root.glob("tests/test_*.py")) if p.name not in picked and re.search(r"sys\.executable|uv_script|\"--script\"|\"uv\"", p.read_text())]
    print("unpicked but mention an interpreter:", [p.name for p in rest])
    '
Exit: 0
Output:
    helper runners: ['uv_script']
    15 ['test_adoption.py', 'test_comment_health.py', 'test_evals.py', 'test_factory_agent.py', 'test_factory_gate.py', 'test_factory_seed.py', 'test_function_heat.py', 'test_gate_queue.py', 'test_hand_gate.py', 'test_land.py', 'test_resolve.py
    unpicked but mention an interpreter: ['test_autopilot.py', 'test_board.py', 'test_evidence_record.py', 'test_factory_park.py', 'test_factory_ui.py', 'test_host_cases.py', 'test_records_ledger.py', 'test_round_tests.py', 'test_upstream.py']

### Call 3

Command:
    grep -n "str(factory.FACTORY_SCRIPT)" tests/test_autopilot.py
Exit: 0
Output:
    1905:            str(factory.FACTORY_SCRIPT),
    2144:        [factory.sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", *args],

### Call 4

Command:
    grep -nE "sys\.executable|\"--script\"|\"uv\"|FACTORY_SCRIPT|FACTORY_PY" tests/test_autopilot.py tests/test_board.py tests/test_factory_park.py tests/test_factory_ui.py tests/test_host_cases.py tests/test_records_ledger.py tests/test_upstream.py tests/factory_helpers.py tests/train_driver.py
Exit: 0
Output:
    tests/test_factory_park.py:556:    py = Path(factory.sys.executable).as_posix()
    tests/test_autopilot.py:1904:            factory.sys.executable,
    tests/test_autopilot.py:1905:            str(factory.FACTORY_SCRIPT),
    tests/test_autopilot.py:2144:        [factory.sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", *args],
    tests/test_autopilot.py:2880:    script = factory.FACTORY_SCRIPT.read_bytes()
    tests/test_factory_ui.py:145:    py = sys.executable
    tests/test_factory_ui.py:201:    sleeper = f'"{sys.executable}" "{tmp_path / "sleep.py"}" "{tmp_path / "sleep.pid"}"'
    tests/test_factory_ui.py:245:    serve = f'"{sys.executable}" "{tmp_path / "fixture_serve.py"}" {{port}} {{fixture}} '
    tests/test_factory_ui.py:327:    serve = f'"{sys.executable}" "{tmp_path / "building_serve.py"}" {{port}} {{fixture}}'
    tests/test_upstream.py:55:    _hide(monkeypatch, "claude", "uv")
    tests/test_upstream.py:158:    _hide(monkeypatch, "claude", "uv", "gh")
    tests/test_upstream.py:281:    _tool(bin_dir, "uv", "print('uv 0.9.9 (abc 2026-01-01)')")
    tests/test_host_cases.py:49:        child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
    tests/test_host_cases.py:91:    call = f"{shlex.quote(Path(sys.executable).as_posix())} {shlex.quote(fake.as_posix())}"
    tests/test_host_cases.py:98:    call = shlex.quote(Path(sys.executable).as_posix())
    tests/test_host_cases.py:314:    call = shlex.quote(Path(sys.executable).as_posix())
    tests/factory_helpers.py:319:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    tests/factory_helpers.py:336:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    tests/test_board.py:1859:    not all(shutil.which(tool) for tool in ("sh", "git", "uv")), reason="needs sh, git and uv"
    tests/test_records_ledger.py:206:    argv = [sys.executable, str(script)]

### Call 5

Command:
    grep -nE -B14 -A6 "str\(factory\.FACTORY_SCRIPT\)" tests/test_autopilot.py; grep -nE "^FACTORY_SCRIPT|^    FACTORY_SCRIPT|FACTORY_SCRIPT =" plugins/factory/scripts/*.py; grep -n -B16 -A6 "argv = \[sys.executable, str(script)\]" tests/test_records_ledger.py
Exit: 0
Output:
    193-root, folder = Path(sys.argv[2]), Path(sys.argv[3])
    194-for i in range(int(sys.argv[5])):
    195-    f._vouch(root, folder, folder / "build" / "round-1.gate.md", sys.argv[4] * 200 + str(i))
    196-"""
    197-
    198-
    199-def test_two_writers_at_once_leave_whole_lines(tmp_path) -> None:
    200-    """R9: two processes appending at once each leave whole lines, every one of them read. 235
    201-    R11: one is `factory.py`'s writer and the other core's copy, under the same lock."""
    202-    root = _change(tmp_path)
    203-    folder = root / ".sdlc" / "work" / NAME
    204-    script = tmp_path / "writer.py"
    205-    script.write_text(WRITER, encoding="utf-8", newline="\n")
    206:    argv = [sys.executable, str(script)]
    207-    places = [str(root), str(folder)]
    208-    writers = [(factory.__file__, "a"), (sdlc.__file__, "b")]
    209-    kids = [subprocess.Popen([*argv, str(path), *places, mark, "50"]) for path, mark in writers]
    210-    assert [k.wait(timeout=120) for k in kids] == [0, 0]
    211-    rows = _rows(root)
    212-    assert len(rows) == 100

### Call 6

Command:
    SDLC_CHANGED=plugins/factory/scripts/factory.py SDLC_FORK=HEAD python3 .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_adoption.py
    tests/test_comment_health.py
    tests/test_defaults.py
    tests/test_evals.py
    tests/test_factory_agent.py
    tests/test_factory_gate.py
    tests/test_factory_seed.py
    tests/test_function_heat.py
    tests/test_gate_queue.py
    tests/test_hand_gate.py
    tests/test_land.py
    tests/test_modules.py
    tests/test_nothing_local.py
    tests/test_resolve.py
    tests/test_retro.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_train.py
    tests/test_update.py
    tests/test_windows.py

### Call 7

Command:
    git status --short; grep -nE "\.(__file__|FACTORY_SCRIPT|SCRIPT)\b" tests/test_*.py
Exit: 0
Output:
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
    ?? .sdlc/work/327-round-selector-runs-script/
    tests/test_autopilot.py:1905:            str(factory.FACTORY_SCRIPT),
    tests/test_autopilot.py:2144:        [factory.sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", *args],
    tests/test_autopilot.py:2880:    script = factory.FACTORY_SCRIPT.read_bytes()
    tests/test_comment_health.py:306:    assert health.HEAT.__file__ == str(ROOT / ".sdlc" / "function-heat.py")
    tests/test_factory_decisions.py:1927:    plugin = Path(factory.__file__).resolve().parents[1]
    tests/test_factory_gate.py:1137:    line = f"uv run --quiet --script {factory.FACTORY_SCRIPT.as_posix()} check 008"
    tests/test_factory_gate.py:1138:    assert factory.FACTORY_SCRIPT.is_absolute()
    tests/test_hand_gate.py:888:    assert _body(Path(factory.__file__), name) == _body(Path(sdlc.__file__), name)
    tests/test_hand_gate.py:1114:    text = Path(module.__file__).read_text(encoding="utf-8")
    tests/test_modules.py:1094:    assert Path(sdlc.factory_records.__file__).name == "factory_records.py"
    tests/test_land.py:4590:    sources = [Path(sdlc.__file__), Path(factory.__file__)]
    tests/test_land.py:4591:    sources += [Path(sdlc.__file__), Path(factory.__file__)]
    tests/test_prompts.py:512:    script = factory.FACTORY_SCRIPT.as_posix()
    tests/test_prompts.py:758:    script = factory.FACTORY_SCRIPT.as_posix()
    tests/test_records_ledger.py:208:    writers = [(factory.__file__, "a"), (sdlc.__file__, "b")]
    tests/test_retro.py:205:    assert sdlc.retro.__file__ == str(ROOT / "scripts" / "retro.py")

### Call 8

Command:
    uv run --quiet --group dev pytest -q tests/test_round_tests.py
Exit: 0
Output:
    ..............................                                           [100%]
    30 passed in 21.52s

