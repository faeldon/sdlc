# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c3a66786-6ae5-4b55-b61d-6245753c2636
Task: build

### Call 1

Command:
    ls .sdlc/work/336-round-selector-reach && cat .sdlc/work/336-round-selector-reach/intent.md .sdlc/work/336-round-selector-reach/spec.md .sdlc/work/336-round-selector-reach/plan.md; git status --short; git log --oneline -3
Exit: 0
Output:
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    ?? .sdlc/work/336-round-selector-reach/
    6fb91754 Retrospective 2026-12-11
    b31696f4 Close 335-change-folder-paths-ignored
    33c9facc A host ignore rule can't silently drop part of a change's folder

### Call 2

Command:
    cat .sdlc/round-tests.py; wc -l tests/test_round_tests.py; ls .sdlc/work/336-round-selector-reach/runs; cat .sdlc/work/336-round-selector-reach/decisions.md 2>/dev/null
Exit: 1
Output:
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
         536 tests/test_round_tests.py
    builder.sessions
    costs.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md

### Call 3

Command:
    cat tests/test_round_tests.py
Exit: 0
Output:
        selector, pytest and both validates run, with no ruff and no `check.sh`."""
        here, env = _scratch(tmp_path)
        code, log = _run(here, {**env, "SDLC_CHANGED": "", "SDLC_FORK": "abc", "SDLC_CPUS": "2"})
        assert code == 0 and log == [
            "uv run --quiet --script .sdlc/round-tests.py",
            "uv run --quiet --group dev pytest -q -n 2 tests/test_a.py tests/test_b.py",
            "claude plugin validate --strict .",
            "claude plugin validate --strict plugins/factory",
        ], log


    # ---------------------------------------------------------------- this repo's config (R9)


    def test_this_repo_sets_and_guards_its_round_check() -> None:
        """R9: the config names the round check, and both its files are reviewed as sensitive."""
        config = tomllib.loads((ROOT / ".sdlc" / "config.toml").read_text(encoding="utf-8"))
        assert config["commands"]["round_check"] == "./round-check.sh"
        sensitive = config["review"]["sensitive"]
        assert {"check.sh", "round-check.sh", ".sdlc/round-tests.py"} <= set(sensitive)

### Call 4

Command:
    grep -n "^def \|^SCOPES\|^[A-Z_]* = " .sdlc/round-tests.py; sed -n 95,260p .sdlc/round-tests.py
Exit: 0
Output:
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


    def _reach(defs: list[tuple[set[str], set[str]]], names: set[str]) -> set[str]:
        """`names` and every definition in `defs` reading one of them, to a fixed point."""
        found = set(names)
        grew = True
        while grew:

### Call 5

Command:
    sed -n 256,300p .sdlc/round-tests.py; cat .sdlc/work/336-round-selector-reach/runs/step.md; grep -n "round-tests\|round_tests" tests/test_windows.py
Exit: 0
Output:
        entered."""
        todo = list(ast.iter_child_nodes(scope))
        while todo:
            node = todo.pop()
            yield node
            if not isinstance(node, SCOPES):
                todo.extend(ast.iter_child_nodes(node))


    def _assigned(scope: ast.AST) -> dict[str, list[ast.expr]]:
        """Every value a scope assigns to each bare name, outside its nested scopes, a loop's names
        included: a variable's argv is read through all of them, which only widens."""
        found: dict[str, list[ast.expr]] = {}
    STEP: build
    ROUND: 1
    LIMIT: 2
    REVIEWERS: code, test, behaviour
    SINCE: 2026-12-11T11:30:24Z
    DEPTH: light
    45:    REPO / ".sdlc" / "round-tests.py",

### Call 6

