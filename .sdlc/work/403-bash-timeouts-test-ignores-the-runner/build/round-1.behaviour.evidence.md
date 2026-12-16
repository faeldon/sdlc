# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3789dd13-fd6e-466d-834d-7984cf14492b
Task: review

### Call 1

Command:
    cd .sdlc/work/403-bash-timeouts-test-ignores-the-runner && ls . build 2>/dev/null; cat intent.md; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)
Exit: 75
Output:
    403-bash-timeouts-test-ignores-the-runner: the machine's slots stayed short for 300.6s, so the command didn't run

### Call 2

Command:
    cd .sdlc/work/403-bash-timeouts-test-ignores-the-runner && ls . build; cat intent.md
Exit: 75
Output:
    403-bash-timeouts-test-ignores-the-runner: the machine's slots stayed short for 300.6s, so the command didn't run

### Call 3

Command:
    uv run --group dev pytest tests/test_machine.py -q -k "bash_timeouts or rules_finding or RULES_MATCH or rules_match or plain" -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............................                                            [100%]
    29 passed in 36.76s

### Call 4

Command:
    git diff main -- tests/ plugins/ scripts/ | head -250
Exit: 0
Output:
         it (each session's last reported total; a test pins the two), plus their time: None without
    -    the file. Read as bytes, each line parsed by `json.loads()`, so a line holding a byte that
    -    won't decode is a `ValueError`, counted unknown like a line that won't parse (401)."""
    +    the file."""
         path = folder / COSTS
         if not path.is_file():
             return None
         last: dict[str, dict] = {}
         duration = runs = unknown = 0
    -    for line in path.read_bytes().splitlines():
    +    for line in path.read_text(encoding="utf-8").splitlines():
             try:
                 row = json.loads(line)
             except ValueError:
    diff --git a/scripts/sdlc.py b/scripts/sdlc.py
    index 8b4f38e1..f7e77097 100644
    --- a/scripts/sdlc.py
    +++ b/scripts/sdlc.py
    @@ -3788,31 +3788,6 @@ def _ticket_alive(lock: Path) -> bool:
             os.close(fd)

### Call 5

Command:
    git diff $(git merge-base HEAD main) HEAD --stat; git status --short | head
Exit: 0
Output:
     M tests/test_machine.py
    ?? .sdlc/work/403-bash-timeouts-test-ignores-the-runner/

### Call 6

Command:
    git diff -- tests/test_machine.py
Exit: 0
Output:
    +@pytest.mark.parametrize(
    +    "runner", [{}, {"BASH_DEFAULT_TIMEOUT_MS": "7", "BASH_MAX_TIMEOUT_MS": "8"}]
    +)
     def test_a_sessions_bash_timeouts_make_room_for_the_wait(
    -    tmp_path, monkeypatch, slots_on, host, told
    +    tmp_path, monkeypatch, slots_on, host, told, runner
     ) -> None:
         """R7: a per-command session's Bash timeouts are the host's own (or the tool's defaults) plus
    -    `COMMAND_WAIT`, so a command that waits for its slot never has less time to run than it had."""
    +    `COMMAND_WAIT`, so a command that waits for its slot never has less time to run than it had.
    +    The same answers with either variable already set in the runner's own environment, as a
    +    Claude Code session sets them (403)."""
    +    for name, value in runner.items():
    +        monkeypatch.setenv(name, value)
         root = _pool(tmp_path, monkeypatch)
    +    for name in factory.BASH_TIMEOUTS:
    +        monkeypatch.delenv(name, raising=False)
         for name, value in host.items():
             monkeypatch.setenv(name, value)
         calls = _real_session(monkeypatch)

