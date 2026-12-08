# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9003b774-c96d-405d-93dd-655cdb917f2f
Task: review

### Call 1

Command:
    ls -R .sdlc/work/321-fast-round-gate && git status --short && git log --oneline -8 && git diff --stat main...HEAD
Exit: 0
Output:
     M tests/test_config_resolution.py
     M tests/test_factory_docs.py
     M tests/test_factory_gate.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_windows.py
    ?? .sdlc/round-tests.py
    ?? .sdlc/work/321-fast-round-gate/
    ?? round-check.sh
    ?? tests/test_round_tests.py
    ae1d52d6 Close 313-host-skill-cases
    c97a9847 A host declares its own skills' cases, and ship and the landing run them
    9557a43a Close 310-gate-faster
    d3a7487f The train reads git once per question, and the slow and drifted tests are pruned
    23e893be File 2026-12-08-19
    93faea67 File 2026-12-08-18
    431b017c Close 312-split-sdlc-py
    36c48af1 sdlc.py's self-contained jobs move into modules of their own

### Call 2

Command:
    git diff HEAD -- .sdlc/SDLC.md .sdlc/config.toml AGENTS.md docs/REFERENCE.md plugins/factory scripts; cat .sdlc/round-tests.py round-check.sh
Exit: 0
Output:
    --- a/.sdlc/config.toml
    +++ b/.sdlc/config.toml
    @@ -5,6 +5,9 @@
     # The whole gate: ruff, the formatter check, pytest (test_adoption's bare-repo run and
     # test_archive's fake `gh` included, so it stays offline) and `claude plugin validate --strict`.
     check = "./check.sh"
    +# A factory build round's gate: check.sh narrowed to the tests the round's diff can affect, which
    +# `.sdlc/round-tests.py` picks. The landing's tip gate, ship and CI still run check.sh in full.
    +round_check = "./round-check.sh"

     [docs]
     # The invariants live in AGENTS.md under "Invariants the tests enforce". The root CLAUDE.md only
    @@ -24,14 +27,16 @@ attribution = false

     [review]
     # Changes here get the deep review. The manifests decide what installs. The shared settings hold
    -# the permissions and attribution. The trackers touch a host's GitHub. check.sh and the workflows
    -# are the gates themselves, local and CI. Close, the push, the main lock and the factory's landing
    ...
    </persisted-output>

### Call 3

Command:
    ls .sdlc/work/321-fast-round-gate/checks.md 2>&1; grep -n "def make_repo\|def repo\b\|def _repo\|def gate_repo\|^def \|@pytest.fixture" tests/test_factory_gate.py | head -60
Exit: 0
Output:
    785:def test_fresh_resolves_what_git_can_and_stops_on_a_real_conflict(tmp_path, capsys) -> None:
    818:def test_fresh_refuses_without_its_own_sdlc(tmp_path, capsys, monkeypatch) -> None:
    838:def _second_change(root: Path, tmp_path: Path) -> Path:
    851:def test_two_gates_with_a_limit_of_one_run_one_after_the_other(tmp_path, jobs) -> None:
    903:def test_a_killed_gate_frees_its_slot(tmp_path) -> None:
    947:def test_a_factory_gate_waits_for_a_hand_gates_slot(tmp_path) -> None:
    980:def test_check_runs_the_base_branchs_command_and_exits_with_its_code(tmp_path, capfd) -> None:
    992:def test_check_refuses_and_runs_nothing(tmp_path, capfd, case) -> None:
    1011:def test_two_checks_with_one_slot_run_one_after_the_other(tmp_path) -> None:
    1040:def test_a_check_waits_for_a_gates_slot(tmp_path) -> None:
    1067:def test_a_killed_check_frees_its_slot(tmp_path) -> None:
    1099:def test_a_check_past_the_timeout_is_killed(tmp_path, capfd, monkeypatch) -> None:
    1111:def test_a_green_check_writes_nothing_and_never_clears_the_gate(tmp_path, capfd) -> None:
    1128:def test_the_builders_prompts_name_the_check_command(tmp_path, capsys) -> None:
    1163:def test_a_landing_verifiers_answer_names_its_landing_round(tmp_path) -> None:
    1181:def _cores(monkeypatch, count: int | None) -> None:
    1192:def test_the_share_divides_the_cores(monkeypatch, cores, jobs, share) -> None:
    1200:def test_the_share_falls_back_to_the_affinity_then_the_count(monkeypatch) -> None:
    1211:def test_the_gate_gives_its_check_the_share(tmp_path, capfd, monkeypatch, how) -> None:
    1237:def test_check_sees_no_marker(tmp_path, monkeypatch) -> None:

