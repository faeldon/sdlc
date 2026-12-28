# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 85ec058c-50b4-4177-81f2-725b564b6b8f
Task: review

### Call 1

Command:
    cat tests/test_static_gate.py && cat .sdlc/work/646-check-runs-static-tests-first/checks.md && ls .sdlc/work/646-check-runs-static-tests-first/build; git status --short
Exit: 75
Output:
    646-check-runs-static-tests-first: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 2

Command:
    cat tests/conftest.py | head -120; cat .sdlc/work/646-check-runs-static-tests-first/build/round-2.gate.md
Exit: 0
Output:
        """The ids `failed_gate.IDS_ENV` holds, one a line, when it is set, as a remote bisect's
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: ac9ef3b4f96103a1bcb484c6a8c6554fa500b50c
    Untracked: 2
    Changed: 471511382f5c66d1e6ae54423ad22be20adeb890805918b6e8c209435edd817d
    Build: df5ac6a0689c46c8
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 523.3s, ended 2026-12-28T02:12:32Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 3

Command:
    grep -n "static\|missing\|offenders" tests/conftest.py | head -50
Exit: 0
Stages: 0 0
Output:
    141:    if config.getoption("static"):
    143:            raise pytest.UsageError("--static picks its own tests: never with --round, --rest "
    145:        _keep_static(config, items)
    172:    """Under `--static`, a test file the set names no test of is never collected, so the step
    174:    if not config.getoption("static") or not collection_path.is_file():
    176:    import static_gate
    180:    return None if rel is not None and rel.as_posix() in static_gate.files() else True
    183:def _keep_static(config, items) -> None:
    184:    """`items` cut to `static_gate.STATIC`, the rest deselected; refused, as a usage error, when
    186:    import static_gate
    188:    if gone := static_gate.missing(items):
    189:        raise pytest.UsageError(f"--static names tests not collected: {', '.join(gone)}")
    190:    kept, dropped = static_gate.keep(items)
    191:    if bad := static_gate.offenders(kept):
    192:        raise pytest.UsageError(f"--static's tests stay static; each takes a fixture: "
    524:    print(f"refused {flag}: missing required scopes [project]", file=sys.stderr)
    643:    # ... the branch, `missing` where GitHub has no such branch yet; ...
    645:    if branch in ("missing", "fail"):
    646:        words = "Branch not found (HTTP 404)" if branch == "missing" else "boom (HTTP 500)"
    684:        print("error: your authentication token is missing required scopes [read:project]\n"

### Call 4

Command:
    uv run --group dev pytest tests/test_static_gate.py -q -p no:cacheprovider -k "refuses" 2>&1 | tail -8; ls .sdlc/work/646-check-runs-static-tests-first/; grep -n "static" check.sh
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 7 deselected in 7.59s
    build
    decisions.md
    intent.md
    reviews
    runs
    34:# unless a remote can't run. Every form but `--rest` and `--failed` with ids runs the static tests
    35:# `tests/static_gate.py` names first (646), after ruff here and before any pytest run or remote;
    86:# The static tests `tests/static_gate.py` names (646), in about 2 s, before any pytest run or
    90:# factory runs the local command, whose own static step then decides the attempt.
    92:  if ! uv run --quiet --group dev pytest -q -p no:cacheprovider --static; then
    96:    echo "The remote gate couldn't run: the static tests are red here, so the remote wasn't" \
    101:  uv run --quiet --group dev pytest -q -p no:cacheprovider --static

