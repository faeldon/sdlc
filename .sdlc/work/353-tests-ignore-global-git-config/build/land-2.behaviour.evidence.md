# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1921f0e2-a1c9-4d13-8df3-0297277ffc9f
Task: land-review

### Call 1

Command:
    cd .sdlc/work/353-tests-ignore-global-git-config && ls -R . && cat intent.md checks.md decisions.md build/land-2.md 2>/dev/null
Exit: 1
Output:
    **`tests/conftest.py`:** `git_identity` is now a session-scoped autouse fixture. It sets everything through its own `pytest.MonkeyPatch.context()`:
    - `GIT_CONFIG_GLOBAL`, pointing at an empty file written once per session
    - `GIT_CONFIG_NOSYSTEM=1`
    - the `GIT_AUTHOR_*` and `GIT_COMMITTER_*` name and email

    A test's own `monkeypatch.undo()` only reverses that test's patches, so it can no longer remove any of these. A test that changes one of them still has it put back when the test ends. Keeping the name `git_identity` means the tests that req

    The identity had to move as well. Once the isolation survived `undo()`, `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock` and `test_a_stop_that_asks_spends_the_yes` still failed with "Author identity unknown". `undo()` had remo

    **`tests/test_suite_shape.py`:** new test `test_a_tests_own_undo_keeps_git_from_the_persons_config`, marked `portable`. It patches something, calls `monkeypatch.undo()`, then checks that both config variables and the author identity are sti

    **Signing check:** I ran the 38 tests below with `GIT_CONFIG_GLOBAL` pointing at a file that sets `commit.gpgsign=true` and `gpg.program=/nonexistent/gpg`, standing in for your global config. All 38 passed. Before the identity fix, the same

    The landing's own gate will run the full suite. Note that it runs with whatever global git config the landing machine has.

    ## Evidence

    $ GIT_CONFIG_GLOBAL=/tmp/353-hostile/gitconfig uv run --group dev pytest -q tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock tests/test_train.py::test_resolve_continue_reads_rebase_head_once tests/test_holdi
    $ uv run --group dev ruff check tests/conftest.py tests/test_suite_shape.py && uv run --group dev ruff format --check tests/conftest.py tests/test_suite_shape.py

### Call 2

Command:
    git status --short; git log --oneline f5f949c7e77c6944905fcb68ffb924bb5f1e53e7..HEAD; git diff --stat f5f949c7e77c6944905fcb68ffb924bb5f1e53e7...HEAD; git diff f5f949c7e77c6944905fcb68ffb924bb5f1e53e7...HEAD -- . ':!.sdlc/work'
Exit: 0
Output:
    +
    +    monkeypatch.delenv("GIT_CONFIG_GLOBAL", raising=False)
    +    signed = _commit_in_scratch(tmp_path / "global")
    +    assert signed.returncode != 0, "the stand-in global config never asked to sign"
    +    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "no-such-config"))
    +    monkeypatch.delenv("GIT_CONFIG_NOSYSTEM", raising=False)
    +    signed = _commit_in_scratch(tmp_path / "system")
    +    assert signed.returncode != 0, "the stand-in system config never asked to sign"
    +
    +
    +@pytest.mark.portable
    +def test_a_tests_own_undo_keeps_git_from_the_persons_config(monkeypatch) -> None:
    +    """A test that calls `monkeypatch.undo()` part way (to run on with its stand-ins gone) still
    +    keeps git from the person's global and system config, and keeps the author the suite gives
    +    (353): both sit beneath the test's own patches, where its `undo()` can't take them away."""
    +    monkeypatch.setenv("SDLC_ANY", "1")
    +    monkeypatch.undo()
    +    assert os.environ.get("GIT_CONFIG_GLOBAL")
    +    assert os.environ.get("GIT_CONFIG_NOSYSTEM") == "1"
    +    assert os.environ.get("GIT_AUTHOR_NAME") and os.environ.get("GIT_COMMITTER_EMAIL")

### Call 3

Command:
    cd .sdlc/work/353-tests-ignore-global-git-config && cat build/land-2.gate.md; cat reviews/land-1/behaviour.md; cat findings.md entries.md; ls checks.md 2>&1; cat runs/land-step.md
Exit: 0
Output:
    Value: med
    By: code
    # 353-tests-ignore-global-git-config — entries

    ## [2026-12-13-9] [nit] git's default global ignore and attributes files (`$XDG_CONFIG_HOME/git/ignore` and `attributes`, else `~/.config/git/…`) are still read, because an empty `GIT_CONFIG_GLOBAL` doesn't turn them off.

    Raised by the code review of 353-tests-ignore-global-git-config, round 1: tests/conftest.py:28: git's default global ignore and attributes files (`$XDG_CONFIG_HOME/git/ignore` and `attributes`, else `~/.config/git/…`) are still read, becaus

    Theme: robustness
    Paths: tests/conftest.py
    Cost: S
    Value: med
    Raised by: 353-tests-ignore-global-git-config (correctness)
    ls: checks.md: No such file or directory
    STEP: review
    ROUND: 2
    MOVES: 0
    LIMIT: 3
    SINCE: 2026-12-13T02:48:44Z
    TRAIN: 1 of 1

