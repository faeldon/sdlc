# Evidence: build/patch-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5abaf768-bcc6-488d-9952-40e7d230f4d9
Task: patch

### Call 1

Command:
    grep -vE "^remote-gate-time" .sdlc/work/685-local-landing-reads-the-remote-first/build/land-1.gate.md | grep -nE "FAILED|Error|error|assert|^E |failed|passed" | head -40
Exit: 0
Stages: 0 0 0
Output:
    64:    FAILED tests/test_base_pull.py::test_a_landing_reports_the_pull_in_one_shape[check-unreadable] - KeyError: 'pull'
    65:    FAILED tests/test_base_pull.py::test_a_landing_reports_the_pull_in_one_shape[check-absent] - KeyError: 'pull'
    66:    FAILED tests/test_base_pull.py::test_a_landing_reports_the_pull_in_one_shape[run-current] - KeyError: 'pull'
    67:    FAILED tests/test_base_pull.py::test_a_landing_reports_the_pull_in_one_shape[run-ahead] - KeyError: 'pull'
    68:    FAILED tests/test_base_pull.py::test_a_landing_reports_the_pull_in_one_shape[run-behind] - KeyError: 'pull'
    69:    FAILED tests/test_base_pull.py::test_a_landing_reports_the_pull_in_one_shape[run-behind held] - KeyError: 'pull'
    70:    FAILED tests/test_base_pull.py::test_a_landing_reports_the_pull_in_one_shape[run-diverged] - KeyError: 'pull'
    71:    FAILED tests/test_base_pull.py::test_a_landing_reports_the_pull_in_one_shape[run-left] - KeyError: 'pull'
    72:    FAILED tests/test_base_pull.py::test_a_landing_reports_the_pull_in_one_shape[run-unreadable] - KeyError: 'pull'
    73:    FAILED tests/test_base_pull.py::test_a_landing_reports_the_pull_in_one_shape[run-absent] - KeyError: 'pull'
    74:    FAILED tests/test_base_pull.py::test_a_close_behind_the_remote_pulls_then_refuses_as_behind - AssertionError: {'change': '001-thing', 'main_checkout': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_close_behind_the_remote0/repo', '
    75:    FAILED tests/test_base_pull.py::test_a_close_on_a_branch_holding_the_remote_tip_lands - KeyError: 'pull'
    76:    FAILED tests/test_base_pull.py::test_a_close_on_a_diverged_base_is_refused_before_its_merge - AssertionError: {'change': '001-thing', 'main_checkout': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_close_on_a_diverged_bas0/repo', '
    77:    FAILED tests/test_base_pull.py::test_a_close_on_a_base_ahead_of_the_remote_lands - KeyError: 'pull'
    78:    FAILED tests/test_base_pull.py::test_a_base_the_pull_left_behind_refuses_the_close[file] - AssertionError: {'change': '001-thing', 'main_checkout': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_base_the_pull_left_behi0/repo', 'arc
    79:    FAILED tests/test_base_pull.py::test_a_base_the_pull_left_behind_refuses_the_close[running code] - AssertionError: {'change': '001-thing', 'main_checkout': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_base_the_pull_left_behi1/rep
    80:    FAILED tests/test_base_pull.py::test_an_unreadable_remote_refuses_only_a_landing_that_pushes[close-pushing] - KeyError: 'pull'
    81:    FAILED tests/test_base_pull.py::test_an_unreadable_remote_refuses_only_a_landing_that_pushes[close-not pushing] - KeyError: 'pull'
    82:    FAILED tests/test_base_pull.py::test_a_remote_without_the_base_branch_lands_as_today - KeyError: 'pull'
    83:    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[current-close] - KeyError: 'pull'

### Call 2

Command:
    head -30 .sdlc/work/685-local-landing-reads-the-remote-first/build/land-1.gate.md; grep -n "_landing_refusals\|def _close_refusals\|def _close_here\|_close_refusals(c" scripts/closing.py
Exit: 0
Output:
        remote-gate-time 56.405 tests/test_land_pr.py
        remote-gate-time 3.227 tests/test_metrics.py
        remote-gate-time 6.202 tests/test_patch_lifecycle.py
        remote-gate-time 37.697 tests/test_pr_reading.py
        remote-gate-time 16.699 tests/test_proposal_lifecycle.py
        remote-gate-time 113.641 tests/test_pull_request.py
        remote-gate-time 1.675 tests/test_readiness.py
        remote-gate-time 57.986 tests/test_record_pull_request.py
        remote-gate-time 0.918 tests/test_records_ledger.py
    1378:    merge of a shipped change, and outside the lock, `_landing_refusals()` reads the remote's base
    1441:def _close_here(c: _Close) -> int:
    1444:    if _close_refusals(c):
    1523:def _close_refusals(c: _Close) -> bool:
    1540:        report["refusals"] += _landing_refusals(c)
    1611:def _landing_refusals(c: _Close) -> list[str]:
    2628:    (`_landing_refusals()`) and release's reading. None, having done nothing, where `[release]
    2978:    return found + _landing_refusals(c)
    2981:def _landing_refusals(c: _Close) -> list[str]:
    4089:    (`_landing_refusals()`); then, under `_main_lock()`, build its `Close` commit on the change's
    4111:    if found := found + _landing_refusals(c):

### Call 3

Command:
    sed -n 2960,3010p scripts/closing.py; sed -n 4100,4115p scripts/closing.py; git log --oneline -6
Exit: 0
Output:
                              "proposes it")  # fmt: skip
        found = _local_ahead(c)
        if sdlc._git(c.main, "merge-base", "--is-ancestor", c.tip, commit) is None:
            found.append(
                f"{c.branch} doesn't hold {c.remote}'s {c.trunk} ({c.tip[:10]}), which moved since it "
                f"was shipped, and a direct landing never rebases what ship gated. Nothing was "
                f"written: ship it again on the new base (/sdlc:ship {_number(c)}), or answer `yes` "
                "to propose it"
            )
        if found := found + _landing_refusals(c):
            return _refuse(c, *found)
        with _main_lock(c.main):
            if held := _open_deploys(c):
                return _refuse(c, *held)
    2c9b0839 A local landing reads the remote before its merge
    bdcaea3d Close 682-qualifying-account-lands-directly-under-pr
    511984ff A qualifying account may land directly under land = "pr"
    d8806b44 Close 683-train-begin-syncs-the-base
    2f7e4bec A train's begin syncs the base instead of asking for a hand pull
    ae4d2d64 Close 684-drop-dead-id-less-entry-guards

### Call 4

Command:
    git grep -n "_pull_refusals\|_landing_refusals" -- . ':!*.sdlc/work/*' | grep -v "_release_pull_refusals"
Exit: 0
Stages: 0 0
Output:
    scripts/closing.py:1378:    merge of a shipped change, and outside the lock, `_landing_refusals()` reads the remote's base
    scripts/closing.py:1540:        report["refusals"] += _landing_refusals(c)
    scripts/closing.py:1611:def _landing_refusals(c: _Close) -> list[str]:
    scripts/closing.py:2628:    (`_landing_refusals()`) and release's reading. None, having done nothing, where `[release]
    scripts/closing.py:2978:    return found + _landing_refusals(c)
    scripts/closing.py:2981:def _landing_refusals(c: _Close) -> list[str]:
    scripts/closing.py:4089:    (`_landing_refusals()`); then, under `_main_lock()`, build its `Close` commit on the change's
    scripts/closing.py:4111:    if found := found + _landing_refusals(c):
    tests/test_deploy_lifecycle.py:306:    "closing._landing_refusals": "adds `_open_deploys()`'s refusals to a proposal's or a direct "
    tests/test_direct_landing.py:296:    reads = closing._landing_refusals
    tests/test_direct_landing.py:304:    monkeypatch.setattr(closing, "_landing_refusals", late)

### Call 5

Command:
    sed -n 1378p scripts/closing.py; sed -n 1540p scripts/closing.py; sed -n 1611p scripts/closing.py; sed -n 2628p scripts/closing.py
Exit: 0
Output:
        merge of a shipped change, and outside the lock, `_landing_refusals()` reads the remote's base
            report["refusals"] += _landing_refusals(c)
    def _landing_refusals(c: _Close) -> list[str]:
        (`_landing_refusals()`) and release's reading. None, having done nothing, where `[release]

### Call 6

Command:
    python3 - <<'EOF'
    import ast, collections
    from pathlib import Path
    for f in ["scripts/closing.py", "scripts/sdlc.py"]:
        names = collections.Counter(n.name for n in ast.parse(Path(f).read_text()).body if isinstance(n, (ast.FunctionDef, ast.ClassDef)))
        print(f, [n for n, k in names.items() if k > 1])
    EOF
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 0
Output:
    scripts/closing.py []
    scripts/sdlc.py []
    All checks passed!
    240 files already formatted

### Call 7

Command:
    grep -vE "^remote-gate-time" .sdlc/work/685-local-landing-reads-the-remote-first/build/land-1.gate.md | grep -oE "FAILED tests/[a-z_]+\.py" | sort | uniq -c; timeout 850 uv run --group dev pytest -q tests/test_base_pull.py tests/test_archive.py tests/test_deploy.py tests/test_deploy_lifecycle.py tests/test_direct_landing.py "tests/test_land.py::test_a_train_follows_a_move_its_close_pulled_in" 2>&1 | grep -E "^FAILED|passed|failed" | tail -10
Exit: 0
Stages: 0 0 0
Output:
       8 FAILED tests/test_archive.py
      37 FAILED tests/test_base_pull.py
       4 FAILED tests/test_deploy.py
       1 FAILED tests/test_land.py
       2 FAILED tests/test_pull_request.py
    423 passed in 137.96s (0:02:17)

### Call 8

Command:
    grep -vE "^remote-gate-time" .sdlc/work/685-local-landing-reads-the-remote-first/build/land-1.gate.md | grep -E "FAILED tests/test_pull_request.py|FAILED tests/test_base_pull.py" | sed 's/ - .*//' | sed 's/^ *//' > /tmp/685-failed.txt; grep pull_request /tmp/685-failed.txt; timeout 600 uv run --group dev pytest -q $(grep pull_request /tmp/685-failed.txt | sed 's/FAILED //') 2>&1 | tail -2; rm /tmp/685-failed.txt
Exit: 0
Output:
    FAILED tests/test_pull_request.py::test_a_local_close_stays_local[]
    FAILED tests/test_pull_request.py::test_a_local_close_stays_local[[git]\nland = "local"\n]

    no tests ran in 0.00s

### Call 9

Command:
    timeout 600 uv run --group dev pytest -q tests/test_pull_request.py -k test_a_local_close_stays_local 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed, 546 deselected in 3.44s

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 685 2>&1 | grep -vE "^remote-gate-time" | grep -E "FAILED|passed|failed|Validation|Remote gate|couldn't" | tail -12
Exit: 0
Stages: 0 0 0 0
Output:
    8 passed, 745 deselected in 1.71s
    Remote gate run 52674523007 dispatched
    Remote gate passed: run 52674523007
    ✔ Validation passed
    ✔ Validation passed

