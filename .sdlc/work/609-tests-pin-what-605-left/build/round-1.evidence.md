# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 69c90190-1777-4109-b6d2-c4593feac428
Task: build

### Call 1

Command:
    ls .sdlc/work/609-tests-pin-what-605-left && cat .sdlc/work/609-tests-pin-what-605-left/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Each new assertion must fail when the behaviour it pins is reverted.

    ## Open questions

    None.

    ## Approach

    Nits taken in: 2026-12-26-34, 2026-12-26-35, 2026-12-26-36.

    Three small, separate edits. In `tests/test_metrics.py`, add a `PowerShell` case beside the `Bash`
    one in `test_a_shell_edit_is_known_by_its_command`, using a cmdlet `PS_WRITES` names (for example
    `Set-Content`). In `tests/in_process.py`, split `EXEMPT["_GIT_MEMO"]`'s reason so `sdlc.py`'s memo
    has its own words, or word the one entry for both, whichever the exemption table's shape allows. In
    `tests/test_deploy.py`, hold the deploy lock in the test (as the existing lock tests do), run the
    close step that notes the deploy, and assert the record's why reads "its lock couldn't be taken".
    ?? .sdlc/work/609-tests-pin-what-605-left/
    7cb077bd Close 607-piped-runs-count-as-evidence
    eef1098c A builder's piped test runs count as evidence
    13d6dfd6 Close 594-landing-scans-every-pushed-file

### Call 2

Command:
    grep -n "test_a_shell_edit_is_known_by_its_command" -A30 tests/test_metrics.py; grep -n "PS_WRITES\|def _shell" -A15 scripts/metrics.py | head -60; grep -n "_GIT_MEMO" -B3 -A6 tests/in_process.py; grep -rn "_GIT_MEMO" scripts plugins/factory/scripts | head
Exit: 0
Stages: 0 0
Output:
    168-        if step:
    169-            if memo is not None:
    170-                memo.clear()
    171:            factory._GIT_MEMO = memo
    172-
    173-
    174-def _exit(main) -> int:
    175-    """`main()`'s exit as a process's: its return, or a `SystemExit`'s code (argparse's `error`
    176-    exits 2), a message as its code being exit 1 with the message on stderr."""
    177-    try:
    plugins/factory/scripts/factory.py:635:_GIT_MEMO: dict | None = None
    plugins/factory/scripts/factory.py:668:    global _GIT_MEMO
    plugins/factory/scripts/factory.py:669:    if _GIT_MEMO is not None or not _main_thread():
    plugins/factory/scripts/factory.py:672:    _GIT_MEMO = {}
    plugins/factory/scripts/factory.py:676:        _GIT_MEMO = None
    plugins/factory/scripts/factory.py:716:    global _GIT_MEMO
    plugins/factory/scripts/factory.py:717:    outer, _GIT_MEMO = _GIT_MEMO, None
    plugins/factory/scripts/factory.py:723:        _GIT_MEMO = outer
    plugins/factory/scripts/factory.py:811:    if _GIT_MEMO is not None:
    plugins/factory/scripts/factory.py:812:        _GIT_MEMO.clear()

### Call 3

Command:
    sed -n 1,130p tests/in_process.py; sed -n 1725,1753p tests/test_metrics.py; grep -n "_GIT_MEMO\|git_memo\|_memo" scripts/sdlc.py | head -30
Exit: 0
Stages: 0 0
Output:
    1129:def git_memo():
    1130:    """A memo of git's answers for one call's span (429 R11), as `factory.py`'s `git_memo()` is:
    1134:    global _GIT_MEMO
    1135:    if _GIT_MEMO is not None or not _main_thread():
    1138:    _GIT_MEMO = {}
    1142:        _GIT_MEMO = None
    1146:def git_memo_off():
    1149:    the way out, an exception included. `factory.py`'s `git_memo_off()`."""
    1150:    global _GIT_MEMO
    1151:    outer, _GIT_MEMO = _GIT_MEMO, None
    1157:        _GIT_MEMO = outer
    1236:    `git_memo()` is open, a `keep` command's answer is kept under `(root, args)`, a failure kept
    1239:    memo = _GIT_MEMO if _main_thread() else None
    1240:    cls = _git_class(args) if _GIT_MEMO is not None else "pass"
    1244:    if cls == "write" and _GIT_MEMO is not None:
    1245:        _GIT_MEMO.clear()
    4753:# `MEMORY_LOAD`, `MACOS_PRESSURE`, `pressure_of()`, `memory_pressure()`, `_short_of_memory()`),
    4762:# every test not marked `real_memory`, so a gate a test starts, in its process or a child, never
    4839:def _short_of_memory() -> bool:
    5440:            if (taken is not None or mine) and _short_of_memory():

