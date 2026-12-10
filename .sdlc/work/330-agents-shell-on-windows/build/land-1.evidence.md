# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 49b14dee-e408-4b9a-a035-9b54daa68565
Task: land-fix

### Call 1

Command:
    sed -n 36,48p README.md && echo ---- && sed -n 118,132p docs/REFERENCE.md
Exit: 0
Output:
    The plugin's marketplace is this repo, `faeldon/sdlc`, holding two plugins: `sdlc`, and
    the optional `sdlc-factory`.

    ```bash
    ----
      is committed.

    The commands `sdlc.py` runs itself (`release.after_bump`, `release.prepare`, `release.publish`,
    `retro.evidence`, `retro.indicators`, `retro.test_times`, a project field's `command` lookup,
    `archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, each acceptance check, and
    `cases.scope` and `cases.run`, from a checkout of the base branch) run as `sh -c "<command>"` from
    the repo root on every platform: `/bin/sh` on macOS and Linux, and on Windows the `sh` on `PATH`,
    Git for Windows', never `cmd.exe`. So one config means the same thing in every session, and the same as the skills' own commands, which Claude Code runs
    in Git Bash there. With no `sh` on Windows the command is refused, saying so. Their output is read
    as UTF-8, with any byte that isn't UTF-8 replaced.

    With `commands.close_cleanup_runs = true`, `/sdlc:close` names the cleanup in its question, and a
    yes has `sdlc.py close` run it as its last step: after the merge, the `Close` (or `Drop`) commit,
    the worktree's and branch's removal and the push, for a shipped or a dropped change alike, whatever
    `close_list` found, with ten minutes to finish. Both keys are read from the base branch's config as

### Call 2

Command:
    grep -rn "needs there anyway\|in Git Bash there\|Git for Windows" tests/*.py
Exit: 0
Output:
    tests/test_adoption.py:420:    reason="Git for Windows runs only from its own folder, not a git.exe linked alone",
    tests/test_factory_gate.py:1106:    Git for Windows' `sh` starts `sleep` as a process of its own, can't show."""
    tests/test_hand_gate.py:152:    """214: with `core.autocrlf` on, as Git for Windows sets it, checking the branch out again
    tests/test_windows.py:574:    with pytest.raises(OSError, match="Git for Windows"):
    tests/test_windows.py:583:    assert rows[0]["exit"] is None and "Git for Windows" in rows[0]["error"]

### Call 3

Command:
    uv run --group dev pytest -q -n auto tests/test_nothing_local.py tests/test_feature_map.py tests/test_defaults.py tests/test_windows.py tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  7%]
    ........................................................................ [ 15%]
    ........................................................................ [ 23%]
    ........................................................................ [ 31%]
    ........................................................................ [ 39%]
    ........................................................................ [ 47%]
    ........................................................................ [ 55%]
    ........................................................................ [ 63%]
    ........................................................................ [ 71%]
    ........................................................................ [ 79%]
    ........................................................................ [ 87%]
    ........................................................................ [ 95%]
    ......................................                                   [100%]
    902 passed in 1.92s

### Call 4

Command:
    tr -s '[:space:]' ' ' < README.md | grep -qF "Claude Code may run its own commands there in PowerShell or in Git Bash; the commands you configure still run through Git for Windows' \`sh\` either way." && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "whichever shell Claude Code runs its own commands in there, PowerShell or Git Bash: the commands a host configures still run through Git for Windows' \`sh\`."
Exit: 0
Output:
    (Bash completed with no output)