Command:
    for f in scripts/*.py scripts/trackers/*.py plugins/factory/scripts/*.py .sdlc/*.py; do printf "%s %s\n" "$(grep -c '^def main' $f)" $f; done; cat .sdlc/work/336-round-selector-reach/runs/spec-questions.md | head -50
Exit: 0
Output:
    0 plugins/factory/scripts/autopilot.py
    0 plugins/factory/scripts/evidence.py
    2 plugins/factory/scripts/factory.py
    0 plugins/factory/scripts/landing.py
    0 plugins/factory/scripts/parking.py
    0 plugins/factory/scripts/run_state.py
    1 .sdlc/comment-health.py
    1 .sdlc/evidence.py
    1 .sdlc/function-heat.py
    1 .sdlc/round-tests.py

    Resolved from the code:
    - **Can the window's rounds be replayed cheaply?** Partly. Gate records are committed with each change (`cmd_gate()`'s docstring), so the failing test files are in history. The round trees are not, because `round-<N>.files` holds hashes (`c
    - **Should rule (e) wait for an entry point?** Yes, where the code can tell (R4). Only `scripts/sdlc.py`, `plugins/factory/scripts/factory.py` and the `.sdlc/*.py` tools define a top-level `main()`. A module loaded by path, or a tracker rea
    - **Which narrowing?** A mix: depth 2, a hub stop by measured fan-in, and quoted names only in argv positions. Depth alone can't cut a change to a hub, a hand-kept list goes stale, and the quote rule is what gives `cmd_ready` 10 files from

    Left for the person:
    - **The acceptable miss rate.** The draft sets at most a fifth of the window's real failures (R6). A lower bar keeps more reach and saves less time. A higher one saves more, and each miss costs an ejection and a fix at the landing tip.
    - **The R5 bounds.** The draft sets half of each before-count, before any measuring. Say if you'd rather set them after a measured first pass.
    - **`CALLER_DEPTH = 2` and `HUB_READERS = 10`.** These are defaults the builder may tune within R1, R5 and R6, recording the choice in `decisions.md`. Say if you want either one fixed instead.

### Call 7

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k "depth or hub" 2>&1 | tail -8
Exit: 0
Output:
    E       AttributeError: module 'sdlc_round_tests_test' has no attribute 'HUB_READERS'

    tests/test_round_tests.py:198: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_round_tests.py::test_a_caller_past_caller_depth_is_not_followed
    FAILED tests/test_round_tests.py::test_a_hub_reached_is_taken_but_not_followed
    FAILED tests/test_round_tests.py::test_a_changed_hub_still_takes_its_direct_callers
    3 failed, 1 passed, 29 deselected in 0.72s

### Call 8

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k "depth or hub" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_round_tests.py:192: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_round_tests.py::test_a_caller_past_caller_depth_is_not_followed
    FAILED tests/test_round_tests.py::test_a_hub_reached_is_taken_but_not_followed
    2 failed, 2 passed, 29 deselected in 5.36s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_round_tests.py 2>&1 | tail -5
Exit: 0
Output:
    .................................                                        [100%]
    33 passed in 8.22s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k argv_position 2>&1 | grep -E "assert|passed|failed" | tail -4
Exit: 0
Output:
    E       AssertionError: {'tests/test_assert.py', 'tests/test_compare.py', 'tests/test_dict.py', 'tests/test_for.py'}
    E       assert not ({'tests/test_assert.py', 'tests/test_compare.py', 'tests/test_dict.py', 'tests/test_for.py'} & {'tests/test_assert.py', 'tests/test_assigned.py', 'tests/test_caller.py', 'tests/test_compare.py', 'tests/test_dict.py', 'te
    E        +  where {'tests/test_assert.py', 'tests/test_compare.py', 'tests/test_dict.py', 'tests/test_for.py'} = set({'tests/test_dict.py': 'def test_it():\n    go({"place": "tidy"})\n', 'tests/test_compare.py': 'def test_it(x):\n    r...es
    1 failed, 33 deselected in 0.14s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_round_tests.py 2>&1 | tail -3
Exit: 0
Output:
    ..................................                                       [100%]
    34 passed in 2.61s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k entry_point 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert 'tests/test_whole.py' not in ['tests/test_skills.py', 'tests/test_whole.py']
    E        +  where ['tests/test_skills.py', 'tests/test_whole.py'] = _picked(PosixPath('<tmp>/pytest-of-<user>/pytest-4536/test_a_process_starting_test_w0/repo'), 'scripts/entry.py')
    1 failed, 34 deselected in 0.11s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_round_tests.py 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_round_tests.py::test_a_process_starting_test_waits_for_an_entry_point
    1 failed, 34 passed in 2.67s

### Call 14

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k entry_point 2>&1 | grep -E "^E |test_round_tests.py:[0-9]+" | head -5
Exit: 0
Output:
    E       AssertionError: assert 'tests/test_whole.py' not in ['tests/test_skills.py', 'tests/test_whole.py']
    E        +  where ['tests/test_skills.py', 'tests/test_whole.py'] = _picked(PosixPath('<tmp>/pytest-of-<user>/pytest-4538/test_a_process_starting_test_w0/repo'), 'scripts/entry.py')
    tests/test_round_tests.py:337: AssertionError

### Call 15

Command:
    cat > /tmp/dbg336.py <<'EOF'
    import sys; sys.path.insert(0, "tests")
    import test_round_tests as t
    import pathlib, tempfile
    tmp = pathlib.Path(tempfile.mkdtemp())
    r = t.repo.__wrapped__(tmp) if hasattr(t.repo, "__wrapped__") else None
    EOF
    grep -n "_has_main\|starters" .sdlc/round-tests.py
Exit: 0
Output:
    521:def select_names(root: Path, names: set[str], starters: bool = False) -> list[str]:
    524:    reached command's name in an argv, and the tests that start a script, when `starters` (a
    531:    if starters or full & ({"main"} | set(found)):
    544:def _has_main(file: Path) -> bool:
    559:    starters = False
    563:        starters = starters or loose or not _has_main(root / path)
    568:    picked |= set(select_names(root, names, starters=starters))

### Call 16

Command:
    cat > /tmp/dbg336_test.py <<'EOF'
    import sys
    sys.path.insert(0, "tests")
    from test_round_tests import *  # noqa

    def test_dbg(repo):
        _commit(repo, {"scripts/entry.py": ENTRY})
        path = repo / "scripts" / "entry.py"
        path.write_text(ENTRY.replace("return 2", "return 3"), encoding="utf-8", newline="\n")
        fork = _git(repo, "merge-base", "main", "HEAD")
        print(rounds.changed_names(repo, "scripts/entry.py", fork))
        print(rounds.reach(repo, {"unreached"}), rounds.commands(repo))
        print(rounds._has_main(path))
        assert 0
    EOF
    cp /tmp/dbg336_test.py tests/test_zz_dbg.py && uv run --group dev pytest -q tests/test_zz_dbg.py 2>&1 | grep -A5 "Captured stdout call"; rm tests/test_zz_dbg.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 17

Command:
    cp /tmp/dbg336_test.py tests/test_zz_dbg.py && uv run --group dev pytest -q -p no:randomly tests/test_zz_dbg.py 2>&1 | tail -20; rm tests/test_zz_dbg.py
Exit: 0
Output:
            path.write_text(ENTRY.replace("return 2", "return 3"), encoding="utf-8", newline="\n")
    >       assert "tests/test_whole.py" not in _picked(repo, "scripts/entry.py")
    E       AssertionError: assert 'tests/test_whole.py' not in ['tests/test_skills.py', 'tests/test_whole.py']
    E        +  where ['tests/test_skills.py', 'tests/test_whole.py'] = _picked(PosixPath('<tmp>/pytest-of-<user>/pytest-4541/test_a_process_starting_test_w0/repo'), 'scripts/entry.py')

    tests/test_round_tests.py:337: AssertionError
    ___________________________________ test_dbg ___________________________________

    repo = PosixPath('<tmp>/pytest-of-<user>/pytest-4541/test_dbg0/repo')

        def test_dbg(repo):
    >       _commit(repo, {"scripts/entry.py": ENTRY})
            ^^^^^^^
    E       NameError: name '_commit' is not defined

    tests/test_zz_dbg.py:6: NameError
    =========================== short test summary info ============================
    FAILED tests/test_zz_dbg.py::test_a_process_starting_test_waits_for_an_entry_point
    FAILED tests/test_zz_dbg.py::test_dbg - NameError: name '_commit' is not defined
    2 failed, 34 passed in 2.72s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_round_tests.py 2>&1 | tail -3
Exit: 0
Output:
    ...................................                                      [100%]
    35 passed in 2.71s

### Call 19

Command:
    cp .sdlc/round-tests.py /tmp/rt336.py && python3 - <<'EOF'
    p='.sdlc/round-tests.py'; t=open(p).read()
    t=t.replace('if starters or full & ({"main"} | set(found)):','if starters or names:')
    open(p,'w').write(t)
    EOF
    uv run --group dev pytest -q tests/test_round_tests.py -k entry_point 2>&1 | tail -1; cp /tmp/rt336.py .sdlc/round-tests.py && git diff --stat
Exit: 0
Output:
    1 failed, 34 deselected in 0.23s
     .sdlc/round-tests.py      | 118 +++++++++++++++++++++++++++++++++++++++-------
     tests/test_round_tests.py | 118 ++++++++++++++++++++++++++++++++++++++++++++--
     2 files changed, 215 insertions(+), 21 deletions(-)

### Call 20

Command:
    cat > /tmp/measure336.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("rt", ".sdlc/round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    root = Path(".")
    defs = []
    for p in rt._graph_files(root):
        defs += rt.references(p.read_text(encoding="utf-8", errors="replace"))
    fan = {}
    for own, refs in defs:
        for r in refs: fan[r] = fan.get(r, 0) + 1
    for name in ["evidence_problems", "queue_order", "cmd_ready", "render_issue", "folder_ignores", "_resolve_trunk"]:
        b = rt._bounded(defs, {name})
        hubs = sorted((n, fan[n]) for n in b if fan.get(n, 0) > rt.HUB_READERS and n != name)
        picked = rt.select_names(root, {name})
        print(name, "bounded", len(b), "picked", len(picked), "hubs", hubs[:12])
    EOF
    python3 /tmp/measure336.py
Exit: 0
Output:
    evidence_problems bounded 16 picked 31 hubs []
    queue_order bounded 6 picked 24 hubs []
    cmd_ready bounded 2 picked 24 hubs []
    render_issue bounded 4 picked 24 hubs []
    folder_ignores bounded 17 picked 61 hubs []
    _resolve_trunk bounded 3 picked 48 hubs [('load_config', 76)]

### Call 21

Command:
    cat >> /tmp/measure336.py <<'EOF'
    print("----")
    tests = rt._tests(root)
    helpers = rt.runners(root)
    starters = {t for t, x in tests.items() if rt.starts_script(x, helpers)}
    print("starters", len(starters), "always-overlap", len(starters & set(rt.ALWAYS)))
    cmds = rt.commands(root)
    for name in ["evidence_problems", "queue_order", "cmd_ready", "render_issue", "folder_ignores", "_resolve_trunk"]:
        b, full = rt.reach(root, {name})
        named = {t for t, x in tests.items() if name in set(rt.WORD_RE.findall(x))}
        code = {t for t, x in tests.items() if rt.code_names(x) & b}
        run = {c for d, c in cmds.items() if d in b}
        argv = {t for t, x in tests.items() if run & rt.argv_strings(x)}
        rest = named | code | argv
        print(name, "named", len(named), "code", len(code), "argv", len(argv), "cmds", sorted(run), "non-starter non-always", len(rest - starters - set(rt.ALWAYS)), "| bounded:", sorted(b)[:20])
    EOF
    python3 /tmp/measure336.py 2>&1 | sed -n '/----/,$p'
Exit: 0
Output:
    ----
    starters 17 always-overlap 1
    evidence_problems named 4 code 14 argv 0 cmds [] non-starter non-always 9 | bounded: ['_land_task', '_land_verdicts_step', '_not_already_made', '_train_reading', 'cmd_agent', 'cmd_land_fix', 'cmd_move', 'cmd_park', 'cmd_upgrade', 'cmd_verdi
    queue_order named 1 code 6 argv 0 cmds [] non-starter non-always 2 | bounded: ['_hand_slot', '_queue_at', 'gate_queue', 'gate_queue_at', 'gate_slot', 'queue_order']
    cmd_ready named 3 code 2 argv 3 cmds ['ready'] non-starter non-always 2 | bounded: ['cli_ready', 'cmd_ready']
    render_issue named 1 code 2 argv 0 cmds [] non-starter non-always 2 | bounded: ['_step_archive', '_tracker_change', 'cmd_sync', 'render_issue']
    folder_ignores named 1 code 37 argv 49 cmds ['config', 'new', 'readiness', 'ship', 'status', 'vet'] non-starter non-always 39 | bounded: ['analyze', 'cli_config', 'cli_new', 'cli_readiness', 'cli_ship', 'cli_status', 'cli_vet', 'cmd_config'
    _resolve_trunk named 0 code 32 argv 0 cmds [] non-starter non-always 26 | bounded: ['_resolve_docs', '_resolve_trunk', 'load_config']

### Call 22

Command:
    cat > /tmp/grid336.py <<'EOF'
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("rt", ".sdlc/round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    root = Path(".")
    defs = []
    for p in rt._graph_files(root):
        defs += rt.references(p.read_text(encoding="utf-8", errors="replace"))
    tests = rt._tests(root); helpers = rt.runners(root); cmds = rt.commands(root)
    starters = {t for t, x in tests.items() if rt.starts_script(x, helpers)}
    cn = {t: rt.code_names(x) for t, x in tests.items()}
    av = {t: rt.argv_strings(x) for t, x in tests.items()}
    words = {t: set(rt.WORD_RE.findall(x)) for t, x in tests.items()}
    NAMES = ["evidence_problems", "queue_order", "cmd_ready", "render_issue", "folder_ignores", "_resolve_trunk"]
    CAP = [21, 28, 12, 14, 31, 34]
    for depth in (1, 2):
        for hub in (3, 5, 8, 10):
            row = []
            for name in NAMES:
                b = rt._bounded(defs, {name}, depth, hub)
                run = {c for d, c in cmds.items() if d in b}
                core = set(rt.ALWAYS) | {t for t in tests if name in words[t] or cn[t] & b or run & av[t]}
                e_bounded = bool(b & ({"main"} | set(cmds)))
                row.append(f"{len(core)}/{len(core | starters)}/{len(core | starters) if e_bounded else len(core)}")
            print(f"depth={depth} hub={hub}: " + "  ".join(row))
    print("caps", CAP)
    EOF
    python3 /tmp/grid336.py
Exit: 0
Output:
    depth=1 hub=3: 13/25/13  7/22/7  11/24/24  7/23/7  31/42/31  6/22/6
    depth=1 hub=5: 13/25/13  7/22/7  11/24/24  7/23/7  31/42/31  6/22/6
    depth=1 hub=8: 13/25/13  7/22/7  11/24/24  7/23/7  31/42/31  6/22/6
    depth=1 hub=10: 13/25/13  7/22/7  11/24/24  7/23/7  31/42/31  6/22/6
    depth=2 hub=3: 13/25/13  12/24/12  11/24/24  8/24/8  59/60/60  38/48/38
    depth=2 hub=5: 13/25/13  12/24/12  11/24/24  8/24/8  59/60/60  38/48/38
    depth=2 hub=8: 20/31/20  12/24/12  11/24/24  8/24/8  60/61/61  38/48/38
    depth=2 hub=10: 20/31/20  12/24/12  11/24/24  8/24/8  60/61/61  38/48/38
    caps [21, 28, 12, 14, 31, 34]

### Call 23

Command:
    git log --first-parent --format='%h %s' main | grep -E "^[0-9a-f]+ Close (32[1-9]|33[0-5])-" 
Exit: 0
Output:
    b31696f4 Close 335-change-folder-paths-ignored
    df76acfd Close 334-pin-git-call-overrides
    d6a9a742 Close 333-git-hooks-without-plugin-env
    77c8a0fd Close 332-host-commands-without-plugin-env
    9842970c Close 330-agents-shell-on-windows
    6e8755e7 Close 327-round-selector-runs-script
    50702519 Close 328-escapes-read-against-reviews
    8808a7f0 Close 326-landing-step-memo
    d47a56b8 Close 325-cases-from-base-tree
    10083026 Close 323-checks-rerun-docs
    845dd160 Close 324-test-gaps-gate-popen
    c098e006 Close 321-fast-round-gate
    a4087417 Close 322-evidence-false-stops

### Call 24

Command:
    for c in b31696f4 df76acfd d6a9a742 77c8a0fd 9842970c 6e8755e7 50702519 8808a7f0 d47a56b8 10083026 845dd160 c098e006 a4087417; do p=$(git rev-parse $c^1); slug=$(git log -1 --format=%s $c | sed 's/Close //'); for f in $(git ls-tree -r --name-only $p -- .sdlc/work/$slug/build/ | grep -E 'gate\.md$'); do v=$(git show $p:$f | grep -c 'Verdict: FAIL'); [ "$v" != 0 ] && echo "$slug $f FAILs=$v"; done; done
Exit: 1
Output:
    324-test-gaps-gate-popen .sdlc/work/324-test-gaps-gate-popen/build/land-1.gate.md FAILs=1
    322-evidence-false-stops .sdlc/work/322-evidence-false-stops/build/land-1.gate.md FAILs=1

### Call 25

Command:
    p=$(git rev-parse 77c8a0fd^1); git ls-tree -r --name-only $p -- .sdlc/work/332-host-commands-without-plugin-env/build/ | head -30; for c in b31696f4 df76acfd d6a9a742 77c8a0fd 9842970c 6e8755e7 50702519 8808a7f0 d47a56b8 10083026 845dd160 c098e006 a4087417; do p=$(git rev-parse $c^1); git grep -l -E "Verdict: (FAIL|RED)|^- Verdict|FAILED tests/" $p -- '.sdlc/work/*/build/*' 2>/dev/null | head; done
Exit: 0
Output:
    33c9facc65dae40c55e0a962f90722abbb66b881:.sdlc/work/335-change-folder-paths-ignored/build/round-1.evidence.md
    33c9facc65dae40c55e0a962f90722abbb66b881:.sdlc/work/335-change-folder-paths-ignored/build/round-2.evidence.md
    15121a8f222338f7915e023f0a0437d3ba19b96c:.sdlc/work/333-git-hooks-without-plugin-env/build/round-1.evidence.md
    6de548d6cdf3bb26107166d80fada1eab96dbe7b:.sdlc/work/332-host-commands-without-plugin-env/build/round-1.evidence.md
    6de548d6cdf3bb26107166d80fada1eab96dbe7b:.sdlc/work/332-host-commands-without-plugin-env/build/round-2.evidence.md
    0744e9d08d79f7f1aa30622197aab1329cd3481a:.sdlc/work/330-agents-shell-on-windows/build/round-1.behaviour.evidence.md
    0744e9d08d79f7f1aa30622197aab1329cd3481a:.sdlc/work/330-agents-shell-on-windows/build/round-1.evidence.md
    c8015fc554f27d511f17cccc62f59ae1030b0a72:.sdlc/work/327-round-selector-runs-script/build/round-1.evidence.md
    c6a6844acd3e1e3c6e3c686c5de327966eec0d2a:.sdlc/work/326-landing-step-memo/build/round-1.evidence.md
    42a1adb3ba5df3922230c82f67c1a85b7ae0af4a:.sdlc/work/325-cases-from-base-tree/build/round-1.evidence.md
    42a1adb3ba5df3922230c82f67c1a85b7ae0af4a:.sdlc/work/325-cases-from-base-tree/build/round-2.evidence.md
    0404297fd44b03dab40f091fa7317677c894f40e:.sdlc/work/324-test-gaps-gate-popen/build/land-1.gate.md
    0404297fd44b03dab40f091fa7317677c894f40e:.sdlc/work/324-test-gaps-gate-popen/build/land-2.behaviour.evidence.md
    0404297fd44b03dab40f091fa7317677c894f40e:.sdlc/work/324-test-gaps-gate-popen/build/round-1.evidence.md
    7a7fcc71cd8e1925653121de084d5e631b7fe9c4:.sdlc/work/321-fast-round-gate/build/round-1.behaviour.evidence.md
    7a7fcc71cd8e1925653121de084d5e631b7fe9c4:.sdlc/work/321-fast-round-gate/build/round-1.evidence.md
    7a7fcc71cd8e1925653121de084d5e631b7fe9c4:.sdlc/work/321-fast-round-gate/build/round-2.evidence.md
    db51e3c07361b25b2e7d250b8e5b71a546228e49:.sdlc/work/322-evidence-false-stops/build/land-1.gate.md
    db51e3c07361b25b2e7d250b8e5b71a546228e49:.sdlc/work/322-evidence-false-stops/build/round-1.evidence.md
    db51e3c07361b25b2e7d250b8e5b71a546228e49:.sdlc/work/322-evidence-false-stops/build/round-2.evidence.md

### Call 26

Command:
    for x in 0404297f:.sdlc/work/324-test-gaps-gate-popen/build/land-1.gate.md db51e3c0:.sdlc/work/322-evidence-false-stops/build/land-1.gate.md; do echo "=== $x"; git show $x | grep -nE "Verdict|^## |Scope|FAILED|tests/test_[a-z_]+\.py:[0-9]+" | head -30; done
Exit: 0
Output:
    === 0404297f:.sdlc/work/324-test-gaps-gate-popen/build/land-1.gate.md
    3:## Attempt 1
    5:Verdict: FAIL
    91:    tests/test_modules.py:1736: AssertionError
    93:    FAILED tests/test_modules.py::test_factory_records_reads_file_or_empty_through_one_helper
    === db51e3c0:.sdlc/work/322-evidence-false-stops/build/land-1.gate.md
    3:## Attempt 1
    5:Verdict: FAIL
    69:    tests/test_modules.py:1724: AssertionError
    90:    tests/test_windows.py:444: AssertionError
    92:    FAILED tests/test_modules.py::test_factory_records_reads_file_or_empty_through_one_helper
    93:    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_land.py]

### Call 27

Command:
    for c in b31696f4 df76acfd d6a9a742 77c8a0fd 9842970c 6e8755e7 50702519 8808a7f0 d47a56b8 10083026 845dd160 c098e006 a4087417; do p=$(git rev-parse $c^1); git grep -c -E "^## Attempt|^Verdict:" $p -- '.sdlc/work/*/build/*gate.md' ; done 2>/dev/null | sed 's/^[0-9a-f]*://' | paste - - | awk '{print}' | head -40; git show 6e8755e7^1:.sdlc/work/327-round-selector-runs-script/build/round-1.gate.md | head -12
Exit: 0
Output:
    .sdlc/work/326-landing-step-memo/build/land-1.gate.md:2	.sdlc/work/326-landing-step-memo/build/round-1.gate.md:2
    .sdlc/work/325-cases-from-base-tree/build/round-1.gate.md:2	.sdlc/work/325-cases-from-base-tree/build/round-2.gate.md:2
    .sdlc/work/323-checks-rerun-docs/build/land-1.gate.md:2	.sdlc/work/323-checks-rerun-docs/build/round-1.gate.md:2
    .sdlc/work/323-checks-rerun-docs/build/round-2.gate.md:2	.sdlc/work/324-test-gaps-gate-popen/build/land-1.gate.md:2
    .sdlc/work/324-test-gaps-gate-popen/build/land-2.gate.md:2	.sdlc/work/324-test-gaps-gate-popen/build/round-1.gate.md:2
    .sdlc/work/321-fast-round-gate/build/round-1.gate.md:2	.sdlc/work/321-fast-round-gate/build/round-2.gate.md:2
    .sdlc/work/322-evidence-false-stops/build/land-1.gate.md:2	.sdlc/work/322-evidence-false-stops/build/land-2.gate.md:2
    .sdlc/work/322-evidence-false-stops/build/round-1.gate.md:2	.sdlc/work/322-evidence-false-stops/build/round-2.gate.md:2
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./round-check.sh
    Scope: round
    Build: 9da3b121ed45b52c
    Exit: 0
    Seconds: 283.1
    Waited: 0.0
    Tree: unchanged

### Call 28

Command:
    cat > /tmp/corpus336.py <<'EOF'
    import importlib.util, subprocess
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("rt", ".sdlc/round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    root = Path(".")
    def git(*a):
        return subprocess.run(["git", *a], capture_output=True, encoding="utf-8").stdout
    defs = []
    for p in rt._graph_files(root):
        defs += rt.references(p.read_text(encoding="utf-8", errors="replace"))
    now = set().union(*(own for own, _ in defs))
    for change, commit in (("322", "db51e3c0"), ("324", "0404297f")):
        base = commit + "^"
        names, gone = set(), set()
        for path in git("diff", "--name-only", "--no-renames", base, commit).split():
            if rt.kind(path) != "script":
                continue
            diff = git("diff", "-U0", "--no-renames", "--no-color", "--no-ext-diff", base, commit, "--", path)
            before, after = [], []
            for m in rt.HUNK_RE.finditer(diff):
                a, b = int(m.group(1)), int(m.group(2) or 1)
                c, d = int(m.group(3)), int(m.group(4) or 1)
                before += range(a, a + b); after += range(c, c + d)
            o, _ = rt._touched(git("show", f"{base}:{path}"), before)
            n, _ = rt._touched(git("show", f"{commit}:{path}"), after)
            names |= o | n
        print(change, sorted(names & now), "gone:", sorted(names - now))
        print("  picked:", rt.select_names(root, names & now))
    EOF
    python3 /tmp/corpus336.py
Exit: 0
Output:
    322 ['CITED_REFUSED', 'CWD_RESET', 'MEND_CAUSE_NAMES', 'MEND_MARKERS', 'REFUSED_BEFORE_RUN', '_home_calls', '_refused', '_refused_why', 'evidence_problems'] gone: ['_stayed']
      picked: ['tests/test_adoption.py', 'tests/test_autopilot.py', 'tests/test_board.py', 'tests/test_comment_health.py', 'tests/test_defaults.py', 'tests/test_evals.py', 'tests/test_evidence_record.py', 'tests/test_factory_agent.py', 'tests/t
    324 [] gone: []
      picked: ['tests/test_defaults.py', 'tests/test_modules.py', 'tests/test_nothing_local.py', 'tests/test_skills.py', 'tests/test_suite_shape.py', 'tests/test_windows.py']

### Call 29

Command:
    grep -n "^# ------\|^def test_the_always_run_set" tests/test_round_tests.py
Exit: 0
Output:
    491:def test_the_always_run_set_always_runs(repo) -> None:
    540:# ---------------------------------------------------------------- round-check.sh (R10)
    640:# ---------------------------------------------------------------- this repo's config (R9)

### Call 30

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k "window or known_misses or no_process or docstring" 2>&1 | tail -4
Exit: 0
Output:
    tests/test_round_tests.py:595: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_round_tests.py::test_the_docstring_states_the_bounded_rules
    1 failed, 5 passed, 35 deselected in 11.95s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_round_tests.py tests/test_windows.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 75%]
    ........................................................................ [100%]
    288 passed in 21.02s

### Call 32

Command:
    cp .sdlc/round-tests.py /tmp/rt336.py && python3 - <<'EOF'
    p='.sdlc/round-tests.py'; t=open(p).read()
    t=t.replace('    tests = _tests(root)\n    picked = {p for p in ALWAYS','    _git(root, "status")\n    tests = _tests(root)\n    picked = {p for p in ALWAYS',1)
    open(p,'w').write(t)
    EOF
    uv run --group dev pytest -q tests/test_round_tests.py -k no_process 2>&1 | tail -1; cp /tmp/rt336.py .sdlc/round-tests.py; grep -c '_git(root, "status")' .sdlc/round-tests.py
Exit: 0
Output:
    1 failed, 40 deselected in 0.03s
    0

### Call 33

Command:
    uv run --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 34

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py tests/test_nothing_local.py 2>&1 | tail -2
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed in 1.55s

### Call 35

Command:
    cat >> /tmp/grid336.py <<'EOF'
    print("variants (depth 2, hub 10):")
    fan = {}
    for own, refs in defs:
        for r in refs: fan[r] = fan.get(r, 0) + 1
    for label, e_bounded, argv_hop1, drop_hubs in [
        ("spec as written", False, False, False),
        ("R4 on the bounded reach", True, False, False),
        ("+ argv quotes from hop-1 commands only", True, True, False),
        ("+ a reached hub's own tests not run", True, True, True),
    ]:
        row = []
        for name in NAMES:
            b = rt._bounded(defs, {name}, 2, 10)
            b1 = rt._bounded(defs, {name}, 1, 10)
            full = rt._reach(defs, {name})
            code_set = {n for n in b if not (drop_hubs and n != name and fan.get(n, 0) > 10)}
            run = {c for d, c in cmds.items() if d in (b1 if argv_hop1 else b)}
            core = set(rt.ALWAYS) | {t for t in tests if name in words[t] or cn[t] & code_set or run & av[t]}
            fire = (b if e_bounded else full) & ({"main"} | set(cmds))
            row.append(len(core | starters) if fire else len(core))
        print(f"  {label}: {row}")
    print("  caps:", CAP, " before:", [42, 57, 24, 29, 63, 68])
    EOF
    python3 /tmp/grid336.py | sed -n '/variants/,$p'
Exit: 0
Output:
    variants (depth 2, hub 10):
      spec as written: [32, 25, 24, 24, 61, 48]
      R4 on the bounded reach: [21, 13, 24, 8, 61, 38]
      + argv quotes from hop-1 commands only: [21, 13, 24, 8, 48, 38]
      + a reached hub's own tests not run: [21, 13, 24, 8, 48, 6]
      caps: [21, 28, 12, 14, 31, 34]  before: [42, 57, 24, 29, 63, 68]

### Call 36

Command:
    python3 /tmp/measure336.py | head -6
Exit: 0
Output:
    evidence_problems bounded 16 picked 32 hubs []
    queue_order bounded 6 picked 25 hubs []
    cmd_ready bounded 2 picked 24 hubs []
    render_issue bounded 4 picked 24 hubs []
    folder_ignores bounded 17 picked 61 hubs []
    _resolve_trunk bounded 3 picked 48 hubs [('load_config', 76)]

### Call 37

Command:
    uv run --group dev pytest -q tests/test_round_tests.py tests/test_windows.py tests/test_suite_shape.py
Exit: 0
Output:
    ........................................................................ [ 24%]
    ........................................................................ [ 49%]
    ........................................................................ [ 74%]
    ........................................................................ [ 99%]
    ..                                                                       [100%]
    290 passed in 21.07s

### Call 38

Command:
    uv run --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 39

Command:
    python3 /tmp/measure336.py
Exit: 0
Output:
    evidence_problems bounded 16 picked 32 hubs []
    queue_order bounded 6 picked 25 hubs []
    cmd_ready bounded 2 picked 24 hubs []
    render_issue bounded 4 picked 24 hubs []
    folder_ignores bounded 17 picked 61 hubs []
    _resolve_trunk bounded 3 picked 48 hubs [('load_config', 76)]
    ----
    starters 17 always-overlap 1
    evidence_problems named 5 code 14 argv 0 cmds [] non-starter non-always 10 | bounded: ['_land_task', '_land_verdicts_step', '_not_already_made', '_train_reading', 'cmd_agent', 'cmd_land_fix', 'cmd_move', 'cmd_park', 'cmd_upgrade', 'cmd_verd
    queue_order named 2 code 6 argv 0 cmds [] non-starter non-always 3 | bounded: ['_hand_slot', '_queue_at', 'gate_queue', 'gate_queue_at', 'gate_slot', 'queue_order']
    cmd_ready named 3 code 2 argv 3 cmds ['ready'] non-starter non-always 2 | bounded: ['cli_ready', 'cmd_ready']
    render_issue named 1 code 2 argv 0 cmds [] non-starter non-always 2 | bounded: ['_step_archive', '_tracker_change', 'cmd_sync', 'render_issue']
    folder_ignores named 1 code 37 argv 49 cmds ['config', 'new', 'readiness', 'ship', 'status', 'vet'] non-starter non-always 39 | bounded: ['analyze', 'cli_config', 'cli_new', 'cli_readiness', 'cli_ship', 'cli_status', 'cli_vet', 'cmd_config'
    _resolve_trunk named 0 code 32 argv 0 cmds [] non-starter non-always 26 | bounded: ['_resolve_docs', '_resolve_trunk', 'load_config']

### Call 40

Command:
    python3 /tmp/grid336.py
Exit: 0
Output:
    depth=1 hub=3: 14/26/14  8/23/8  11/24/24  7/23/7  31/42/31  6/22/6
    depth=1 hub=5: 14/26/14  8/23/8  11/24/24  7/23/7  31/42/31  6/22/6
    depth=1 hub=8: 14/26/14  8/23/8  11/24/24  7/23/7  31/42/31  6/22/6
    depth=1 hub=10: 14/26/14  8/23/8  11/24/24  7/23/7  31/42/31  6/22/6
    depth=2 hub=3: 14/26/14  13/25/13  11/24/24  8/24/8  59/60/60  38/48/38
    depth=2 hub=5: 14/26/14  13/25/13  11/24/24  8/24/8  59/60/60  38/48/38
    depth=2 hub=8: 21/32/21  13/25/13  11/24/24  8/24/8  60/61/61  38/48/38
    depth=2 hub=10: 21/32/21  13/25/13  11/24/24  8/24/8  60/61/61  38/48/38
    caps [21, 28, 12, 14, 31, 34]
    variants (depth 2, hub 10):
      spec as written: [32, 25, 24, 24, 61, 48]
      R4 on the bounded reach: [21, 13, 24, 8, 61, 38]
      + argv quotes from hop-1 commands only: [21, 13, 24, 8, 48, 38]
      + a reached hub's own tests not run: [21, 13, 24, 8, 48, 6]
      caps: [21, 28, 12, 14, 31, 34]  before: [42, 57, 24, 29, 63, 68]

## Run 2

Session: c3a66786-6ae5-4b55-b61d-6245753c2636
Task: decided

### Call 1

Command:
    cat .sdlc/work/336-round-selector-reach/decisions.md; git status --short
Exit: 0
Output:
    # Decisions

    - [x] D1 (builder round 1, blocking): R5's caps can't be met at depth 2 under R4 as worded (measured: 32, 25, 24, 24, 61, 48 against caps 21, 28, 12, 14, 31, 34). How should it go? Recommend running R4 on the bounded reach and setting R5's
      - OPTION: R4 on the bounded reach, R5 caps set to its counts (21, 13, 24, 8, 61, 38) — the biggest cut that keeps R1 and R3 as written; a change deep under a command runs the process-starting tests only at the landing
      - OPTION: keep the spec's design, R5 caps set to the measured counts (32, 25, 24, 24, 61, 48) — no new risk; `cmd_ready`, `render_issue` and `folder_ignores` barely move, so the round median falls little
      - OPTION: R4 on the bounded reach, quotes only from commands one hop away, and a hub's own readers not run (21, 13, 24, 8, 48, 6) — the most cut; changes R1 ("a hub is taken") and R3, so it needs a spec change
      - OPTION: escalate back to the spec — no cap is wrong by accident, but the build waits for a new spec
      - WHY: `cmd_ready` is a command, so no variant goes below 24 for it while rule (e) keeps its point; the caps were set before any measuring (spec-questions.md)
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
    ?? .sdlc/work/336-round-selector-reach/

### Call 2

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k entry_point 2>&1 | grep -E "^E |test_round_tests.py:[0-9]+:|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert 'tests/test_whole.py' not in ['tests/test_skills.py', 'tests/test_whole.py']
    E        +  where ['tests/test_skills.py', 'tests/test_whole.py'] = _picked(PosixPath('<tmp>/pytest-of-<user>/pytest-4561/test_a_process_starting_test_w0/repo'), 'scripts/entry.py')
    tests/test_round_tests.py:354: AssertionError
    1 failed, 40 deselected in 2.08s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k on_this_repo 2>&1 | tail -6
Exit: 0
Output:
    FAILED tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[queue_order-13]
    FAILED tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[cmd_ready-24]
    FAILED tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[render_issue-8]
    FAILED tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[folder_ignores-61]
    FAILED tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[_resolve_trunk-38]
    6 failed, 41 deselected in 25.01s

### Call 4

Command:
    grep -n "full\|def reach" .sdlc/round-tests.py
Exit: 0
Output:
    267:def reach(root: Path, names: set[str]) -> tuple[set[str], set[str]]:
    268:    """`names`' bounded reach (`_bounded()`) and their full one (`_reach()`), from one reading of
    531:    changed script with a module-level change, or no `main()`) or the full reach holds `main` or
    535:    bounded, full = reach(root, names) if names else (set(), set())
    537:    if starters or full & ({"main"} | set(found)):

### Call 5

Command:
    sed -n 265,275p .sdlc/round-tests.py && sed -n 526,540p .sdlc/round-tests.py
Exit: 0
Output:
        for path in _graph_files(root):
            defs += references(path.read_text(encoding="utf-8", errors="replace"))
        return _bounded(defs, names), _reach(defs, names)



    def select_names(root: Path, names: set[str], starters: bool = False) -> list[str]:
        """The test files to run for the script definitions `names` changed alone, with no git call:
        `ALWAYS`, the tests naming one, those reading their bounded reach in code (`reach()`) or a
        reached command's name in an argv, and the tests that start a script, when `starters` (a
        changed script with a module-level change, or no `main()`) or the full reach holds `main` or
        a command."""
        tests = _tests(root)
        picked = {p for p in ALWAYS if p in tests}
        bounded, full = reach(root, names) if names else (set(), set())
        found = commands(root)
        if starters or full & ({"main"} | set(found)):
            helpers = runners(root)
            picked |= {t for t, text in tests.items() if starts_script(text, helpers)}
        if names:

### Call 6

Command:
    python3 - <<'EOF'
    p = ".sdlc/round-tests.py"
    t = open(p, encoding="utf-8").read()
    reps = [
        ('''def reach(root: Path, names: set[str]) -> tuple[set[str], set[str]]:
        """`names`' bounded reach (`_bounded()`) and their full one (`_reach()`), from one reading of
        the scripts and the tests' helpers."""
        defs = []
        for path in _graph_files(root):
            defs += references(path.read_text(encoding="utf-8", errors="replace"))
        return _bounded(defs, names), _reach(defs, names)''',
         '''def reach(root: Path, names: set[str]) -> set[str]:
        """`names`' bounded reach (`_bounded()`), read from the scripts and the tests' helpers."""
        defs = []
        for path in _graph_files(root):
            defs += references(path.read_text(encoding="utf-8", errors="replace"))
        return _bounded(defs, names)'''),
        ('''changed script with a module-level change, or no `main()`) or the full reach holds `main` or
        a command."""''', '''changed script with a module-level change, or no `main()`) or the bounded reach holds `main`
        or a command."""'''),
        ('''    bounded, full = reach(root, names) if names else (set(), set())
        found = commands(root)
        if starters or full & ({"main"} | set(found)):''', '''    bounded = reach(root, names) if names else set()
        found = commands(root)
        if starters or bounded & ({"main"} | set(found)):'''),
        ('''script change when `main()` or a command reaches a changed definition, to a fixed point, or''',
         '''script change when `main()` or a command reaches a changed definition within the bounded
      reach, or'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:60]
        t = t.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    EOF
    sed -n 30,36p .sdlc/round-tests.py
Exit: 0
Output:
    - A changed `tests/test_*.py` runs. A test whose code starts a script as a process runs on a
      script change when `main()` or a command reaches a changed definition within the bounded
      reach, or
      when it can't tell: a changed script with a module-level change, no top-level `main()`, or
      that won't parse (`starts_script()`): it imports `uv_run`, or a `subprocess` call in it, or in a
      function of the tests' own helpers it reads, has an argv naming `--script` or a script's path,
      through the values its scope, the module or the helpers assign a name, or a loaded module's own

### Call 7

Command:
    grep -n "full\b\|_reach(" .sdlc/round-tests.py; uv run --group dev pytest -q tests/test_round_tests.py 2>&1 | grep -E "^E  +AssertionError|passed|failed" | head
Exit: 0
Output:
    264:    return _reach(defs, names)
    298:def _reach(defs: list[tuple[set[str], set[str]]], names: set[str]) -> set[str]:
    481:    return _reach(defs, starting), shared
    E       AssertionError: ['tests/test_adoption.py', 'tests/test_autopilot.py', 'tests/test_board.py', 'tests/test_comment_health.py', 'tests/test_defaults.py', 'tests/test_evals.py', ...]
    E       AssertionError: ['tests/test_archive.py', 'tests/test_defaults.py', 'tests/test_modules.py', 'tests/test_nothing_local.py', 'tests/test_round_tests.py', 'tests/test_sdlc.py', ...]
    E       AssertionError: ['tests/test_acceptance.py', 'tests/test_adoption.py', 'tests/test_archive.py', 'tests/test_autopilot.py', 'tests/test_base_ci.py', 'tests/test_board.py', ...]
    E       AssertionError: ['tests/test_archive.py', 'tests/test_autopilot.py', 'tests/test_base_ci.py', 'tests/test_board.py', 'tests/test_bugs.py', 'tests/test_cleanup.py', ...]
    4 failed, 43 passed in 30.27s

### Call 8

Command:
    cat > /tmp/count336.py <<'EOF'
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("rt", ".sdlc/round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    for n in ["evidence_problems", "queue_order", "cmd_ready", "render_issue", "folder_ignores", "_resolve_trunk"]:
        p = rt.select_names(Path("."), {n})
        print(n, len(p), "self" if "tests/test_round_tests.py" in p else "")
    EOF
    python3 /tmp/count336.py
Exit: 0
Output:
    evidence_problems 21 self
    queue_order 13 self
    cmd_ready 25 self
    render_issue 9 self
    folder_ignores 62 self
    _resolve_trunk 39 self

### Call 9

Command:
    uv run --group dev pytest -q tests/test_round_tests.py tests/test_windows.py tests/test_suite_shape.py
Exit: 0
Output:
    ........................................................................ [ 24%]
    ........................................................................ [ 48%]
    ........................................................................ [ 72%]
    ........................................................................ [ 97%]
    ........                                                                 [100%]
    296 passed in 102.05s (0:01:42)

### Call 10

Command:
    uv run --group dev pytest -q tests/test_round_tests.py --durations=8 2>&1 | tail -12
Exit: 0
Output:
    ...............................................                          [100%]
    ============================= slowest 8 durations ==============================
    12.42s call     tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[folder_ignores-61]
    11.77s call     tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[cmd_ready-24]
    11.21s call     tests/test_round_tests.py::test_a_window_failure_is_picked[322-test_modules]
    10.35s call     tests/test_round_tests.py::test_a_window_failure_is_picked[322-test_windows]
    8.31s call     tests/test_round_tests.py::test_select_names_runs_no_process
    7.76s call     tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[queue_order-13]
    7.22s call     tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[_resolve_trunk-38]
    6.59s call     tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[render_issue-8]
    47 passed in 89.48s (0:01:29)

### Call 11

Command:
    uv run --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
Exit: 1
Output:
    E501 Line too long (121 > 100)
      --> .sdlc/round-tests.py:33:101
       |
    31 |   script change when `main()` or a command is in a changed definition's bounded reach (within
    32 |   `CALLER_DEPTH`), or when it can't tell: a changed script with a module-level change, no
    33 |   top-level `main()`, or that won't parse (`starts_script()`): it imports `uv_run`, or a `subprocess` call in it, or in a
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^
    34 |   function of the tests' own helpers it reads, has an argv naming `--script` or a script's path,
    35 |   through the values its scope, the module or the helpers assign a name, or a loaded module's own
       |

    Found 1 error.

### Call 12

Command:
    python3 /tmp/count336.py
Exit: 0
Output:
    evidence_problems 21 self
    queue_order 13 self
    cmd_ready 25 self
    render_issue 9 self
    folder_ignores 62 self
    _resolve_trunk 39 self

### Call 13

Command:
    sed -n 28,42p .sdlc/round-tests.py
Exit: 0
Output:
    - A changed line outside every definition, a script that won't parse, or one git doesn't track,
      runs the tests naming the script's file name or its stem.
    - A changed `tests/test_*.py` runs. A test whose code starts a script as a process runs on a
      script change when `main()` or a command is in a changed definition's bounded reach (within
      `CALLER_DEPTH`), or when it can't tell: a changed script with a module-level change, no
      top-level `main()`, or that won't parse (`starts_script()`): it imports `uv_run`, or a
      `subprocess` call in it, or in a function of the tests' own helpers it reads, has an argv naming `--script` or a script's path,
      through the values its scope, the module or the helpers assign a name, or a loaded module's own
      path (`<module>.__file__`, or a name a script assigns its own file, `FACTORY_SCRIPT`). A test
      that won't parse counts; a docstring, a comment or an asserted string never does. An argv it
      can't read (a parameter, an unknown call's result, an alias of `subprocess.run`) starts nothing
      here; the name graph still reaches what the test calls.
    - Any other path (a skill, an agent, a doc) runs the tests naming the path, its file name, or a
      parent folder's name.
    - `ALWAYS` runs every time.

### Call 14

Command:
    uv run --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 15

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
    .......................................................................  [100%]
    1079 passed in 45.46s

### Call 16

Command:
    python3 - <<'EOF'
    p = ".sdlc/work/336-round-selector-reach/plan.md"
    t = open(p, encoding="utf-8").read()
    reps = [
     ("""- `.sdlc/round-tests.py`: new `CALLER_DEPTH`, `HUB_READERS`; new `_bounded()` beside the
      unbounded `_reach()` (kept, R4 reads it); new `reach(root, names)` giving `(bounded, full)`
      from one parse of `_graph_files()`;""",
      """- `.sdlc/round-tests.py`: new `CALLER_DEPTH`, `HUB_READERS`; new `_bounded()` beside the
      unbounded `_reach()` (kept for `callers()` and `runners()`); new `reach(root, names)` giving
      the bounded set from one parse of `_graph_files()` (as built, after D1: rule (e) reads the
      bounded reach, so the full one isn't computed);"""),
     ("""5. **R5.** (As built: measured, and the caps can't be met at depth 2 under R4 as worded; the
       bound test waits for the person's answer, raised as a blocking decision, with the counts in
       `notes.md`.) Measure""",
      """5. **R5.** (As built: the caps couldn't be met at depth 2 under R4 as worded; D1 moved R4 to
       the bounded reach and set the caps to its counts, 21, 13, 24, 8, 61, 38. The bound test
       leaves out `tests/test_round_tests.py` itself, which names all six as its data.) Measure"""),
     ("- R4: `test_a_process_starting_test_waits_for_an_entry_point`;",
      "- R4 (D1: on the bounded reach): `test_a_process_starting_test_waits_for_an_entry_point`, with a\n  command three hops up;"),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:50]
        t = t.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 17

Command:
    git diff --quiet HEAD -- round-check.sh plugins/factory scripts .sdlc/config.toml .sdlc/SDLC.md
Exit: 0
Output:
    (Bash completed with no output)