### Call 4

Command:
    grep -rnE "monkeypatch\.undo|\.undo\(\)|GIT_CONFIG|git_identity|delenv\(.GIT|environ\.clear|env=\{" tests/ | head -80
Exit: 0
Output:
    tests/test_function_heat.py:62:def repo(tmp_path: Path, git_identity) -> Path:
    tests/test_holding.py:393:    monkeypatch.undo()
    tests/test_holding.py:1078:    monkeypatch.undo()
    tests/test_suite_shape.py:76:    `GIT_CONFIG_GLOBAL` at an empty file and sets `GIT_CONFIG_NOSYSTEM` for every test, and each
    tests/test_suite_shape.py:88:    monkeypatch.setenv("GIT_CONFIG_SYSTEM", str(system))
    tests/test_suite_shape.py:93:    monkeypatch.delenv("GIT_CONFIG_GLOBAL", raising=False)
    tests/test_suite_shape.py:96:    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "no-such-config"))
    tests/test_suite_shape.py:97:    monkeypatch.delenv("GIT_CONFIG_NOSYSTEM", raising=False)
    tests/test_suite_shape.py:104:    """A test that calls `monkeypatch.undo()` part way (to run on with its stand-ins gone) still
    tests/test_suite_shape.py:108:    monkeypatch.undo()
    tests/test_suite_shape.py:109:    assert os.environ.get("GIT_CONFIG_GLOBAL")
    tests/test_suite_shape.py:110:    assert os.environ.get("GIT_CONFIG_NOSYSTEM") == "1"
    tests/test_comment_health.py:105:def repo(tmp_path: Path, git_identity) -> Path:
    tests/test_comment_health.py:224:def test_no_base_branch_exits_one(tmp_path: Path, git_identity):
    tests/test_comment_health.py:287:def test_hot_functions_are_function_heats_with_a_commit(tmp_path: Path, git_identity):
    tests/test_board.py:686:    conftest's `git_identity`, set for every test, as `repo`'s is."""
    tests/test_archive.py:2422:    monkeypatch.delenv("GIT_AUTHOR_DATE")
    tests/test_land.py:4630:    monkeypatch.undo()
    tests/in_process.py:131:        os.environ.clear()
    tests/in_process.py:140:        os.environ.clear()

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/353-tests-ignore-global-git-config && sed -n 100,150p tests/in_process.py; grep -rnE "scope=.(session|module|package|class)|env=|GIT_CONFIG|\"HOME\"" tests/ | grep -v "test_suite_shape" | head -80
Exit: 0
Output:
    tests/test_archive.py:3196:    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    tests/test_hand_gate.py:256:    monkeypatch.setenv("HOME", str(repo.parent))
    tests/test_hand_gate.py:358:    monkeypatch.setenv("HOME", str(repo.parent / "home"))
    tests/test_hand_gate.py:391:    monkeypatch.setenv("HOME", str(repo.parent / "home"))
    tests/test_hand_gate.py:414:    monkeypatch.setenv("HOME", str(repo.parent))
    tests/test_hand_gate.py:843:    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"} | {"HOME": str(home)}
    tests/test_hand_gate.py:846:        [sys.executable, str(SDLC_PY), "gate", "008"], cwd=repo, env=env,
    tests/test_land.py:5841:    factory.landing._git_run(tmp_path, ["rebase", "--continue"], env=editor)
    tests/test_windows.py:74:        env=os.environ | GIT_ID,
    tests/test_windows.py:202:        env=env | {"PYTHONIOENCODING": "cp1252"},
    tests/test_windows.py:663:    assert _host_env({"HOME": "/h"}) == {"HOME": "/h"}
    tests/test_windows.py:723:    monkeypatch.setenv("HOME", "/h")
    tests/test_windows.py:729:    assert (plain["GIT_DIR"], plain["HOME"], plain["GIT_EDITOR"]) == ("/r/.git", "/h", "vi")
    tests/test_modules.py:934:    """The `child_env()` call `call` passes as `env=`, bare or as `factory.child_env()`, or as the
    tests/test_modules.py:936:    its `env=` is built otherwise, or it passes none."""
    tests/test_modules.py:999:    """Whether `call` passes as `env=` a `host_env()` call, bare or as `sdlc.host_env()`, or as
    tests/test_modules.py:1085:    """Whether `call` passes as `env=` a `git_env(...)` call, bare or as `sdlc.git_env(...)` or
    tests/test_modules.py:1215:# `env=` on `subprocess.run` (when it calls `git_env()` with a value) or `_git_run`, the argument
    tests/test_modules.py:1239:# Each wrapper's overrides argument, by position (a keyword `env=` is read for any callee).
    tests/fixtures/evidence-327-behaviour.evidence.md:98:                cwd=cwd, capture_output=True, encoding="utf-8", env=env, timeout=timeout,