### Call 4

Command:
    S=$(mktemp -d) && echo $S && git clone -q --no-hardlinks . $S/repo && git diff HEAD --binary > $S/change.patch && git -C $S/repo apply $S/change.patch && cp round-check.sh $S/repo/ && cp .sdlc/round-tests.py $S/repo/.sdlc/ && cp tests/test_round_tests.py $S/repo/tests/ && ls -l round-check.sh $S/repo/round-check.sh && git -C $S/repo checkout -q -B main && git -C $S/repo add -A && git -C $S/repo commit -qm base && git -C $S/repo remote remove origin && git -C $S/repo status --short | head && ls $S/repo/.sdlc/work
Exit: 0
Output:
    <tmp>/tmp.mIs1I3pcwe
    -rwxr-xr-x@ 1 <term>  staff  1403  8 Dec 13:47 <tmp>/tmp.mIs1I3pcwe/repo/round-check.sh
    -rwxr-xr-x@ 1 <term>  staff  1403  8 Dec 13:13 round-check.sh
    inbox.md

### Call 5

Command:
    uv run --group dev pytest -q -n 4 -p no:cacheprovider tests/test_round_tests.py tests/test_factory_gate.py tests/test_hand_gate.py tests/test_retro.py tests/test_config_resolution.py tests/test_factory_docs.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 37%]
    ........................................................................ [ 50%]
    ........................................................................ [ 62%]
    ........................................................................ [ 75%]
    ........................................................................ [ 87%]
    .....................................................................    [100%]
    573 passed in 178.43s (0:02:58)

### Call 6

Command:
    cd <tmp>/tmp.mIs1I3pcwe/repo && git checkout -q -b 900-reopen-drafts && mkdir -p .sdlc/work/900-reopen-drafts/build && printf -- '---\nid: 900\nslug: reopen-drafts\ntier: 1\nstage: build\ncreated: 2026-12-08\n---\n\n# 900 - reopen drafts\n' > .sdlc/work/900-reopen-drafts/intent.md && echo "report" > .sdlc/work/900-reopen-drafts/build/round-1.md && printf '\nA scratch line.\n' >> docs/PROCESS.md && FORK=$(git merge-base main HEAD) && echo "--- doc"; SDLC_CHANGED=docs/PROCESS.md SDLC_FORK=$FORK uv run --quiet --script .sdlc/round-tests.py; echo "--- empty"; SDLC_CHANGED= SDLC_FORK=$FORK uv run --quiet --script .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_retro.py
    tests/test_risk.py
    tests/test_round_tests.py
    tests/test_sdlc.py
    tests/test_setup_lifecycle.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_surface.py
    tests/test_train.py
    tests/test_update.py
    tests/test_windows.py
    tests/test_work_folder.py
    --- empty
    tests/test_defaults.py
    tests/test_modules.py
    tests/test_nothing_local.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_windows.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 7

Command:
    cd <tmp>/tmp.mIs1I3pcwe/repo && git checkout -q docs/PROCESS.md && uv run --quiet --script plugins/factory/scripts/factory.py gate 900; echo "exit $?"; cat .sdlc/work/900-reopen-drafts/build/round-1.gate.md | head -20; grep -n "passed" .sdlc/work/900-reopen-drafts/build/round-1.gate.md
Exit: 0
Output:
    Verdict: PASS
    Command: ./round-check.sh
    Scope: round
    Build: b59c865c7c1d939a
    Exit: 0
    Seconds: 24.4
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
    55:    ✔ Validation passed
    95:    ✔ Validation passed
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 8

