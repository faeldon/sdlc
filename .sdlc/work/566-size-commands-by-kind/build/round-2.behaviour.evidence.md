# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6f113cdc-0270-4e24-95e7-0e1d7aef05af
Task: review

### Call 1

Command:
    ls .sdlc/work/566-size-commands-by-kind .sdlc/work/566-size-commands-by-kind/build; cat .sdlc/work/566-size-commands-by-kind/intent.md | head -80; cat .sdlc/work/566-size-commands-by-kind/checks.md; grep -n "_pytest_suite\|PYTEST_VALUED\|def _script_words\|def command_kind" plugins/factory/scripts/factory.py
Exit: 0
Output:
    - **Area:** the factory's machine pool and per-command holds.
    - **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_command_run()`,
      `command_hold()`), `plugins/factory/scripts/machine_pool.py` (`measured_cores()`, the history
      row and trim key, the wait's stderr line), `scripts/sdlc.py` (`CAUSE_WORDS`), the factory
      README's and `MACHINE.md`'s account of measured fit, and their tests.
    - **Downstream:** every agent command in every factory run; `status`'s gate queue and the board's
      card, which word a wait by its cause; retro's and the board's readers of `MACHINE_USE` and
      `MACHINE_WAITS`, which read the step name.
    - **Contracts:** `run_records.py` is the one reader of a run's records: a new step or field in a
      record read there goes through it. *The scripts run on Windows* for any new code. 560 edits the
      same functions (`command_hold()`, `cmd_command_run()`) to take read-only commands out of the
      pool: the two land as a train.
    [31m[bat error][0m: '.sdlc/work/566-size-commands-by-kind/checks.md': No such file or directory (os error 2)
    9235:PYTEST_VALUED = frozenset({"-k", "-m", "-p", "-o", "-c", "-W", "--dist", "--maxfail", "--tb",
    9240:def _script_words(script: str) -> list[str]:
    9259:def _pytest_suite(args: list[str]) -> bool:
    9262:    looks like one (a `/`, a `::` or a `.py` end), so an option's value no `PYTEST_VALUED` names
    9276:        elif word in PYTEST_VALUED:
    9285:def command_kind(script: str) -> str:
    9302:            if _pytest_suite(args):

### Call 2

Command:
    sed -n 9225,9330p plugins/factory/scripts/factory.py
Exit: 0
Output:
        sys.stdout.flush()
        _git_forget()
        done = subprocess.run(_agent_shell(command), env={**child_env(), **session_marker()})
        return 128 - done.returncode if done.returncode < 0 else done.returncode


    @memo_call
    def cmd_command_run(
        root: Path, change: str, level: str, record: Path | None, command: str,
        log: Path | None = None,
    ) -> int:  # fmt: skip
        """Run a script a per-command session's prefix hands over (R5). The Bash tool's script
        (`BASH_TOOL_RE`) is noted in the session's `log` and run holding an agent's weight of the
        machine's pool, measured by its kind (`command_kind()`, 566): in this process's working
        directory, with its stdin, stdout and stderr, through `_agent_shell()`, its environment
        `child_env()` with `SDLC_CPUS` its share and `MACHINE_HELD` its weight, and exits with its
        exit (`128 + n` for a signal). Nothing of the wait is printed (R6). Past `COMMAND_WAIT` the
        command never runs: one line on stderr, and `COMMAND_BUSY_EXIT` (R7). Any other script runs
        unheld (`_run_unheld()`)."""
        try:

### Call 3

Command:
    cat > /tmp/ck.py <<'E'
    import importlib.util,sys
    sys.path.insert(0,"plugins/factory/scripts")
    s=importlib.util.spec_from_file_location("factory","plugins/factory/scripts/factory.py");m=importlib.util.module_from_spec(s);sys.modules["factory"]=m;s.loader.exec_module(m)
    for c in ["pytest -q --cov src","pytest --junitxml r.xml","pytest > /tmp/out.log 2>&1","pytest >/tmp/out.log","pytest -q 2>/tmp/e","pytest tests/a.py -n 1","pytest tests/a.py > /tmp/o 2>&1","pytest tests/a.py -n auto","uv run pytest -q --timeout 5","./check.sh","ruff check","git status","pytest tests/test_x.py::t --cov src","pytest tests","pytest -q tests/ | tail -5","python -m pytest","pytest --cov-report term tests/a.py"]:
        print(m.command_kind(c),"|",c)
    E
    uv run --quiet --script /dev/null 2>/dev/null; python3 /tmp/ck.py 2>&1 | tail -25
Exit: 0
Output:
    suite | pytest -q --cov src
    suite | pytest --junitxml r.xml
    suite | pytest > /tmp/out.log 2>&1
    suite | pytest >/tmp/out.log
    suite | pytest -q 2>/tmp/e
    small | pytest tests/a.py -n 1
    small | pytest tests/a.py > /tmp/o 2>&1
    suite | pytest tests/a.py -n auto
    suite | uv run pytest -q --timeout 5
    suite | ./check.sh
    small | ruff check
    small | git status
    small | pytest tests/test_x.py::t --cov src
    suite | pytest tests
    small | pytest -q tests/ | tail -5
    suite | python -m pytest
    small | pytest --cov-report term tests/a.py

### Call 4

Command:
    cat .sdlc/work/566-size-commands-by-kind/build/round-2.gate.md | head -20; uv run --group dev pytest tests/test_machine.py -q -n 2 -k "kind" 2>&1 | tail -5
Exit: 0
Output:
    Command: ./check.sh --round
    Scope: round
    Worktree: 64d5b80cd5ceecbe8807e2ee508b4b5bbefecd63
    Changed: c5b428a1b5cb5e6c450e17b4f7c5d314e5767def404850d6a5e2c324474bdf27
    Build: 472a08df4b247661
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 484.9
    Waited: 20.1
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
    bringing up nodes...
    bringing up nodes...

    ........................................................                 [100%]
    56 passed in 6.09s