### Call 4

Command:
    sed -n 1100,1160p scripts/sdlc.py; grep -n "git_memo()" scripts/*.py | head; sed -n 125,175p tests/in_process.py; grep -n "EXEMPT" -A25 tests/*.py | grep -v "^tests/in_process.py" | head -50
Exit: 0
Stages: 0 0 0
Output:
    tests/test_factory_depth.py-331-
    tests/test_factory_depth.py-332-
    tests/test_factory_depth.py-333-def test_only_the_newest_report_owes_evidence(tmp_path, capsys) -> None:
    tests/test_factory_depth.py-334-    """A run started before the rule keeps its old reports; the next one is checked."""
    tests/test_factory_depth.py-335-    root = _change(tmp_path)
    tests/test_factory_depth.py-336-    _report(root, 1, "Built before evidence was asked for.\n")
    tests/test_factory_depth.py-337-    _round(root, 1, code="CHANGES")
    tests/test_factory_depth.py-338-    _verified(root, 1, kept=["code: code fix 1"])
    tests/test_factory_depth.py-339-    _build_report(root, 2)
    tests/test_land.py:231:    in-process call (`RESET`), or named with its reason (`EXEMPT`); and each reset one is
    tests/test_land.py-232-    emptied."""
    tests/test_land.py-233-    reset = {name for _, name in in_process.RESET}
    tests/test_land.py:234:    named = reset | set(in_process.EXEMPT)
    tests/test_land.py-235-    unnamed = [(f, n) for f, n in _module_empties() if n not in named]
    tests/test_land.py:236:    assert unnamed == [], "reset it in in_process.RESET, or name why not in EXEMPT"
    tests/test_land.py-237-    assert reset <= {n for _, n in _module_empties()}, "a reset name no script binds any more"
    tests/test_land.py-238-    # 605: a module `sdlc` doesn't bind is passed over by every call, so its reset does nothing.
    tests/test_land.py-239-    unbound = sorted(
    tests/test_land.py-240-        {m for m, _ in in_process.RESET if in_process._bound(factory, sdlc, m) is None}
    tests/test_land.py-241-    )

### Call 5

Command:
    grep -n "_note_deploying\|lock couldn't be taken" scripts/*.py plugins/factory/scripts/*.py tests/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    scripts/closing.py:1291:        self.unheld = False  # its deploy lock couldn't be taken at its `Close` commit
    scripts/closing.py:1754:        _note_deploying(c)
    scripts/closing.py:1758:def _note_deploying(c: _Close) -> None:
    scripts/closing.py:1766:                 "why": "its lock couldn't be taken", "at": entry["at"]}  # fmt: skip
    scripts/closing.py:1923:        report["deploy"] = stopped("its lock couldn't be taken")
    scripts/closing.py:3412:        _note_deploying(c)
    scripts/run_records.py:1463:        (None, "stopped", "close"),  # its lock couldn't be taken
    tests/test_pull_request.py:1498:             "_step_remove_worktree", "_note_deploying"]  # fmt: skip

### Call 6

Command:
    sed -n 1730,1790p scripts/closing.py; sed -n 1900,1935p scripts/closing.py; sed -n 3395,3420p scripts/closing.py; grep -n "unheld" scripts/closing.py
Exit: 0
Output:
    def _step_record_landing(c: _Close) -> str | None:
        # In the lock's one hold, the deploy first: a rerun that finds `landed` never writes it again,
        # and one that finds only the deploy's entry leaves that as it is (448 R8).
        if c.entry.get("landed"):
            return None
        if c.deploy and c.branch not in sdlc.deploy_record(c.main):
            _note_deploying(c)
        return _save(c, landed=c.answer["sha"], seen=_seen(c.answer))


    def _landed_drop(c: _Close) -> str:
        """The refusal for a dropped change whose pull request merged, with the command that undoes the
        drop: back to the parent of the commit that recorded it, the first one when a second /sdlc:drop
        reworded it, never to the commit proposed. The branch then holds everything shipped, and
        `_unmerged()` compares that with what merged. A commit made since the drop would go with it, so
    1291:        self.unheld = False  # its deploy lock couldn't be taken at its `Close` commit
    1764:        c.unheld = True
    1921:    if c.unheld:

### Call 7

Command:
    grep -n "^def \|DEPLOY_LOCK\|_try_lock\|lockf\|flock\|couldn't" tests/test_deploy.py | head -80
Exit: 0
Stages: 0 0
Output:
    546:def _owe(root: Path, change: str, entry: dict | None) -> None:
    551:def _lock_file(root: Path, branch: str) -> Path:
    552:    return sdlc.git_common_dir(root) / sdlc.DEPLOY_LOCK.format(branch)
    555:def _held(root: Path, branch: str):
    559:    assert sdlc._try_lock(fd)
    563:def _waits(tmp_path: Path) -> str:
    570:def test_the_lock_is_held_for_the_deploys_life(tmp_path, capsys, monkeypatch) -> None:
    597:def test_a_rerun_after_a_stop_before_the_deploy_runs_it_once(tmp_path, capsys, monkeypatch) -> None:
    613:def test_a_rerun_never_runs_a_started_deploy(tmp_path, capsys, monkeypatch) -> None:
    634:def test_a_deploy_another_close_started_in_the_gap_is_never_run(
    674:def test_a_rerun_beside_a_running_deploy_runs_nothing(tmp_path, capsys, monkeypatch) -> None:
    705:def test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing(
    727:def test_a_dropped_change_runs_no_deploy_and_is_never_refused(
    791:def test_each_deploy_line_says_only_what_happened(entry, running, said) -> None:
    805:def test_deploys_of_tries_the_lock_and_never_makes_one(tmp_path) -> None:
    836:def test_an_entry_in_a_state_no_reader_knows_is_shown_as_written(tmp_path) -> None:
    860:def test_close_refuses_while_another_deploy_is_open(tmp_path, capsys, monkeypatch, kind) -> None:
    884:def test_the_merge_checks_again_under_the_lock(tmp_path, capsys, monkeypatch) -> None:
    902:def test_deployed_removes_the_entry_and_refuses_none(tmp_path, capsys, monkeypatch) -> None:
    930:def test_deployed_refuses_a_running_deploy(tmp_path, capsys, monkeypatch) -> None:

### Call 8

Command:
    sed -n 20,120p tests/test_deploy.py; sed -n 495,700p tests/test_deploy.py
Exit: 0
Output:
        before = _record(root)
        fd = _held(root, branch)
        try:
            code, out = _close(root, capsys, monkeypatch)
        finally:
            os.close(fd)
        assert code == 0, out
        assert out["deploy"] == {
            "command": f'sh "{tmp_path}/deploy.sh" 001',
            "ran": False,
            "why": "its deploy is running in another close",
        }
        assert _record(root) == before and _log(tmp_path) == []


    @pytest.mark.parametrize(
        "entry",
        [
            None,
            {"state": "stopped", "exit": 4, "line": "x", "at": "t"},

### Call 9

Command:
    sed -n 850,905p tests/test_deploy.py; grep -n "def _try_lock" -A15 scripts/sdlc.py
Exit: 0
Output:
    def test_deployed_removes_the_entry_and_refuses_none(tmp_path, capsys, monkeypatch) -> None:
        """448 R10, 488 R12: `deployed <NNN>` removes that change's entry, in either state, or in one
        only an earlier plugin wrote (503 R7), matched as a person types it; with none it refuses and
        writes nothing. It writes, so it is in neither read-only list."""
    4987:def _try_lock(fd: int) -> bool:
    4988-    """`_lock()` without waiting: True when taken, False when another holds it."""
    4989-    if os.name == "nt":
    4990-        import errno
    4991-        import msvcrt
    4992-
    4993-        os.lseek(fd, 0, os.SEEK_SET)
    4994-        try:
    4995-            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
    4996-        except OSError as e:
    4997-            if e.errno in (errno.EACCES, getattr(errno, "EDEADLOCK", 36)):
    4998-                return False
    4999-            raise
    5000-        return True
    5001-    import fcntl
    5002-

### Call 10

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_deploy.py::test_a_deploy_whose_lock_is_held_at_its_close_commit_is_stopped tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 21ms
    ..................................                                       [100%]
    34 passed in 1.19s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command 2>&1 | grep -E "^(FAILED|E  +assert)|passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E           assert False is True
    E           assert False is True
    E           assert False is True
    E           assert False is True
    E           assert False is True
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[Set-Content -Path lib.py -Value 'x = 1'-True]
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[set-content lib.py 'x = 1'-True]
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[Add-Content notes.txt 'more'-True]
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[New-Item -ItemType File -Path notes.txt-True]
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[New-Item notes.txt -Value 'x'-True]
    5 failed, 28 passed in 0.31s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_deploy.py::test_a_deploy_whose_lock_is_held_at_its_close_commit_is_stopped 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'state': 'stopped', 'command': 'sh "<tmp>/pytest-of-<user>/pytest-1212/test_a_deploy_whose_lock_is_he0/deploy.sh" 001', 'exit': None, 'why': 'its lock was free',
    E       assert {'state': 'st...ock was free'} == {'state': 'st...n't be taken"}
    E
    E         Omitting 3 identical items, use -vv to show
    E         Differing items:
    E         {'why': 'its lock was free'} != {'why': "its lock couldn't be taken"}
    E         Use -v to get more diff
    1 failed in 0.54s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_deploy.py::test_a_deploy_whose_lock_is_held_at_its_close_commit_is_stopped 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       assert {'command': '...nother close'} == {'state': 'st...n't be taken"}
    E
    E         Omitting 1 identical items, use -vv to show
    E         Differing items:
    E         {'why': 'its deploy is running in another close'} != {'why': "its lock couldn't be taken"}
    E         Left contains 1 more item:
    E         {'ran': False}
    E         Right contains 2 more items:

### Call 14

Command:
    uv run --group dev ruff format --check tests/in_process.py tests/test_deploy.py tests/test_metrics.py scripts/closing.py scripts/metrics.py && uv run --group dev ruff check tests/in_process.py tests/test_deploy.py tests/test_metrics.py && sh -c "grep -qF \"factory.py's: a step starts with none\" tests/in_process.py && grep -qF \"sdlc.py's: none outside \\\`git_memo()\\\`\" tests/in_process.py" && echo check-ok && git diff --stat
Exit: 0
Output:
    5 files already formatted
    All checks passed!
    check-ok
     tests/in_process.py   |  5 ++++-
     tests/test_deploy.py  | 26 ++++++++++++++++++++++++++
     tests/test_metrics.py |  5 ++++-
     3 files changed, 34 insertions(+), 2 deletions(-)

### Call 15

Command:
    uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named 2>&1 | tail -2; uv run --quiet --script scripts/sdlc.py accept 609 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 1.76s
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "7cb077bde81a917e88294ce8f469cfd1e0906a2a",
      "problems": [],
      "warnings": []
    }

### Call 16

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 609 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 17

Command:
    ls .sdlc/work/609-tests-pin-what-605-left/build 2>/dev/null; git status --short
Exit: 0
Output:
     M tests/in_process.py
     M tests/test_deploy.py
     M tests/test_metrics.py
    ?? .sdlc/work/609-tests-pin-what-605-left/

## Run 2

Session: 69c90190-1777-4109-b6d2-c4593feac428
Task: mend
Replaced: 703d666598742c98

### Call 1

Command:
    uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.18s

### Call 2

Command:
    uv run --quiet --script scripts/sdlc.py accept 609
Exit: 0
Output:
      "checks": [
        {
          "name": "The memo exemption names both scripts",
          "command": "grep -qF \"factory.py's: a step starts with none\" tests/in_process.py && grep -qF \"sdlc.py's: none outside \\`git_memo()\\`\" tests/in_process.py",
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "7cb077bde81a917e88294ce8f469cfd1e0906a2a",
      "problems": [],
      "warnings": []
    }

