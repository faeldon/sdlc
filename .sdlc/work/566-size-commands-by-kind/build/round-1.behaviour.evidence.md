# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: de0a644e-932b-43a3-b821-b3f836f62df2
Task: review

### Call 1

Command:
    cd .sdlc/work/566-size-commands-by-kind && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    9b2febdf File 2026-12-25-11
    1f166fb4 File 2026-12-25-8
    123c6b65 Close 562-comment-hides-no-command

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/566-size-commands-by-kind && git status --short | head -20; grep -n "def command_kind" -A45 plugins/factory/scripts/*.py | head -90; grep -n '"cpu"' scripts/sdlc.py | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py-9307-    _git_forget()
    plugins/factory/scripts/factory.py-9308-    done = subprocess.run(_agent_shell(command), env={**child_env(), **session_marker()})
    plugins/factory/scripts/factory.py-9309-    return 128 - done.returncode if done.returncode < 0 else done.returncode
    plugins/factory/scripts/factory.py-9310-
    plugins/factory/scripts/factory.py-9311-
    plugins/factory/scripts/factory.py-9312-@memo_call
    plugins/factory/scripts/factory.py-9313-def cmd_command_run(
    plugins/factory/scripts/factory.py-9314-    root: Path, change: str, level: str, record: Path | None, command: str,
    plugins/factory/scripts/factory.py-9315-    log: Path | None = None,
    plugins/factory/scripts/factory.py-9316-) -> int:  # fmt: skip
    plugins/factory/scripts/factory.py-9317-    """Run a script a per-command session's prefix hands over (R5). The Bash tool's script
    plugins/factory/scripts/factory.py-9318-    (`BASH_TOOL_RE`) is noted in the session's `log` and run holding an agent's weight of the
    plugins/factory/scripts/factory.py-9319-    machine's pool, measured by its kind (`command_kind()`, 566): in this process's working
    plugins/factory/scripts/factory.py-9320-    directory, with its stdin, stdout and stderr, through `_agent_shell()`, its environment
    plugins/factory/scripts/factory.py-9321-    `child_env()` with `SDLC_CPUS` its share and `MACHINE_HELD` its weight, and exits with its
    plugins/factory/scripts/factory.py-9322-    exit (`128 + n` for a signal). Nothing of the wait is printed (R6). Past `COMMAND_WAIT` the
    plugins/factory/scripts/factory.py-9323-    command never runs: one line on stderr, and `COMMAND_BUSY_EXIT` (R7). Any other script runs
    plugins/factory/scripts/factory.py-9324-    unheld (`_run_unheld()`)."""
    plugins/factory/scripts/factory.py-9325-    try:
    8257:CAUSE_WORDS = {"slots": "slots full", "memory": "memory pressure", "cpu": "cores reserved",

### Call 3

Command:
    python3 - <<'E'
    import importlib.util,sys
    sys.path.insert(0,'scripts')
    s=importlib.util.spec_from_file_location('factory','plugins/factory/scripts/factory.py');m=importlib.util.module_from_spec(s);sys.modules['factory']=m;s.loader.exec_module(m)
    for c in ["./check.sh","./check.sh --round","uv run python factory.py check","pytest","uv run --group dev pytest -q -n auto","pytest -n 4 tests/a.py","pytest tests/a.py -n 1","pytest tests/a.py","ruff check .","git status","pytest -k foo","cd x && pytest -q"]:
        print(repr(c),m.command_kind(c))
    E
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_machine.py tests/test_gate_queue.py -k "kind or command or cores or reserved" 2>&1 | tail -5
Exit: 0
Output:
    './check.sh' suite
    './check.sh --round' suite
    'uv run python factory.py check' suite
    'pytest' suite
    'uv run --group dev pytest -q -n auto' suite
    'pytest -n 4 tests/a.py' suite
    'pytest tests/a.py -n 1' small
    'pytest tests/a.py' small
    'ruff check .' small
    'git status' small
    'pytest -k foo' suite
    'cd x && pytest -q' suite

    ........................................................................ [ 48%]
    ........................................................................ [ 96%]
    .....                                                                    [100%]
    149 passed in 65.89s (0:01:05)

### Call 4

Command:
    git diff plugins/factory/scripts/machine_pool.py | head -200
Exit: 0
Output:
             found = True
             cores = hold["cores"]
             total += cores if cores is not None else usable_cores() * hold["weight"] / max(1, slots)
    -    return max(reading["load"], total) if found else None
    +    return total if found else None


     def _waiting_cores(where: Path, ahead: list[dict]) -> float:
    @@ -813,13 +824,17 @@ def _row_cores(row: object) -> float | None:
         return value if value >= 0 and value != float("inf") and value == value else None


    -def measured_cores(rows: list, step: str, level: str) -> float | None:
    +def measured_cores(rows: list, step: str, level: str, size: str | None = None) -> float | None:
         """The cores a step of `step` at `level` has used (366 R1): of the rows of that step and level
         whose cores read (`_row_cores()`), the last `HISTORY_ROWS`, and their `HISTORY_PERCENTILE`th
    -    percentile by nearest rank; None with fewer than `HISTORY_MIN`. Pure."""
    +    percentile by nearest rank; None with fewer than `HISTORY_MIN`. Pure. An agent's command of a
    +    `size` (566) reads only rows of that size, but a `suite` also reads the rows with none, the
    +    ones written before commands had sizes, so it keeps their conservative measure."""

### Call 5

Command:
    git diff plugins/factory/scripts/factory.py | grep -n "size\|kind" | head -30; git diff --stat | tail -3
Exit: 0
Output:
    11:+# its size too, `command_kind()`, 566), from the history every
    20:+    wait: float | None = None, size: str | None = None,
    22:     """`machine_slots()` for one of an agent's commands (R5): an agent's weight, kind `agent`,
    26:+    Measured by its `size`, `command_kind()`'s, when given (566)."""
    30:+        wait=COMMAND_WAIT if wait is None else wait, size=size,
    35:+# An agent's command sized by its kind (566): what a `suite` and a `small` one have used are
    84:+def command_kind(script: str) -> str:
    85:+    """An agent's command's kind (566): `suite` when any command in `script` runs the whole
    118:+    machine's pool, measured by its kind (`command_kind()`, 566): in this process's working
    133:+                        root, machine, change, level, record, size=command_kind(command)
     tests/test_machine.py                   | 139 ++++++++++++++++++++++++++++++--
     tests/test_modules.py                   |   2 +-
     10 files changed, 300 insertions(+), 67 deletions(-)

