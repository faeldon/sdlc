# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b7a91244-9dbe-48b2-8cdc-597642654035
Task: build

### Call 1

Command:
    ls .sdlc/work/399-delete-round-check-stub && cat .sdlc/work/399-delete-round-check-stub/*.md && git log --oneline -3 && git status --short
Exit: 0
Output:
    - The plugin's feature stays word for word: `commands.round_check` in `scripts/sdlc.py`,
      `plugins/factory/scripts/`, `docs/`, `AGENTS.md`, the factory's README, agents and skills, and
      every test or fixture that uses `./round-check.sh` as a sample string.
    - `check.sh`, `.sdlc/config.toml`, `.github/workflows/`, `.sdlc/factory.toml` and the register are
      not edited.
    - `.sdlc/DIRECTION.md` and `.sdlc/retros/` are not edited.

    ## Open questions

    None.

    ## Approach

    Delete `round-check.sh` from the worktree; the landing stages the deletion. Confirm with `git grep -n "round-check"` that only the sample strings, fixtures and
    register prose named in the Outcome remain, and run `./check.sh`.
    8c86b3b1 Close 398-delete-round-selector
    b8288363 Delete this repo's round-test selector and run the whole suite in a build round
    16990311 File 2026-12-16-7
    ?? .sdlc/work/399-delete-round-check-stub/

### Call 2

Command:
    cat round-check.sh && grep -n round_check .sdlc/config.toml; ls .sdlc/work/399-delete-round-check-stub/runs
Exit: 0
Output:
    #!/usr/bin/env bash
    # A stand-in, not a gate of its own: whatever its environment holds, it runs `check.sh`, the whole
    # gate. A factory build round runs the base branch's `[commands] round_check` from the change's
    # worktree, so this file stays while any base branch still names it; delete it once none does.
    set -euo pipefail
    cd "$(dirname "$0")"
    exec ./check.sh
    builder.sessions
    machine-use.jsonl

### Call 3

Command:
    git grep -l "round-check"
Exit: 0
Output:
    .sdlc/work/inbox.md
    tests/fixtures/evidence-327-behaviour.evidence.md
    tests/fixtures/evidence-327-behaviour.md
    tests/test_holding.py
    tests/test_modules.py

### Call 4

Command:
    test ! -e round-check.sh && test -z "$(git ls-files -- round-check.sh)"
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/399-delete-round-check-stub; ls -la round-check.sh; test ! -e round-check.sh; echo "exit=$?"
Exit: 0
Output:
    -rwxr-xr-x@ 1 jafaeldon  staff  365 Dec 16 15:07 round-check.sh
    exit=1

### Call 6

Command:
    rm round-check.sh && git status --short
Exit: 0
Output:
     D round-check.sh
    ?? .sdlc/work/399-delete-round-check-stub/

### Call 7

Command:
    test ! -e round-check.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 8

Command:
    test -z "$(git grep -l "round-check" -- . ':!tests/test_holding.py' ':!tests/test_modules.py' ':!tests/fixtures/evidence-327-behaviour*.md' ':!.sdlc/work/inbox.md' ':!.sdlc/work/399-delete-round-check-stub')"
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/399-delete-round-check-stub; test -z "$(git grep -l "round-check" -- . ':!tests/test_holding.py' ':!tests/fixtures/evidence-327-behaviour*.md' ':!.sdlc/work/inbox.md')"; echo "exit=$?"
Exit: 0
Output:
    exit=1

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 399
Exit: 1
Output:
            """R7: a per-command session's Bash timeouts are the host's own (or the tool's defaults) plus
            `COMMAND_WAIT`, so a command that waits for its slot never has less time to run than it had."""
            root = _pool(tmp_path, monkeypatch)
            for name, value in host.items():
                monkeypatch.setenv(name, value)
            calls = _real_session(monkeypatch)
            with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
                factory._claude(["claude", "-p", "x"], root)
            env = calls[0]["env"]
    >       assert (env["BASH_DEFAULT_TIMEOUT_MS"], env["BASH_MAX_TIMEOUT_MS"]) == told
    E       AssertionError: assert ('420000', '1200000') == ('420000', '900000')
    E
    E         At index 1 diff: '1200000' != '900000'
    E         Use -v to get more diff

    tests/test_machine.py:2425: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host2-told2]
    2 failed, 6292 passed, 62 skipped in 438.59s (0:07:18)

### Call 11

Command:
    env | grep -E '^BASH_(DEFAULT|MAX)_TIMEOUT_MS' ; echo done
Exit: 0
Output:
    BASH_DEFAULT_TIMEOUT_MS=420000
    BASH_MAX_TIMEOUT_MS=900000
    done

### Call 12

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.49s

