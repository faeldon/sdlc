# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9d1d2654-8bf9-4972-b71c-998a4b5f2976
Task: build

### Call 1

Command:
    ls .sdlc/work/348-round-gate-narrower && cat .sdlc/work/348-round-gate-narrower/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Lower `CALLER_DEPTH` or `HUB_READERS`.** Neither was the cause on a `retro.py` change, and both would narrow what a real code change reaches.
    - **Treat a docstring-only edit as no change (`ALWAYS` alone).** `test_holding.py`, `test_factory_loop.py` and `test_host_cases.py` assert on function docstrings, so they must still run (R9).
    - **Compare token streams to skip comments.** The AST comparison also ignores formatting and handles docstrings in one step, and ruff still runs on every changed file in `round-check.sh`.
    - **More gate slots, or marking the train tests slow and skipping them in rounds.** That treats the cost and hides coverage a change that reaches the train needs.

    ## Verification

    Unattended, which plan.md's Tests section implements:

    - `uv run --group dev pytest tests/test_round_tests.py -q`: every test passes, R1–R14's new tests included.
    - `./check.sh`: green. Ruff, the formatter check, the full suite and both `claude plugin validate --strict`.
    - `SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py`: prints `ALWAYS` plus only files naming `REFERENCE.md` or listing it. None of `test_train.py`, `test_land.py`, `test_archi
    - The plan records the R12 count for `cmd_verdicts` and the R6 definition's picks as the figures the intent asked for, next to today's 51 of 73.

    The person's, after landing: the next factory rounds on a `retro.py` or docs change in this repo show a gate attempt well under the 20–22 minutes 341–344 took, in its `build/round-<N>.gate.md`.

    ?? .sdlc/work/348-round-gate-narrower/
    9f20a037 Close 341-retro-intent-titles
    328b87d1 A retrospective's proposed intent titles are recorded and followed through
    2cde6b2e Close 340-test-helper-tidies

### Call 2

Command:
    wc -l .sdlc/round-tests.py tests/test_round_tests.py round-check.sh && cat round-check.sh && ls .sdlc/work/348-round-gate-narrower/runs
Exit: 0
Output:
    # The tests `.sdlc/round-tests.py` picks for the changed paths, the always-run set among them, or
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
    builder.sessions
    costs.jsonl
    held.md
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

### Call 3

Command:
    cat .sdlc/work/348-round-gate-narrower/runs/held.md | head -30; grep -n "_spec_band\|^def main\|__name__" scripts/retro.py | head; grep -n "def _load\|_load_module\|spec_from_file_location\|^[a-z_]* = _\w*(\|^[a-z_]* = load" scripts/sdlc.py plugins/factory/scripts/*.py scripts/retro.py | head -60
Exit: 0
Output:
    plugins/factory/scripts/factory.py:160:evidence = _load_evidence()
    plugins/factory/scripts/factory.py:780:def _load_config(root: Path, text: str | None) -> tuple[dict, list[str]]:
    plugins/factory/scripts/factory.py:9823:def _load_landing():
    plugins/factory/scripts/factory.py:9827:    spec = importlib.util.spec_from_file_location(
    plugins/factory/scripts/factory.py:9836:landing = _load_landing()
    plugins/factory/scripts/factory.py:9839:def _load_run_state():
    plugins/factory/scripts/factory.py:9843:    spec = importlib.util.spec_from_file_location(
    plugins/factory/scripts/factory.py:9852:run_state = _load_run_state()
    plugins/factory/scripts/factory.py:9855:def _load_parking():
    plugins/factory/scripts/factory.py:9860:    spec = importlib.util.spec_from_file_location(
    plugins/factory/scripts/factory.py:9869:parking = _load_parking()
    plugins/factory/scripts/factory.py:9872:def _load_holding():
    plugins/factory/scripts/factory.py:9877:    spec = importlib.util.spec_from_file_location(
    plugins/factory/scripts/factory.py:9886:holding = _load_holding()
    plugins/factory/scripts/factory.py:9889:def _load_autopilot():
    plugins/factory/scripts/factory.py:9893:    spec = importlib.util.spec_from_file_location(
    plugins/factory/scripts/factory.py:9902:autopilot = _load_autopilot()
    scripts/retro.py:119:def _load_indicators():
    scripts/retro.py:122:    spec = importlib.util.spec_from_file_location(
    scripts/retro.py:130:indicators = _load_indicators()

### Call 4

Command:
    sed -n 8325,8460p scripts/sdlc.py; sed -n 115,131p scripts/retro.py; sed -n 7025,7040p scripts/sdlc.py; ls scripts plugins/factory/scripts
Exit: 0
Output:
    evidence.py
    factory.py
    holding.py
    landing.py
    parking.py
    run_state.py

    scripts:
    board.html
    board.py
    ci_reading.py
    closing.py
    factory_records.py
    indicators.py
    metrics.py
    retro.py
    sdlc.py
    trackers
    updates.py
    upstream.py

### Call 5

Command:
    mkdir -p /tmp/probe348 && cat > /tmp/probe348/probe.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    ROOT = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("rt", ROOT / ".sdlc/round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    import subprocess
    fork = subprocess.run(["git","-C",str(ROOT),"rev-parse","HEAD"],capture_output=True,text=True).stdout.strip()
    print("tests total", len(rt._tests(ROOT)))
    p = rt.select(ROOT, ["docs/REFERENCE.md"], fork); print("REFERENCE", len(p), p)
    p = rt.select_names(ROOT, {"cmd_verdicts"}, starters=False); print("cmd_verdicts names", len(p))
    b = rt.reach(ROOT, {"_spec_band"}); print("spec_band reach", sorted(b))
    cmds = set(rt.commands(ROOT)); print("reach has cmd/main", b & (cmds|{"main"}))
    p = rt.select_names(ROOT, {"_spec_band"}, starters=True); print("spec_band starters", len(p), [x for x in p if "train" in x or "land" in x])
    p = rt.select_names(ROOT, {"_spec_band"}, starters=False); print("spec_band nostart", len(p), p)
    EOF
    cd <path-to-clone>/.claude/worktrees/348-round-gate-narrower && python3 -I /tmp/probe348/probe.py "$PWD"
Exit: 1
Output:
    tests total 74
    REFERENCE 45 ['tests/test_adoption.py', 'tests/test_archive.py', 'tests/test_autopilot.py', 'tests/test_base_ci.py', 'tests/test_board.py', 'tests/test_board_browser.py', 'tests/test_bugs.py', 'tests/test_config_resolution.py', 'tests/test_
    Traceback (most recent call last):
      File "/tmp/probe348/probe.py", line 10, in <module>
        p = rt.select_names(ROOT, {"cmd_verdicts"}, starters=False); print("cmd_verdicts names", len(p))
      File "<path-to-clone>/.claude/worktrees/348-round-gate-narrower/.sdlc/round-tests.py", line 526, in select_names
        bounded = reach(root, names) if names else set()
      File "<path-to-clone>/.claude/worktrees/348-round-gate-narrower/.sdlc/round-tests.py", line 263, in reach
        defs += references(path.read_text(encoding="utf-8", errors="replace"))
      File "<path-to-clone>/.claude/worktrees/348-round-gate-narrower/.sdlc/round-tests.py", line 214, in references
        own = _defined(node)
      File "<path-to-clone>/.claude/worktrees/348-round-gate-narrower/.sdlc/round-tests.py", line 107, in _defined
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
    TypeError: unsupported operand type(s) for |: 'type' and 'type'

### Call 6

Command:
    uv run --quiet --group dev python -I /tmp/probe348/probe.py "$PWD" 2>&1 | tail -6
Exit: 0
Output:
    REFERENCE 45 ['tests/test_adoption.py', 'tests/test_archive.py', 'tests/test_autopilot.py', 'tests/test_base_ci.py', 'tests/test_board.py', 'tests/test_board_browser.py', 'tests/test_bugs.py', 'tests/test_config_resolution.py', 'tests/test_
    cmd_verdicts names 34
    spec_band reach ['_spec_band', 'report_figures', 'spec_view']
    reach has cmd/main set()
    spec_band starters 22 ['tests/test_land.py', 'tests/test_train.py']
    spec_band nostart 7 ['tests/test_defaults.py', 'tests/test_modules.py', 'tests/test_nothing_local.py', 'tests/test_retro.py', 'tests/test_skills.py', 'tests/test_suite_shape.py', 'tests/test_windows.py']

### Call 7

Command:
    grep -n "__doc__\|getdoc\b" scripts/*.py scripts/trackers/*.py plugins/factory/scripts/*.py .sdlc/*.py tests/*.py | grep -v "^tests/test_" ; echo ---; grep -ln "__doc__\|getdoc\|getsource\|getcomments\|get_docstring" tests/test_*.py; echo ---; grep -n "def cmd_retro\b" -A30 scripts/sdlc.py | grep -o "retro\.\w*" | sort -u
Exit: 0
Output:
    ---
    tests/test_factory_loop.py
    tests/test_hand_gate.py
    tests/test_holding.py
    tests/test_host_cases.py
    tests/test_land.py
    tests/test_metrics.py
    tests/test_modules.py
    tests/test_nits.py
    tests/test_registry.py
    tests/test_round_tests.py
    tests/test_train.py
    tests/test_windows.py
    ---

### Call 8

Command:
    grep -n "__doc__\|getdoc\|getsource\|getcomments\|get_docstring" tests/test_*.py | grep -v test_round_tests; echo ---; grep -lw cmd_verdicts tests/test_*.py; echo ---; grep -ln "factory.py\|FACTORY" tests/test_*.py | xargs grep -ln "read_text\|open(" 
Exit: 0
Output:
    tests/test_gate_queue.py
    tests/test_hand_gate.py
    tests/test_holding.py
    tests/test_host_cases.py
    tests/test_indicators.py
    tests/test_land.py
    tests/test_metrics.py
    tests/test_modules.py
    tests/test_next_up.py
    tests/test_preflight.py
    tests/test_prompts.py
    tests/test_records_ledger.py
    tests/test_registry.py
    tests/test_retro.py
    tests/test_ship_ledger.py
    tests/test_skills.py
    tests/test_surface.py
    tests/test_train.py
    tests/test_windows.py
    tests/test_work_folder.py

### Call 9

Command:
    grep -nE "\.(r?glob|iterdir)\(|os\.(listdir|scandir|walk)\(" tests/*.py | grep -v test_round_tests | head -80; grep -nE "^[A-Z_]+ = .*__file__" tests/*.py | head -40
Exit: 0
Output:
    tests/test_adoption.py:544:PLUGIN = Path(__file__).resolve().parents[1]
    tests/test_bugs.py:19:ROOT = Path(__file__).resolve().parents[1]
    tests/test_decision_alternatives.py:13:ROOT = Path(__file__).resolve().parents[1]
    tests/test_board_browser.py:19:ROOT = Path(__file__).resolve().parent.parent
    tests/test_config_resolution.py:17:ROOT = Path(__file__).resolve().parents[1]
    tests/test_cleanup.py:13:ROOT = Path(__file__).resolve().parents[1]
    tests/test_evals.py:22:ROOT = Path(__file__).resolve().parents[1]
    tests/test_evals.py:368:NO_GIT = Path(__file__).parent / "fixtures" / "eval-trace-no-git.jsonl"
    tests/test_evidence_record.py:19:STREAM = Path(__file__).resolve().parent / "fixtures" / "stream-bash-calls.jsonl"
    tests/test_evidence_record.py:20:SCRIPTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "scripts"
    tests/test_evidence_record.py:121:POWERSHELL = Path(__file__).resolve().parent / "fixtures" / "stream-powershell-calls.jsonl"
    tests/test_evidence_record.py:809:AGENTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "agents"
    tests/test_evidence_record.py:835:FIXTURES = Path(__file__).resolve().parent / "fixtures"
    tests/test_defaults.py:24:ROOT = Path(__file__).resolve().parents[1]
    tests/test_evidence.py:11:ROOT = Path(__file__).resolve().parents[1]
    tests/test_folder_ignores.py:15:ROOT = Path(__file__).resolve().parents[1]
    tests/test_feature_map.py:17:ROOT = Path(__file__).resolve().parents[1]
    tests/test_hand_gate.py:25:ROOT = Path(__file__).resolve().parents[1]
    tests/test_indicators.py:15:ROOT = Path(__file__).resolve().parents[1]
    tests/test_holding.py:1170:PLUGIN = Path(__file__).resolve().parents[1]

### Call 10

Command:
    sed -n 30,45p tests/test_host_cases.py; sed -n 3505,3516p tests/test_board.py
Exit: 0
Output:
    kind = sys.argv[1]
    entry = {"kind": kind, "argv": sys.argv[2:], "cwd": Path.cwd().resolve().as_posix(),
             "files": sorted(os.listdir("."))}
    if kind == "run":
        entry["scope_json"] = (Path(sys.argv[-1]) / "scope.json").is_file()
    with open(os.environ["FAKE_LOG"], "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\\n")
    if os.environ.get("FAKE_WRITE"):
        _status(repo, monkeypatch, capsys)


    @pytest.mark.portable
    def test_nothing_names_a_retired_status_section() -> None:
        """151 R12: every reader of `status`'s sections reads the board's states."""
        retired = ("■ What needs me", "Ready to close", "■ Open changes")
        for top in ("skills", "plugins", "docs", "scripts"):
            for path in (ROOT / top).rglob("*"):
                if not path.is_file() or path.suffix not in (".md", ".py", ".html", ".toml", ".json"):
                    continue
                text = path.read_text(encoding="utf-8", errors="replace")

### Call 11

Command:
    grep -n '@command("retro' -A25 scripts/sdlc.py | grep -n "retro\.\|def " | head; for f in scripts/*.py scripts/trackers/*.py plugins/factory/scripts/*.py .sdlc/*.py; do printf "%s main=%s name=%s\n" $f "$(grep -c '^def main' $f)" "$(grep -c '^if __name__' $f)"; done
Exit: 0
Output:
    scripts/factory_records.py main=0 name=0
    scripts/indicators.py main=0 name=0
    scripts/metrics.py main=0 name=0
    scripts/retro.py main=0 name=0
    scripts/sdlc.py main=2 name=1
    scripts/updates.py main=0 name=0
    scripts/upstream.py main=0 name=0
    scripts/trackers/command.py main=0 name=0
    scripts/trackers/github.py main=0 name=0
    plugins/factory/scripts/autopilot.py main=0 name=0
    plugins/factory/scripts/evidence.py main=0 name=0
    plugins/factory/scripts/factory.py main=2 name=1
    plugins/factory/scripts/holding.py main=0 name=0
    plugins/factory/scripts/landing.py main=0 name=0
    plugins/factory/scripts/parking.py main=0 name=0
    plugins/factory/scripts/run_state.py main=0 name=0
    .sdlc/comment-health.py main=1 name=1
    .sdlc/evidence.py main=1 name=1
    .sdlc/function-heat.py main=1 name=1
    .sdlc/round-tests.py main=1 name=1

### Call 12

Command:
    grep -n 'command("retro' scripts/sdlc.py; grep -n "^def cmd_retro\b" -A40 scripts/sdlc.py | grep -o "retro\.[a-z_]*" | sort -u
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    grep -n '"retro"' scripts/sdlc.py | head -5; grep -n "def cmd_retro" scripts/*.py
Exit: 0
Output:
    141:    "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "board",
    327:    "retro": {
    731:    if cfg["retro"]["evidence"] and product is None:
    772:        "retro": cfg["retro"],
    8474:    "retro",
    scripts/retro.py:5326:def cmd_retro(
    scripts/retro.py:5376:def cmd_retro_commit(root: Path, today: date | None = None) -> int:

### Call 14

Command:
    sed -n 8465,8490p scripts/sdlc.py; grep -n "cmd_retro\b" scripts/sdlc.py | head; sed -n 5326,5375p scripts/retro.py | grep -oE "\b[a-z_]+\(" | sort -u | head -30
Exit: 0
Output:
    8485:    return retro.cmd_retro(root, args.metrics, args.report, args.insights)
    _draft_answers(
    _draft_experience(
    _lean_out(
    append(
    cmd_retro(
    dumps(
    hosts_figures(
    items(
    join(
    kept(
    load_config(
    main_root(
    parse_entries(
    print(
    register_drift(
    retro_insights(
    retro_report(
    retro(
    today(

### Call 15

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k "text_path or top_level or skill_folder or folder_listing or reference_edit" 2>&1 | tail -15
Exit: 0
Output:
        def test_a_reference_edit_on_this_repo_is_bounded() -> None:
            """348 R4: a `docs/REFERENCE.md` edit picks only `ALWAYS`, the files naming it, and those
            listing it; none of the landing tests unless it names `REFERENCE.md`."""
            path = "docs/REFERENCE.md"
            tests = rounds._tests(ROOT)
    >       shared = rounds.shared_assigned(ROOT)
                     ^^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'sdlc_round_tests_test' has no attribute 'shared_assigned'

    tests/test_round_tests.py:703: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_round_tests.py::test_a_top_level_folder_name_selects_nothing
    FAILED tests/test_round_tests.py::test_a_folder_listing_selects_the_files_it_lists
    FAILED tests/test_round_tests.py::test_a_reference_edit_on_this_repo_is_bounded
    3 failed, 2 passed, 47 deselected in 0.65s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k "text_path or top_level or skill_folder or folder_listing or reference_edit" 2>&1 | tail -15
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 47 deselected in 2.91s

### Call 17

Command:
    cat > /tmp/probe348/ref.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    ROOT = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("rt", ROOT / ".sdlc/round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    tests = rt._tests(ROOT); shared = rt.shared_assigned(ROOT)
    for path in sys.argv[2:]:
        p = rt.select(ROOT, [path], "HEAD")
        print(path, len(p))
        for t in p:
            why = "always" if t in rt.ALWAYS else "named" if any(rt._names(tests[t], n) for n in [path, Path(path).name, *rt._inner(path)]) else "lists"
            print("  ", t, why)
    EOF
    uv run --quiet --group dev python -I /tmp/probe348/ref.py "$PWD" docs/REFERENCE.md
Exit: 0
Output:
    docs/REFERENCE.md 19
       tests/test_board.py lists
       tests/test_config_resolution.py named
       tests/test_defaults.py always
       tests/test_factory_docs.py named
       tests/test_factory_seed.py named
       tests/test_feature_map.py named
       tests/test_findings.py named
       tests/test_holding.py named
       tests/test_host_cases.py named
       tests/test_modules.py always
       tests/test_nits.py named
       tests/test_nothing_local.py always
       tests/test_release.py named
       tests/test_retro.py named
       tests/test_round_tests.py named
       tests/test_skills.py always
       tests/test_suite_shape.py always
       tests/test_update.py named
       tests/test_windows.py always

### Call 18

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k "bound or retro_leaf" 2>&1 | tail -8
Exit: 0
Output:
    E       AttributeError: module 'sdlc_round_tests_test' has no attribute 'bound_modules'

    tests/test_round_tests.py:794: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_round_tests.py::test_a_bound_module_waits_for_its_reach - A...
    FAILED tests/test_round_tests.py::test_this_repos_bound_modules - AttributeEr...
    FAILED tests/test_round_tests.py::test_a_retro_leaf_skips_the_landing_tests
    3 failed, 10 passed, 43 deselected in 30.38s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k "bound or retro_leaf or entry_point" 2>&1 | tail -8
Exit: 0
Output:
    ..............                                                           [100%]
    14 passed, 42 deselected in 86.41s (0:01:26)

### Call 20

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k "loose_comment" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_round_tests.py:308: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_round_tests.py::test_a_loose_comment_is_no_module_change - ...
    1 failed, 56 deselected in 0.43s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k "loose_comment or module_level or wont_parse or entry_point or deleted" 2>&1 | tail -5
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 52 deselected in 1.68s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k "docstring or prose or no_process" 2>&1 | tail -10
Exit: 0
Output:
    tests/test_round_tests.py:922: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_round_tests.py::test_a_docstring_edit_skips_the_callers - A...
    FAILED tests/test_round_tests.py::test_a_docstring_reader_still_runs - Assert...
    FAILED tests/test_round_tests.py::test_a_live_docstring_read_disables_prose
    FAILED tests/test_round_tests.py::test_this_repos_scripts_read_no_docstring
    FAILED tests/test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded
    FAILED tests/test_round_tests.py::test_select_names_runs_no_process - TypeErr...
    6 failed, 2 passed, 55 deselected in 9.71s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k "docstring or prose or no_process" 2>&1 | tail -10
Exit: 0
Output:
            assert set(rounds.ALWAYS) <= picked and "tests/test_factory_loop.py" in picked
    >       assert len(picked) <= PROSE_CAP, sorted(picked)
    E       AssertionError: ['tests/test_autopilot.py', 'tests/test_board.py', 'tests/test_defaults.py', 'tests/test_evidence_record.py', 'tests/test_factory_agent.py', 'tests/test_factory_depth.py', ...]
    E       assert 22 <= 20
    E        +  where 22 = len({'tests/test_autopilot.py', 'tests/test_board.py', 'tests/test_defaults.py', 'tests/test_evidence_record.py', 'tests/test_factory_agent.py', 'tests/test_factory_depth.py', ...})

    tests/test_round_tests.py:910: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded
    1 failed, 7 passed, 55 deselected in 24.14s

### Call 24

Command:
    cat > /tmp/probe348/prose.py <<'EOF'
    import importlib.util, sys, ast
    from pathlib import Path
    ROOT = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("rt", ROOT / ".sdlc/round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    tests = rt._tests(ROOT); shared = rt.shared_assigned(ROOT)
    held = {"factory.py"}
    for t, text in tests.items():
        named = bool(set(rt.WORD_RE.findall(text)) & {"cmd_verdicts"})
        if t in rt.ALWAYS or named or rt.reads_doc(text, held, shared):
            tree = ast.parse(text)
            why = []
            if t in rt.ALWAYS: why.append("always")
            if named: why.append("named")
            if any(isinstance(n, ast.Attribute) and n.attr=="__doc__" for n in ast.walk(tree)): why.append("__doc__")
            for call, assigned in rt._scoped_calls(tree, shared):
                nm = rt._call_name(call)
                if nm in rt.DOC_CALLS: why.append(nm)
                elif nm in rt.READ_CALLS and isinstance(call.func, ast.Attribute):
                    for s in rt._strings(call.func.value, assigned):
                        p = Path(s)
                        if p.name in held or (s.startswith("scripts/") and p.stem in {"__file__", *shared[rt.SELF_KEY]}):
                            why.append(f"read:{s}:{ast.unparse(call)[:60]}")
                elif nm == "open" and isinstance(call.func, ast.Name) and call.args:
                    for s in rt._strings(call.args[0], assigned):
                        p = Path(s)
                        if p.name in held or (s.startswith("scripts/") and p.stem in {"__file__", *shared[rt.SELF_KEY]}):
                            why.append(f"open:{s}")
            print(t, sorted(set(why))[:4])
    EOF
    uv run --quiet --group dev python -I /tmp/probe348/prose.py "$PWD"
Exit: 0
Output:
    tests/test_evidence_record.py ['named']
    tests/test_factory_agent.py ["read:plugins/factory/scripts/factory.py:FACTORY_PY.read_text(encoding='utf-8')"]
    tests/test_factory_depth.py ['named']
    tests/test_factory_loop.py ['getdoc', 'getsource', 'named']
    tests/test_factory_park.py ['named']
    tests/test_hand_gate.py ['get_docstring', "read:scripts/__file__.py:Path(module.__file__).read_text(encoding='utf-8')"]
    tests/test_holding.py ['__doc__']
    tests/test_host_cases.py ['__doc__']
    tests/test_land.py ['getsource', "read:scripts/__file__.py:p.read_text(encoding='utf-8')"]
    tests/test_metrics.py ['__doc__']
    tests/test_modules.py ['always', 'get_docstring', 'named']
    tests/test_nits.py ['getsource']
    tests/test_nothing_local.py ['always']
    tests/test_registry.py ['get_docstring']
    tests/test_round_tests.py ['__doc__', 'named']
    tests/test_skills.py ['always', "read:plugins/factory/scripts/factory.py:(FACTORY / 'scripts' / 'factory.py').read_text('utf-8')", "read:plugins/factory/scripts/factory.py:(ROOT / rel).read_text(encoding='utf-8')", "read:plugins/factory/scr
    tests/test_suite_shape.py ['always']
    tests/test_surface.py ["read:plugins/factory/scripts/factory.py:factory.read_text(encoding='utf-8')"]
    tests/test_train.py ['getsource']
    tests/test_windows.py ['always', 'get_docstring', "read:plugins/factory/scripts/factory.py:script.read_text(encoding='utf-8')"]

### Call 25

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k "docstring_states" 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_round_tests.py::test_the_docstring_states_the_bounded_rules
    1 failed, 62 deselected in 0.15s

### Call 26

Command:
    uv run --group dev pytest -q -n auto tests/test_round_tests.py 2>&1 | tail -3
Exit: 0
Output:
    ...............................................................          [100%]
    63 passed in 25.31s

### Call 27

Command:
    uv run --quiet --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --quiet --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
Exit: 1
Output:
    368 |     neither the tests naming the script nor those that start one; a module docstring still is,
    369 |     and so is a line of the PEP 723 block or the `#!` line, which change how the script runs."""
    370 |     _edit(repo, "    return LIMIT\n\n\ndef caller", "    return LIMIT\n\n\n# A loose note.\n\n\ndef caller")
        |                                                                                                     ^^^^^^^^
    371 |     picked = _picked(repo, "scripts/app.py")
    372 |     assert "tests/test_by_file.py" not in picked and "tests/test_whole.py" not in picked, picked
        |

    E501 Line too long (101 > 100)
       --> tests/test_round_tests.py:857:101
        |
    855 |         text = tests[test]
    856 |         assert (
    857 |             test in rounds.ALWAYS or rounds._names(text, path) or rounds._names(text, "REFERENCE.md")
        |                                                                                                     ^
    858 |             or rounds.lists(text, path, shared)
    859 |         ), test  # fmt: skip
        |

    Found 7 errors.

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/round-tests.py"); t = p.read_text()
    reps = [
    ("""        if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
                if isinstance(body[0].value.value, str):
                    n.body = body[1:]""",
    """        first = body[0] if body and isinstance(body[0], ast.Expr) else None
            if first and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
                n.body = body[1:]"""),
    ("""        picked |= {t for t, text in tests.items()
                       if set(WORD_RE.findall(text)) & prose or reads_doc(text, held, shared)}  # fmt: skip""",
    """        picked |= {
                t for t, text in tests.items()
                if set(WORD_RE.findall(text)) & prose or reads_doc(text, held, shared)
            }  # fmt: skip"""),
    ("""        picked |= {t for t, text in tests.items()
                       if any(_names(text, n) for n in needles) or lists(text, path, shared)}  # fmt: skip""",
    """        picked |= {
                t for t, text in tests.items()
                if any(_names(text, n) for n in needles) or lists(text, path, shared)
            }  # fmt: skip"""),
    ]
    for a, b in reps:
        assert a in t; t = t.replace(a, b)
    p.write_text(t)
    p = Path("tests/test_round_tests.py"); t = p.read_text()
    reps = [
    ("""    "tests/test_doc_attr.py": 'import app\\n\\n\\ndef test_it():\\n    assert "x" in app.helper.__doc__\\n',""",
    """    "tests/test_doc_attr.py": (
            'import app\\n\\n\\ndef test_it():\\n    assert "x" in app.helper.__doc__\\n'
        ),"""),
    ("""    _commit(repo, {"scripts/show.py": "import app\\n\\n\\ndef show():\\n    return app.helper.__doc__\\n"})""",
    """    show = "import app\\n\\n\\ndef show():\\n    return app.helper.__doc__\\n"
        _commit(repo, {"scripts/show.py": show})"""),
    ("""    _edit(repo, "    return LIMIT\\n\\n\\ndef caller", "    return LIMIT\\n\\n\\n# A loose note.\\n\\n\\ndef caller")""",
    """    gap = "    return LIMIT\\n\\n\\ndef caller"
        _edit(repo, gap, gap.replace("\\n\\n\\n", "\\n\\n\\n# A loose note.\\n\\n\\n"))"""),
    ("""            test in rounds.ALWAYS or rounds._names(text, path) or rounds._names(text, "REFERENCE.md")
                or rounds.lists(text, path, shared)""",
    """            test in rounds.ALWAYS or rounds._names(text, path)
                or rounds._names(text, "REFERENCE.md") or rounds.lists(text, path, shared)"""),
    ]
    for a, b in reps:
        assert a in t, a; t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --quiet --group dev ruff format .sdlc/round-tests.py tests/test_round_tests.py && git diff --stat