Command:
    cd <tmp>/tmp.mIs1I3pcwe && cat > probe.py <<'EOF'
    import ast, importlib.util, sys
    from pathlib import Path
    root = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("rt", root / ".sdlc/round-tests.py")
    rt = importlib.util.module_from_spec(spec); sys.dont_write_bytecode = True; spec.loader.exec_module(rt)
    defined = set()
    for p in rt._graph_files(root):
        if p.parts[-2] != "tests":
            for n in ast.parse(p.read_text()).body:
                if isinstance(n, ast.FunctionDef): defined.add(n.name)
    # test files holding an attribute call of a script function that code_names() does not see
    for t in sorted((root / "tests").glob("test_*.py")):
        text = t.read_text(); seen = rt.code_names(text)
        attrs = {n.func.attr for n in ast.walk(ast.parse(text)) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
        hidden = sorted(a for a in attrs & defined if a not in seen)
        if hidden: print(t.name, len(hidden), hidden[:6])
    EOF
    python3 probe.py repo
Exit: 0
Output:
    test_land.py 37 ['_accept_state', '_amend_plain', '_amend_record', '_case_failures', '_cases_part', '_cases_signals']
    test_metrics.py 5 ['_factory_files', 'count', 'escalation_reasons', 'newest_round', 'reasons']
    test_modules.py 30 ['_load_board', '_preview_cut', '_seed_draft', 'agent_name', 'analyze', 'capped_park']
    test_prompts.py 1 ['uncarried_text']
    test_push.py 2 ['_push', 'cmd_close']
    test_records_ledger.py 3 ['forged_records', 'ledger_line', 'record_digest']
    test_register_lands.py 4 ['_branch_register_plan', 'cmd_close', 'count', 'register_plan']
    test_registry.py 3 ['_parser', 'command', 'main']
    test_release.py 1 ['count']
    test_retro.py 45 ['_architecture', '_autonomy_text', '_cells', '_coverage', '_evidence', '_experience_text']
    test_retro_hosts.py 9 ['_lean_out', '_scrub', 'cmd_hosts', 'cmd_retro', 'host_list', 'hosts_figures']
    test_sdlc.py 4 ['cmd_close', 'count', 'reading', 'register_plan']
    test_setup_lifecycle.py 1 ['count']
    test_ship_ledger.py 2 ['autonomy_counts', 'count']
    test_surface.py 6 ['_code_read_kinds', '_code_reads', '_key_readers', '_simplicity_text', '_surface_at', 'prose_metrics']
    test_train.py 22 ['_handoff', '_lock_path', '_main_lock', '_neither_side', '_run_loop', '_run_plan']
    test_update.py 5 ['_update_cache_path', 'cmd_update', 'installed_check', 'update_line', 'update_nudge']
    test_upstream.py 7 ['_cut_host', 'host_specifics', 'upstream_diagnostics', 'upstream_info', 'upstream_render', 'upstream_send']
    test_windows.py 6 ['_evidence', '_lock_path', '_main_lock', '_msvcrt_lock', '_unlock', 'claim']
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 9

Command:
    cd <tmp>/tmp.mIs1I3pcwe && cat > probe2.py <<'EOF'
    import ast, importlib.util, sys
    from pathlib import Path
    root = Path(sys.argv[1]); sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("rt", root / ".sdlc/round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    tests = {t.name: t.read_text() for t in sorted((root / "tests").glob("test_*.py"))}
    whole = {n for n, x in tests.items() if any(w in x for w in rt.RUNS_WHOLE)} | {Path(a).name for a in rt.ALWAYS}
    words = {n: set(rt.WORD_RE.findall(x)) for n, x in tests.items()}
    code = {n: rt.code_names(x) for n, x in tests.items()}
    calls = {n: {c.func.attr for c in ast.walk(ast.parse(x)) if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute)} for n, x in tests.items()}
    for f in ["scripts/closing.py", "scripts/sdlc.py", "plugins/factory/scripts/factory.py"]:
        body = ast.parse((root / f).read_text()).body
        shown = 0
        for h in [n.name for n in body if isinstance(n, ast.FunctionDef) and n.name.startswith("_")]:
            every = rt.callers(root, {h})
            missed = [(t, sorted(calls[t] & every)[:3]) for t in tests if t not in whole
                      and h not in words[t] and not code[t] & every and calls[t] & every]
            if missed and shown < 6:
                print(f, h, missed[:4]); shown += 1
    EOF
    python3 probe2.py repo; grep -n "def sdlc\b\|def sdlc(\|sdlc = \|import_module\|def test_" repo/tests/test_cleanup.py | head; grep -n "cmd_close" repo/tests/test_cleanup.py | head -3
Exit: 0
Output:
    Command did not complete within its 400s timeout and was moved to the background (ID: b3aa55khl). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-321-fast-round-gate/9003b774-c96
    Session cwd remains <path-to-clone>/.claude/worktrees/321-fast-round-gate; directory changes made by the backgrounded command do not apply to subsequent commands.

### Call 10

Command:
    pkill -f "probe2.py repo"; cd <tmp>/tmp.mIs1I3pcwe && python3 - <<'EOF'
    p = open("probe2.py").read()
    p = p.replace('for f in ["scripts/closing.py"', '''defs = []
    for g in rt._graph_files(root):
        defs += rt.references(g.read_text())
    def callers(root, names):
        found = set(names); grew = True
        while grew:
            grew = False
            for own, refs in defs:
                if refs & found and not own <= found:
                    found |= own; grew = True
        return found
    rt.callers = callers
    for f in ["scripts/closing.py"''')
    open("probe3.py", "w").write(p)
    EOF
    python3 probe3.py repo
Exit: 0
Output:
    scripts/closing.py _msvcrt_lock [('test_registry.py', ['main'])]
    scripts/closing.py _msvcrt_unlock [('test_registry.py', ['main'])]
    scripts/closing.py _flock_lock [('test_registry.py', ['main'])]
    scripts/closing.py _flock_unlock [('test_registry.py', ['main'])]
    scripts/closing.py _inherit_lock [('test_archive.py', ['cmd_close']), ('test_cleanup.py', ['cmd_close']), ('test_push.py', ['cmd_close']), ('test_register_lands.py', ['cmd_close'])]
    scripts/closing.py _without_entry [('test_archive.py', ['cmd_close']), ('test_bugs.py', ['register_plan']), ('test_cleanup.py', ['cmd_close']), ('test_push.py', ['cmd_close'])]
    scripts/sdlc.py _config_data [('test_registry.py', ['main'])]
    scripts/sdlc.py _apply_config [('test_registry.py', ['main'])]
    scripts/sdlc.py _config_at [('test_registry.py', ['main'])]
    scripts/sdlc.py _resolve_docs [('test_registry.py', ['main'])]
    scripts/sdlc.py _resolve_trunk [('test_registry.py', ['main'])]
    scripts/sdlc.py _git [('test_registry.py', ['main'])]
    plugins/factory/scripts/factory.py _load_evidence [('test_cleanup.py', ['cmd_close']), ('test_push.py', ['cmd_close'])]
    plugins/factory/scripts/factory.py _git_class [('test_registry.py', ['main'])]
    plugins/factory/scripts/factory.py _git_forget [('test_registry.py', ['main'])]
    plugins/factory/scripts/factory.py _git_call [('test_registry.py', ['main'])]
    plugins/factory/scripts/factory.py _git [('test_registry.py', ['main'])]
    plugins/factory/scripts/factory.py _git_z [('test_cleanup.py', ['cmd_close']), ('test_push.py', ['cmd_close'])]
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 11

Command:
    cd <tmp>/tmp.mIs1I3pcwe/repo && grep -n -A14 "^def _inherit_lock" scripts/closing.py; grep -n "_inherit_lock" scripts/closing.py scripts/sdlc.py; grep -n "cmd_close\|def sdlc\|def test_.*sdlc\|_load()" tests/test_cleanup.py | head; grep -n "cmd_close" tests/test_push.py | head -3
Exit: 0
Output:
    159-    waits on this process, for the life of the process: a handed-off close is a process of its
    160-    own. Anything else is no hold. True when inherited."""
    161-    key = str(_lock_path(home))
    162-    if held != key:
    163-        return False
    164-    depth = _lock_depth()
    165-    depth[key] = max(depth.get(key, 0), 1)
    166-    return True
    167-
    168-
    169-def _without_entry(lines: list[str], start: int) -> list[str]:
    scripts/closing.py:8:`_lock_depth()`, `_inherit_lock()`, `LOCK_HELD_ENV`), and `_push()` with `_push_plan()`. This
    scripts/closing.py:155:def _inherit_lock(home: Path, held: str | None) -> bool:
    scripts/closing.py:948:    its merge runs under the parent's hold (`_inherit_lock()`), told by `LOCK_HELD_ENV`, which
    scripts/closing.py:957:    _inherit_lock(main, held)
    16:def _load():
    23:sdlc = _load()
    68:    code = sdlc.closing.cmd_close(root, ident, check_only)
    74:    code = sdlc.closing.cmd_close(where, "001", check_only)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 12

Command:
    cd <tmp>/tmp.mIs1I3pcwe/repo && python3 -c "
    from pathlib import Path
    p = Path('scripts/closing.py'); t = p.read_text()
    p.write_text(t.replace('    key = str(_lock_path(home))\n    if held != key:', '    raise RuntimeError(\"broken\")\n    key = str(_lock_path(home))\n    if held != key:', 1))
    " && git diff --stat && SDLC_CHANGED=scripts/closing.py SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py > ../picked.txt; wc -l ../picked.txt; grep -c . ../picked.txt; grep "test_cleanup\|test_push" ../picked.txt; echo "grep exit $?"
Exit: 0
Output:
     scripts/closing.py | 1 +
     1 file changed, 1 insertion(+)
          22 ../picked.txt
    22
    grep exit 1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 13

Command:
    cd <tmp>/tmp.mIs1I3pcwe/repo && uv run --group dev pytest -q -n 4 -p no:cacheprovider tests/test_cleanup.py tests/test_push.py
Exit: 1
Output:
        _inherit_lock(main, held)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    home = PosixPath('<tmp>/pytest-of-<user>/pytest-3996/popen-gw1/test_close_check_lists_what_th0/repo')
    held = None

        def _inherit_lock(home: Path, held: str | None) -> bool:
            """The hold a parent process passed down: with `held` naming this repo's lock file (the
            value of `LOCK_HELD_ENV`, popped by the caller before any other process starts), every
            `_main_lock()` of this thread nests on it and takes no OS lock, since the parent holds it and
            waits on this process, for the life of the process: a handed-off close is a process of its
            own. Anything else is no hold. True when inherited."""
    >       raise RuntimeError("broken")
    E       RuntimeError: broken

    <tmp>/tmp.mIs1I3pcwe/repo/scripts/closing.py:161: RuntimeError
    _________________ test_a_change_cannot_turn_on_its_own_cleanup _________________
    [gw2] darwin -- Python 3.12.12 <tmp>/tmp.mIs1I3pcwe/repo/.venv/bin/python

    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-3996/pope

### Call 14

Command:
    cd <tmp>/tmp.mIs1I3pcwe/repo && uv run --quiet --script plugins/factory/scripts/factory.py gate 900; echo "exit $?"; grep -n "passed\|failed\|^Seconds\|^FAILED\|Would reformat" .sdlc/work/900-reopen-drafts/build/round-1.gate.md | tail -15; grep -n "attrs = " .sdlc/round-tests.py; grep -n "sdlc\.factory_records\.pipeline_counts\|= sdlc\.factory_records\." scripts/retro.py | head -3
Exit: 0
Output:
      "verdict": "FAIL",
      "exit": "1",
      "seconds": 267.7,
      "waited": 0.0,
      "slot": 0,
      "tree": "unchanged",
      "scope": "round",
      "to": ".sdlc/work/900-reopen-drafts/build/round-1.gate.md"
    }
    exit 1
    10:Seconds: 24.4
    55:    ✔ Validation passed
    95:    ✔ Validation passed
    104:Seconds: 267.7
    189:    64 failed, 1818 passed, 1 skipped, 3 warnings in 264.74s (0:04:24)
    201:        attrs = {n.attr for n in ast.walk(node) if isinstance(n, ast.Attribute)
    1023:        counts = sdlc.factory_records.autonomy_counts(*_records_at(home, rec))
    1167:                counts = sdlc.factory_records.spec_counts(show, listing)
    1260:    counts = sdlc.factory_records.pipeline_counts
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 15

Command:
    cd <tmp>/tmp.mIs1I3pcwe/repo && git diff --stat && SDLC_CHANGED=scripts/closing.py SDLC_FORK=main uv run --quiet --script .sdlc/round-tests.py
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
    tests/test_nothing_local.py
    tests/test_readiness.py
    tests/test_resolve.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_train.py
    tests/test_update.py
    tests/test_upstream.py
    tests/test_windows.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 16

Command:
    cd <tmp>/tmp.mIs1I3pcwe/repo && uv run --quiet --group dev pytest -q -n 4 -p no:cacheprovider --tb=no tests/test_cleanup.py tests/test_push.py
Exit: 1
Output:
    =========================== short test summary info ============================
    FAILED tests/test_cleanup.py::test_off_by_default_hands_over_and_runs_nothing
    FAILED tests/test_cleanup.py::test_a_failed_step_never_reaches_the_cleanup - ...
    FAILED tests/test_cleanup.py::test_a_failed_cleanup_never_fails_the_close - R...
    FAILED tests/test_cleanup.py::test_runs_last_after_the_worktree_and_branch_are_gone
    FAILED tests/test_cleanup.py::test_check_names_the_command_and_runs_nothing
    FAILED tests/test_cleanup.py::test_a_close_that_keeps_its_worktree_never_reaches_it
    FAILED tests/test_cleanup.py::test_a_hung_cleanup_times_out_and_the_close_stands
    FAILED tests/test_cleanup.py::test_a_leading_bang_is_stripped - RuntimeError:...
    FAILED tests/test_cleanup.py::test_a_dropped_change_runs_it_too - RuntimeErro...
    FAILED tests/test_cleanup.py::test_after_the_merge_only_the_start_ref_s_config_counts
    FAILED tests/test_push.py::test_close_without_push_leaves_the_remote_and_nudges
    FAILED tests/test_push.py::test_close_check_lists_what_the_push_would_send - ...
    FAILED tests/test_cleanup.py::test_a_change_cannot_turn_on_its_own_cleanup - ...
    FAILED tests/test_push.py::test_a_dropped_change_s_plan_lists_what_main_holds_past_its_branch
    FAILED tests/test_push.py::test_close_pushes_main_as_its_last_step - RuntimeE...
    FAILED tests/test_push.py::test_a_rerun_never_calls_a_written_close_commit_new
    FAILED tests/test_push.py::test_close_with_no_remote_says_why_it_doesnt_push
    FAILED tests/test_push.py::test_a_refused_push_never_fails_the_close - Runtim...
    18 failed, 15 passed in 22.02s

### Call 17

Command:
    cd <tmp>/tmp.mIs1I3pcwe/repo && git checkout -q scripts/closing.py && uv run --quiet --script plugins/factory/scripts/factory.py gate 900
Exit: 0
Output:
    {
      "change": "900-reopen-drafts",
      "round": 1,
      "attempt": 3,
      "verdict": "PASS",
      "exit": "0",
      "seconds": 15.5,
      "waited": 0.0,
      "slot": 0,
      "tree": "unchanged",
      "scope": "round",
      "to": ".sdlc/work/900-reopen-drafts/build/round-1.gate.md"
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/321-fast-round-gate

### Call 18

Command:
    git status --short && pgrep -fl "probe2.py" 
Exit: 1
Output:
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/factory_records.py
     M scripts/retro.py
     M scripts/sdlc.py
     M tests/test_config_resolution.py
     M tests/test_factory_docs.py
     M tests/test_factory_gate.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_windows.py
    ?? .sdlc/round-tests.py
    ?? .sdlc/work/321-fast-round-gate/
    ?? round-check.sh
    ?? tests/test_round_tests.py

