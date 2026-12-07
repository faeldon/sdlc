# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 438f0a9c-81d4-4b50-8320-f189c75c7010
Task: rework

### Call 1

Command:
    grep -n "^def overlap_of\|^def named_symbols\|^ITALIC_RE\|what a build waits on (291)" plugins/factory/scripts/factory.py && sed -n 1744,1750p plugins/factory/scripts/factory.py && sed -n 1880,1905p plugins/factory/scripts/factory.py && sed -n 2000,2025p plugins/factory/scripts/factory.py
Exit: 0
Output:
        the fork); `touched`, those a hunk's old side reaches, every one when the file is new or
        deleted, none when the edit is layout only; `sensitive`, `risk_paths()` over the base
        branch's `[review] sensitive`; `unread`, when git couldn't say."""
        out = {"path": path, "added": 0, "removed": 0, "lines": 0, "layout_only": False,
               "named": [], "touched": [], "sensitive": bool(risk_paths([path], sensitive)),
               "unread": False}  # fmt: skip
        try:
            at_fork = _git_z(tree, "ls-tree", "-z", "--name-only", fork, "--", path) if fork else None
            # One field, unstripped: a file's text holds no NUL, and `_git()`'s strip would shift
            # its first lines.
            old = _git_z(tree, "show", f"{fork}:{path}") if at_fork else None
            diff = _git(tree, "diff", "-U0", "--no-renames", fork, "--", path) if fork else None
            numstat = _git_z(tree, "diff", "--numstat", "-z", "--no-renames", fork, "--", path)
        except UnicodeDecodeError:
            at_fork = old = diff = numstat = None
        if at_fork is None or diff is None or numstat is None or (at_fork and old is None):
            return {**out, "unread": True}
        old_text = "".join(old) if at_fork else None
        try:
            new_text = (tree / path).read_text(encoding="utf-8", errors="replace")

### Call 2

Command:
    grep -n "^def _code_host" -A 40 tests/test_factory.py && grep -n "def test_named_symbols_reads" -A 14 tests/test_factory.py && grep -n 'sensitive="src/\*")' -A 5 tests/test_factory.py
Exit: 0
Output:
    418-    """302 R2: identifiers and dotted names in backticks (their last part, `()` dropped), `#`
    419-    spans without their `#`s, and single-asterisk italics as section names; never a tracked
    420-    path, nor bold."""
    421-    tracked = [SCRIPT, "docs/guide.md"]
    422-    text = (
    423-        "`waits_on()` reads `factory.held`, and `## Requirements` says so; see *Writing a "
    424-        "tracker* in `factory.py` and `docs/guide.md`, never **Bold** or `a b`, nor `*` or `*`."
    425-    )
    426-    found = factory.named_symbols([text], tracked)
    427-    assert found == {"waits_on", "held", "Requirements", "Writing a tracker"}, found
    428-
    429-
    430-PY = """\
    431-import os
    624:    [wait] = _wait(tmp_path, capsys, SAME, EDIT_OTHER, sensitive="src/*")
    625-    assert factory.wait_lines([wait]) == [
    626-        f"Waits on: 288-open-one ({why}: src/run_state.py +1 -1 of 6 lines, names named_fn, "
    627-        "untouched; sensitive)"
    628-    ]
    629-

### Call 3

Command:
    grep -n 'assert \[s\[0\] for s in factory.symbol_spans("q.py"' -A 3 tests/test_factory.py
Exit: 0
Output:
    512:    assert [s[0] for s in factory.symbol_spans("q.py", quoted)] == ["QUOTE", "after"], (
    513-        "a triple quote inside a one-line string or a comment opens nothing"
    514-    )
    515-

### Call 4

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory.py -k "named_symbols or symbol_spans or heading_matches or hunk_is_read or same_code or against_the_fork or diff_config or deleted_or_unread or shown_with_its_measure"
Exit: 1
Output:
                    fds_to_keep = set(pass_fds)
                    fds_to_keep.add(errpipe_write)
    >               self.pid = _fork_exec(
                            args, executable_list,
                            close_fds, tuple(sorted(map(int, fds_to_keep))),
                            cwd, env_list,
                            p2cread, p2cwrite, c2pread, c2pwrite,
                            errread, errwrite,
                            errpipe_read, errpipe_write,
                            restore_signals, start_new_session,
                            process_group, gid, gids, uid, umask,
                            preexec_fn, _USE_VFORK)
    E                       TypeError: expected str, bytes or os.PathLike object, not NoneType

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:1885: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_factory.py::test_named_symbols_reads_spans_and_never_a_path
    FAILED tests/test_factory.py::test_a_users_diff_config_changes_no_hunk - Asse...
    FAILED tests/test_factory.py::test_a_deleted_or_unread_path_holds - TypeError...
    3 failed, 7 passed in 13.04s

### Call 5

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory.py -k "named_symbols or symbol_spans or heading_matches or hunk_is_read or same_code or against_the_fork or diff_config or deleted_or_unread or shown_with_its_measure"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 12.47s

### Call 6

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory.py tests/test_factory_seed.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory.py tests/test_factory_seed.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted, 1 file left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 7

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 75%]
    .......................                                                  [100%]
    95 passed in 74.74s (0:01:14)

### Call 8

Command:
    uv run --group dev pytest -q -m portable tests/test_factory.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed, 27 deselected in 0.19s

### Call 9

Command:
    uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_windows.py tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 27%]
    ........................................................................ [ 36%]
    ........................................................................ [ 46%]
    ........................................................................ [ 55%]
    ........................................................................ [ 64%]
    ........................................................................ [ 73%]
    ........................................................................ [ 82%]
    ........................................................................ [ 92%]
    ..............................................................           [100%]
    782 passed in 28.52s