### Call 6

Command:
    for f in test_train:1895 test_land:4630 test_host_cases:623 test_evidence_record:471 test_holding:393 test_holding:1078 test_train:299; do awk -v n=${f#*:} -v f=${f%:*} 'NR<=n && /^def test_/{l=$0} NR==n{print f": "l}' tests/${f%:*}.py; done
Exit: 0
Output:
    test_train: def test_resolve_continue_reads_rebase_head_once(tmp_path, capsys, monkeypatch) -> None:
    test_land: def test_a_fix_list_that_cant_be_vouched_is_never_written(tmp_path, capsys, monkeypatch) -> None:
    test_host_cases: def test_a_timed_out_scope_on_windows_kills_the_tree(tmp_path, monkeypatch) -> None:
    test_evidence_record: def test_a_failed_record_files_the_reply_and_is_named(tmp_path, capsys, monkeypatch) -> None:
    test_holding: def test_nothing_waiting_leaves_the_question_as_it_was(tmp_path, capsys, monkeypatch) -> None:
    test_holding: def test_a_stop_that_asks_spends_the_yes(tmp_path, capsys, monkeypatch) -> None:
    test_train: def test_the_handoff_passes_the_hold_and_the_child_takes_no_lock(tmp_path, monkeypatch) -> None:

### Call 7

Command:
    S=$(mktemp -d /tmp/b353r2.XXXXXX) && mkdir -p "$S/home/<name>/git" && printf '[commit]\n\tgpgsign = true\n[gpg]\n\tprogram = /nonexistent/gpg\n[init]\n\tdefaultBranch = weird\n[core]\n\thooksPath = /nonexistent/hooks\n' > "$S/home/.gitconfig" && cp "$S/home/.gitconfig" "$S/home/<name>/git/config" && cp "$S/home/.gitconfig" "$S/system" && echo "$S"
Exit: 0
Output:
    /tmp/b353r2.drRySy

### Call 8

Command:
    UV_CACHE_DIR="$(uv cache dir)" UV_PYTHON_INSTALL_DIR="$(uv python dir)" HOME=/tmp/b353r2.drRySy/home XDG_CONFIG_HOME=/tmp/b353r2.drRySy/home/.config GIT_CONFIG_SYSTEM=/tmp/b353r2.drRySy/system GIT_CONFIG_GLOBAL=/tmp/b353r2.drRySy/home/.gitconfig uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock tests/test_train.py::test_resolve_continue_reads_rebase_head_once tests/test_land.py::test_a_fix_list_that_cant_be_vouched_is_never_written tests/test_host_cases.py::test_a_timed_out_scope_on_windows_kills_the_tree tests/test_evidence_record.py::test_a_failed_record_files_the_reply_and_is_named tests/test_holding.py::test_nothing_waiting_leaves_the_question_as_it_was tests/test_holding.py::test_a_stop_that_asks_spends_the_yes
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed in 51.76s

### Call 9

Command:
    UV_CACHE_DIR="$(uv cache dir)" UV_PYTHON_INSTALL_DIR="$(uv python dir)" HOME=/tmp/b353r2.drRySy/home XDG_CONFIG_HOME=/tmp/b353r2.drRySy/home/.config GIT_CONFIG_SYSTEM=/tmp/b353r2.drRySy/system GIT_CONFIG_GLOBAL=/tmp/b353r2.drRySy/home/.gitconfig uv run --group dev pytest -q -p no:cacheprovider tests/test_suite_shape.py tests/test_adoption.py tests/test_train.py::test_the_lock_is_reentrant_in_a_thread_and_exclusive_across_threads tests/test_function_heat.py tests/test_comment_health.py
Exit: 0
Output:
    ......................................................                   [100%]
    54 passed in 101.59s (0:01:41)

### Call 10

Command:
    UV_CACHE_DIR="$(uv cache dir)" UV_PYTHON_INSTALL_DIR="$(uv python dir)" HOME=/tmp/b353r2.drRySy/home XDG_CONFIG_HOME=/tmp/b353r2.drRySy/home/.config GIT_CONFIG_SYSTEM=/tmp/b353r2.drRySy/system GIT_CONFIG_GLOBAL=/tmp/b353r2.drRySy/home/.gitconfig uv run --group dev pytest -q -p no:cacheprovider -n 2 tests/test_hand_gate.py tests/test_evals.py tests/test_surface.py tests/test_resolve.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 40%]
    ........................................................................ [ 81%]
    .................................                                        [100%]
    177 passed in 63.53s (0:01:03)