Exit: 0
Output:
    2 files left unchanged
     .sdlc/round-tests.py      | 383 ++++++++++++++++++++++++++++++++++++++++++----
     tests/test_round_tests.py | 297 ++++++++++++++++++++++++++++++++++-
     2 files changed, 645 insertions(+), 35 deletions(-)
    [This command modified 2 files you've previously read: .sdlc/round-tests.py, tests/test_round_tests.py. Call Read before editing.]

### Call 29

Command:
    cat > /tmp/probe348/after.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    ROOT = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("rt", ROOT / ".sdlc/round-tests.py")
    rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
    print("tests", len(rt._tests(ROOT)))
    print("REFERENCE", len(rt.select(ROOT, ["docs/REFERENCE.md"], "HEAD")))
    print("plugins/factory/README.md", len(rt.select(ROOT, ["plugins/factory/README.md"], "HEAD")))
    bound = rt.bound_modules(ROOT)
    for n in ("_spec_band", "_lean_out"):
        st = not rt._entry_known(ROOT / "scripts/retro.py", {n}, "scripts/retro.py" in bound)
        print(n, "starters", st, len(rt.select_names(ROOT, {n}, st)))
    print("cmd_verdicts code", len(rt.select_names(ROOT, {"cmd_verdicts"})))
    print("cmd_verdicts prose", len(set(rt.select_names(ROOT, set(), prose={"cmd_verdicts"}, files=["plugins/factory/scripts/factory.py"])) - {"tests/test_round_tests.py"}))
    EOF
    uv run --quiet --group dev python -I /tmp/probe348/after.py "$PWD"
Exit: 0
Output:
    tests 74
    REFERENCE 19
    plugins/factory/README.md 53
    _spec_band starters False 8
    _lean_out starters False 24
    cmd_verdicts code 35
    cmd_verdicts prose 22

### Call 30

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

### Call 31

Command:
    ls .sdlc/work/348-round-gate-narrower/notes.md 2>/dev/null; ls templates | head -30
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

### Call 32

Command:
    cat templates/notes.md
Exit: 0
Output:
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 33

Command:
    uv run --group dev pytest -q -n auto tests/test_round_tests.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............................................................          [100%]
    63 passed in 37.84s

### Call 34

Command:
    uv run --quiet --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --quiet --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 35

Command:
    uv run --group dev pytest -q -n auto tests/test_windows.py tests/test_suite_shape.py tests/test_nothing_local.py tests/test_modules.py tests/test_defaults.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ........................................................................ [ 27%]
    ........................................................................ [ 40%]
    ........................................................................ [ 54%]
    ........................................................................ [ 68%]
    ........................................................................ [ 81%]
    ........................................................................ [ 95%]
    .........................                                                [100%]
    529 passed in 9.75s

